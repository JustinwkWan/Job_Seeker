#!/usr/bin/env python3
"""Build a one-page tailored resume PDF for every company with a job scoring above a threshold.

    python3 scripts/tailor_resume.py --date 2026-11-26            # jobs found that day, score > 70
    python3 scripts/tailor_resume.py --date 2026-11-26 --min-score 75

Reads data/jobs.csv, resume/base.json (the master resume) and resume/skills_map.json (which keywords
may be added, and the proof Justin has each one). For each company it:
  * adds to Technical Skills every JD keyword Justin has but doesn't list (never a true gap),
  * orders the Projects section by overlap with the JD and uses pre-approved bullet wording where one exists,
  * renders Letter-size PDF with Chromium, shrinking font/margins only as far as needed to stay on 1 page,
  * verifies the result (see verify()) and writes resumes/<date>/Justin_Resume_<Company>.pdf plus README.md.
Exits non-zero if any resume fails verification.
"""
import argparse, csv, html, json, re, subprocess, sys
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
BASE = json.loads((ROOT / "resume/base.json").read_text())
SMAP = json.loads((ROOT / "resume/skills_map.json").read_text())
ADDABLE, LISTED = SMAP["addable"], set(SMAP["already_listed"])

# Short tech-header additions per project, only used when the JD asks for that skill (all true per bullets).
TECH_EXTRAS = {
    "poker": {"websockets": "WebSockets", "networking": "TCP/IP", "concurrency": "Multithreading"},
    "agent": {"agents": "ReAct Agents", "evals": "LLM-as-judge"},
    "sim": {"kubernetes": "Kubernetes", "prometheus": "Prometheus", "ci-cd": "CI/CD", "observability": "Prometheus"},
    "badminton": {"embedded": "ESP32", "rtos": "Zephyr", "device-communication": "I2C/UART", "sensors": "MPU6050 IMU"},
}
MIN_PROJECTS = 3   # if everything won't fit on one page, drop the least relevant project, never below this
FONT_STEPS = [10.5, 10.25, 10.0, 9.75, 9.5]          # never below 9.5pt
MARGIN_STEPS = [0.5, 0.45, 0.4]                       # inches


def company_slug(name):
    return re.sub(r"[^A-Za-z0-9]", "", name)


def load_targets(date, min_score):
    groups = OrderedDict()
    for r in csv.DictReader(open(ROOT / "data/jobs.csv", newline="")):
        if r["date_found"] != date or not r["score"] or "duplicate" in r["flags"]:
            continue
        if int(r["score"]) <= min_score:
            continue
        groups.setdefault(r["company"], []).append(r)
    return sorted(groups.items(), key=lambda kv: -max(int(j["score"]) for j in kv[1]))


def plan(jobs):
    freq = Counter(s for j in jobs for s in j["skills"].split(";") if s)
    # also use every keyword found in the full JD text, when the run cached it (data/jd/<id>.txt)
    try:
        import ats_check
        for j in jobs:
            f = ROOT / "data/jd" / (re.sub(r"[^\w.-]", "_", j["id"]) + ".txt")
            if f.exists():
                freq.update(ats_check.jd_keywords(f.read_text()).keys())
    except Exception as e:
        print(f"  (JD keywords skipped: {e})", file=sys.stderr)
    jd = set(freq)
    current = {x.lower() for v in BASE["skills"].values() for x in v}
    adds = [k for k, _ in freq.most_common() if k in ADDABLE and ADDABLE[k]["label"].lower() not in current]
    gaps = sorted(k for k in jd if k not in ADDABLE and k not in LISTED)
    matched = sorted(k for k in jd if k in LISTED or (k in ADDABLE and k not in adds))
    return jd, adds, gaps, matched


def build(jd, adds):
    skills = OrderedDict((s, list(BASE["skills"].get(s, []))) for s in SMAP["section_order"])
    for k in adds:
        a = ADDABLE[k]
        if a.get("replaces") and a["replaces"] in skills[a["section"]]:
            i = skills[a["section"]].index(a["replaces"])
            skills[a["section"]][i] = a["label"]
        else:
            skills[a["section"]].append(a["label"])
    projects = sorted(BASE["projects"], key=lambda p: -len(jd & set(p["tags"])))  # stable sort
    proj_out = []
    for p in projects:
        extras = [v for k, v in TECH_EXTRAS.get(p["id"], {}).items() if k in jd and v not in p["tech"]]
        tech = p["tech"] + list(OrderedDict.fromkeys(extras))[:2]
        bullets = []
        for b in p["bullets"]:
            v = next((t for k, t in b.get("variants", {}).items() if k in jd), None)
            bullets.append({"id": b["id"], "text": v or b["text"]})
        proj_out.append({**p, "tech": tech, "bullets": bullets})
    return {"skills": OrderedDict((k, v) for k, v in skills.items() if v), "projects": proj_out}


def render_html(doc, font, margin):
    def e(s):
        # keep hyphenated words (post-hand, LLM-as-judge) on one line: a break after the hyphen makes
        # PDF text extractors, and many ATS parsers, read "posthand"
        return re.sub(r"(\S+-\S+)", r'<span style="white-space:nowrap">\1</span>', html.escape(s))
    def bl(bs):
        return "<ul>" + "".join(f"<li>{e(b['text'])}</li>" for b in bs) + "</ul>"
    exp = "".join(f'<div class="row"><b>{e(x["title"])}</b><span>{e(x["dates"])}</span></div>{bl(x["bullets"])}'
                  for x in BASE["experience"])
    prj = "".join(f'<div class="row"><span><b>{e(p["name"])}</b> | <i>{e(", ".join(p["tech"]))}</i></span>'
                  f'<span>{e(p["dates"])}</span></div>{bl(p["bullets"])}' for p in doc["projects"])
    sk = "".join(f"<div><b>{e(k)}:</b> {e(', '.join(v))}</div>" for k, v in doc["skills"].items())
    ed = BASE["education"]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page {{ size: Letter; margin: {margin}in; }}
body {{ font-family: Carlito, Calibri, sans-serif; font-size: {font}pt; line-height: 1.18; color: #000; margin: 0; }}
h1 {{ font-size: {font*2:.1f}pt; text-align: center; margin: 0 0 2pt; }}
.contact {{ text-align: center; margin-bottom: 4pt; }}
h2 {{ font-size: {font+1:.2f}pt; margin: 6pt 0 2pt; border-bottom: 0.8pt solid #000; letter-spacing: .5pt; }}
.row {{ display: flex; justify-content: space-between; gap: 8pt; margin-top: 3pt; }}
.row span:last-child {{ white-space: nowrap; }}
ul {{ margin: 1pt 0 0; padding-left: 14pt; }} li {{ margin: 0.5pt 0; }}
</style></head><body>
<h1>{e(BASE["name"])}</h1><div class="contact">{e(BASE["contact"])}</div>
<h2>EXPERIENCE</h2>{exp}<h2>PROJECTS</h2>{prj}
<h2>EDUCATION</h2><div class="row"><b>{e(ed["school"])}</b><span>{e(ed["degree"])}</span></div>
<h2>TECHNICAL SKILLS</h2>{sk}</body></html>"""


def pdf_pages(path):
    info = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    size = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info)
    return pages, (round(float(size.group(1))), round(float(size.group(2))))


def norm(s):
    s = re.sub(r"\s+", " ", s.replace("­", ""))
    return re.sub(r"(\w)- (\w)", r"\1-\2", s).strip().lower()   # re-join words wrapped after a hyphen


def words(s):
    return set(re.findall(r"[a-z0-9+#./-]+", norm(s)))


BASE_TEXT = " ".join([BASE["name"], BASE["contact"]] +
                     [x["title"] + " " + x["dates"] + " " + " ".join(b["text"] for b in x["bullets"]) for x in BASE["experience"]] +
                     [p["name"] + " " + " ".join(p["tech"]) + " " + p["dates"] + " " +
                      " ".join(b["text"] + " " + " ".join(b.get("variants", {}).values()) for b in p["bullets"]) for p in BASE["projects"]] +
                     [BASE["education"]["school"], BASE["education"]["degree"]] +
                     [k + " " + " ".join(v) for k, v in BASE["skills"].items()])


def verify(path, doc, adds, font):
    """Every check returns (name, passed, detail)."""
    pages, size = pdf_pages(path)
    text = norm(subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True).stdout)
    flat = re.sub(r"\s+", " ", text)
    checks = [("one page", pages == 1, f"{pages} page(s)"),
              ("US Letter size", size == (612, 792), f"{size[0]}x{size[1]} pt"),
              ("file name", re.fullmatch(r"Justin_Resume_[A-Za-z0-9]+\.pdf", path.name) is not None, path.name),
              ("font size >= 9.5pt", font >= 9.5, f"{font}pt")]
    # 1. No original content dropped: every bullet (final wording) appears on the page.
    allb = [b["text"] for x in BASE["experience"] for b in x["bullets"]] + [b["text"] for p in doc["projects"] for b in p["bullets"]]
    missing = [b[:40] for b in allb if norm(b) not in flat]
    checks.append(("all bullets present", not missing, f"{len(allb)} bullets" + (f"; missing {missing}" if missing else "")))
    # 2. Every added keyword is printed on the page.
    labels = [ADDABLE[k]["label"] for k in adds]
    absent = [l for l in labels if norm(l) not in flat]
    checks.append(("added keywords printed", not absent, f"{len(labels)} added" + (f"; absent {absent}" if absent else "")))
    # 3. Every added keyword has recorded evidence (no true gaps added).
    noev = [k for k in adds if not ADDABLE[k].get("evidence")]
    checks.append(("every addition has evidence", not noev, ", ".join(noev) or "ok"))
    # 4. Nothing new crept in: every word on the page is from the master resume or an approved label/heading.
    allowed = words(BASE_TEXT) | words(" ".join(a["label"] for a in ADDABLE.values())) | \
              words(" ".join(v for d in TECH_EXTRAS.values() for v in d.values())) | \
              words("experience projects education technical skills systems & practices |")
    stray = sorted(w for w in words(flat) - allowed if not re.fullmatch(r"[\W\d]+", w))
    checks.append(("no unapproved words", not stray, ", ".join(stray[:10]) or "ok"))
    return checks


def make(company, jobs, outdir, browser):
    jd, adds, gaps, matched = plan(jobs)
    doc = build(jd, adds)
    path = outdir / f"Justin_Resume_{company_slug(company)}.pdf"
    page = browser.new_page()
    used, dropped = None, []
    while True:
        # with more than MIN_PROJECTS projects, only accept a readable >=10pt layout; otherwise drop one first
        fonts = FONT_STEPS if len(doc["projects"]) <= MIN_PROJECTS else [f for f in FONT_STEPS if f >= 10]
        for margin in MARGIN_STEPS:
            for font in fonts:
                page.set_content(render_html(doc, font, margin))
                page.pdf(path=str(path), format="Letter", prefer_css_page_size=True, print_background=True)
                if pdf_pages(path)[0] == 1:
                    used = (font, margin)
                    break
            if used:
                break
        if used or len(doc["projects"]) <= MIN_PROJECTS:
            break
        dropped.append(doc["projects"].pop()["name"])   # least relevant project is last
        # an added keyword whose only evidence was a bullet of the dropped project must go too
        shown = {b["id"] for x in BASE["experience"] for b in x["bullets"]} | {b["id"] for p in doc["projects"] for b in p["bullets"]}
        def still_backed(k):
            ev = ADDABLE[k]["evidence"]
            ids = set(re.findall(r"\b[a-z]\d\b", ev))
            return "confirmed" in ev or "Skills" in ev or not ids or bool(ids & shown)
        keep = [k for k in adds if still_backed(k)]
        if keep != adds:
            adds = keep
            doc = {**build(jd, adds), "projects": doc["projects"]}
    page.close()
    font, margin = used or (FONT_STEPS[-1], MARGIN_STEPS[-1])
    checks = verify(path, doc, adds, font)
    return {"company": company, "path": path, "jobs": jobs, "adds": adds, "gaps": gaps, "matched": matched,
            "projects": [p["name"] for p in doc["projects"]], "dropped": dropped, "font": font, "margin": margin, "checks": checks}


def write_report(results, outdir, date, min_score):
    L = [f"# Tailored resumes for jobs found {date} (score > {min_score})", "",
         "Built by `scripts/tailor_resume.py` from `resume/base.json`. Keywords are added only from "
         "`resume/skills_map.json`, where each one has its proof (a bullet, or your confirmation). True gaps are listed but never added.", "",
         "| Resume | Jobs | Added keywords | Checks |", "|---|---|---|---|"]
    for r in results:
        ok = all(c[1] for c in r["checks"])
        jobs = "<br>".join(f"{j['score']} · {j['title']} ({j['location_bucket']})" for j in sorted(r["jobs"], key=lambda j: -int(j["score"])))
        L.append(f"| [{r['path'].name}]({r['path'].name}) | {jobs} | {', '.join(ADDABLE[k]['label'] for k in r['adds']) or 'none needed'} | "
                 f"{'✅ all ' + str(len(r['checks'])) + ' passed' if ok else '❌ ' + '; '.join(c[0] for c in r['checks'] if not c[1])} |")
    for r in results:
        L += ["", f"## {r['company']}", "",
              f"- **Project order:** {' → '.join(r['projects'])}" + (f" (left out to fit one page: {', '.join(r['dropped'])})" if r['dropped'] else ""),
              f"- **Layout:** {r['font']}pt font, {r['margin']}in margins",
              f"- **Already on the resume:** {', '.join(r['matched']) or '-'}",
              f"- **Added (you have it):** " + ("; ".join(f"{ADDABLE[k]['label']} ({ADDABLE[k]['evidence']})" for k in r["adds"]) or "-"),
              f"- **True gaps (not added):** {', '.join(r['gaps']) or 'none'}",
              "- **Verification:**"] + [f"  - {'✅' if c[1] else '❌'} {c[0]}: {c[2]}" for c in r["checks"]]
    (outdir / "README.md").write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--min-score", type=int, default=70, help="tailor for jobs scoring ABOVE this")
    a = ap.parse_args()
    targets = load_targets(a.date, a.min_score)
    outdir = ROOT / "resumes" / a.date
    if not targets:
        print(f"No jobs above {a.min_score} for {a.date}; no resumes built.")
        return 0
    outdir.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        results = [make(c, j, outdir, b) for c, j in targets]
        b.close()
    write_report(results, outdir, a.date, a.min_score)
    bad = 0
    for r in results:
        ok = all(c[1] for c in r["checks"])
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {r['path'].name:40s} +{len(r['adds'])} keywords  {r['font']}pt/{r['margin']}in")
        for c in r["checks"]:
            if not c[1]:
                print(f"      ✗ {c[0]}: {c[2]}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
