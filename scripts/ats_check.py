#!/usr/bin/env python3
"""ATS checker: score a resume PDF against a job description, the way keyword-matching tools
(Jobscan, Greenhouse/Lever keyword search, Workday/iCIMS ranking) look at it.

Single check:
    python3 scripts/ats_check.py --resume resumes/2026-11-26/Justin_Resume_CodeRabbit.pdf \
        --jd-url https://jobs.ashbyhq.com/coderabbit/50e51501-4421-496f-95ea-c793aed3bd51
    python3 scripts/ats_check.py --resume my.pdf --jd-file jd.txt
Batch (every tailored resume for a day, compared with the untailored master resume):
    python3 scripts/ats_check.py --date 2026-11-26          # writes resumes/<date>/ATS_REPORT.md

Score out of 100:
    Hard-skill match   45  weighted share of the JD's tech keywords found literally in the resume
                           (required-section keywords count 3x, preferred 2x, others 1x)
    Skills placement   10  share of matched keywords that also appear in the Technical Skills section
    Job title          10  how much of the job title's wording appears in the resume
    Education          10  degree level the JD requires vs a B.S. in CS
    Experience         10  years the JD requires vs new grad
    Parseability       15  text extractable, standard headings, contact info, dates, length, no images/tables
Real ATSs differ: most parse and let recruiters search/filter by keyword; some rank. This approximates both.
"""
import argparse, csv, html, json, re, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KW = json.loads((ROOT / "resume/ats_keywords.json").read_text())["skills"]
JD_DIR = ROOT / "data/jd"

REQ_HEAD = re.compile(r"(requirement|qualification|what you('ll)? (bring|need)|who you are|must[- ]have|minimum|basic qual|you have|you should have|we('re)? looking for)", re.I)
PREF_HEAD = re.compile(r"(preferred|nice[- ]to[- ]have|bonus|plus if|desired|good to have|extra credit)", re.I)
OTHER_HEAD = re.compile(r"(what you('ll)? do|responsibilit|about (us|the (team|role))|benefits|compensation|salary|perks|why join)", re.I)


# ---------- job description ----------
def text_of(h):
    h = re.sub(r"<(br|/p|/li|/h\d|/div)[^>]*>", "\n", html.unescape(h or ""), flags=re.I)
    return html.unescape(re.sub(r"<[^>]+>", " ", h))


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "curl/8.5.0"}), timeout=30) as r:
        return json.load(r)


def fetch_jd(url):
    """Return (title, text) from the ATS's public API, or None when the board has no public API we can reach."""
    m = re.search(r"greenhouse\.io/([^/]+)/jobs/(\d+)", url)
    if m:
        d = get_json(f"https://boards-api.greenhouse.io/v1/boards/{m[1]}/jobs/{m[2]}")
        return d.get("title", ""), text_of(d.get("content", ""))
    m = re.search(r"jobs\.ashbyhq\.com/([^/]+)/([0-9a-f-]{36})", url)
    if m:
        for j in get_json(f"https://api.ashbyhq.com/posting-api/job-board/{m[1]}").get("jobs", []):
            if j.get("id") == m[2]:
                return j.get("title", ""), j.get("descriptionPlain") or text_of(j.get("descriptionHtml"))
        return None
    m = re.search(r"jobs\.lever\.co/([^/]+)/([0-9a-f-]{36})", url)
    if m:
        d = get_json(f"https://api.lever.co/v0/postings/{m[1]}/{m[2]}")
        lists = "\n".join(l.get("text", "") + "\n" + text_of(l.get("content", "")) for l in d.get("lists", []))
        return d.get("text", ""), (d.get("descriptionPlain", "") + "\n" + lists + "\n" + d.get("additionalPlain", ""))
    return None


def cached_jd(job_id, url):
    """JD text is cached in data/jd/<id>.txt (first line = title) so a check can be re-run later."""
    JD_DIR.mkdir(parents=True, exist_ok=True)
    f = JD_DIR / (re.sub(r"[^\w.-]", "_", job_id) + ".txt")
    if f.exists():
        t, _, body = f.read_text().partition("\n")
        return t, body
    try:
        got = fetch_jd(url)
    except Exception as e:  # network / API errors: caller falls back
        print(f"  (couldn't fetch {url}: {e})", file=sys.stderr)
        got = None
    if got:
        f.write_text(got[0] + "\n" + got[1])
    return got


def jd_sections(text):
    """Tag each line of the JD as required / preferred / other."""
    out, cur = [], "other"
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        short = len(s) < 70
        if short and PREF_HEAD.search(s):
            cur = "preferred"
        elif short and REQ_HEAD.search(s):
            cur = "required"
        elif short and OTHER_HEAD.search(s):
            cur = "other"
        tag = "preferred" if PREF_HEAD.search(s) and not short else cur
        out.append((tag, s))
    return out


def find(skill, text):
    spec = KW[skill]
    flags = 0 if spec.get("cs") else re.I
    return sum(len(re.findall(p, text, flags)) for p in spec["p"])


def jd_keywords(text):
    """{skill: weight} — required 3, preferred 2, other 1, +0.5 if mentioned 3+ times."""
    weights = {"required": 3, "preferred": 2, "other": 1}
    lines, res = jd_sections(text), {}
    for skill in KW:
        hits = [(tag, find(skill, s)) for tag, s in lines]
        hits = [(t, n) for t, n in hits if n]
        if not hits:
            continue
        w = max(weights[t] for t, _ in hits)
        res[skill] = w + (0.5 if sum(n for _, n in hits) >= 3 else 0)
    # 'rest-apis' matches any "API"; only keep it if the JD really talks about building APIs
    return res


def required_years(text):
    yrs = [int(x) for x in re.findall(r"(\d+)\)?\+?\s*(?:(?:-|–|—|to)\s*\d+\s*)?\+?\s*years?(?:'|’)?\s*(?:of\s+)?(?:[\w-]+,?\s+){0,4}experience", text, re.I)]
    yrs = [y for y in yrs if y < 15]
    return min(yrs) if yrs else None


def degree_needed(text):
    t = text.lower()
    if re.search(r"(ph\.?d|doctora)", t) and not re.search(r"(bachelor|b\.?s\.?\b|bs/ms|bs or ms)", t):
        return "PhD"
    if re.search(r"(master'?s|\bm\.?s\.?\b) (degree )?(is )?required", t) and not re.search(r"bachelor", t):
        return "MS"
    if re.search(r"(bachelor|b\.?s\.?\b|\bba\b|degree in computer|undergraduate degree)", t):
        return "BS"
    return None


# ---------- resume ----------
def resume_text(pdf):
    raw = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout
    return re.sub(r"(\w)-\n(\w)", r"\1-\2", raw.replace("­", ""))


def skills_section(text):
    m = re.search(r"(technical skills|skills)\s*\n(.*)$", text, re.I | re.S)
    return m.group(2) if m else ""


def parse_checks(pdf, text):
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    imgs = len(subprocess.run(["pdfimages", "-list", str(pdf)], capture_output=True, text=True).stdout.splitlines()) - 2
    heads = [h for h in ("experience", "education", "skills", "projects") if re.search(rf"^\s*(technical )?{h}\s*$", text, re.I | re.M)]
    checks = [
        ("Text is machine-readable", len(text.split()) > 250, 3, f"{len(text.split())} words extracted"),
        ("Standard section headings", {"experience", "education", "skills"} <= set(heads), 3, ", ".join(heads) or "none found"),
        ("Email and phone found", bool(re.search(r"[\w.+-]+@[\w-]+\.\w+", text)) and bool(re.search(r"\d{3}[-. )]\d{3}[-. ]\d{4}", text)), 3, ""),
        ("Dates readable (Month YYYY)", len(re.findall(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.? \d{4}", text)) >= 4, 2, ""),
        ("Length 1-2 pages", 1 <= pages <= 2, 2, f"{pages} page(s)"),
        ("No images or text-in-graphics", max(imgs, 0) == 0, 2, f"{max(imgs, 0)} image(s)"),
    ]
    return checks


# ---------- scoring ----------
def title_score(title, text):
    stop = {"i", "ii", "iii", "new", "grad", "graduate", "early", "career", "junior", "jr", "associate", "level", "the", "and", "of",
            "multiple", "levels", "2027", "2026", "-", "&", "(", ")"}
    words = [w for w in re.findall(r"[a-z+#]+", title.lower()) if w not in stop and len(w) > 1]
    if not words:
        return 10, "n/a"
    have = [w for w in words if re.search(rf"\b{re.escape(w[:6])}", text.lower())]
    return round(10 * len(have) / len(words)), f"{len(have)}/{len(words)} title words ({', '.join(w for w in words if w not in have) or 'all found'} missing)" if len(have) < len(words) else f"all {len(words)} title words found"


def score(pdf, title, jd_text=None, jd_skills=None):
    text = resume_text(pdf)
    skills_txt = skills_section(text)
    kws = jd_keywords(jd_text) if jd_text else {s: 2 for s in (jd_skills or []) if s in KW}
    matched = {k: w for k, w in kws.items() if find(k, text)}
    missing = {k: w for k, w in kws.items() if k not in matched}
    total_w = sum(kws.values()) or 1
    hard = 45 * sum(matched.values()) / total_w
    in_skills = [k for k in matched if find(k, skills_txt)]
    place = 10 * len(in_skills) / (len(matched) or 1)
    tscore, tnote = title_score(title, text)
    deg = degree_needed(jd_text or "")
    edu = {"PhD": 0, "MS": 3}.get(deg, 10)
    yrs = required_years(jd_text or "")
    exp = 10 if yrs is None or yrs <= 1 else 6 if yrs == 2 else 0
    pc = parse_checks(pdf, text)
    parse = sum(p for _, ok, p, _ in pc if ok)
    total = round(hard + place + tscore + edu + exp + parse)
    return {"total": total, "hard": round(hard, 1), "place": round(place, 1), "title": tscore, "title_note": tnote,
            "edu": edu, "degree": deg or "not stated", "exp": exp, "years": yrs, "parse": parse, "parse_checks": pc,
            "matched": matched, "missing": missing, "not_in_skills": [k for k in matched if k not in in_skills],
            "source": "full JD" if jd_text else "keyword list only (JD page not reachable)"}


def fmt(r, title, label=""):
    show = lambda ks: ", ".join(f"{KW[k]['display']}{' (req)' if w >= 3 else ''}" for k, w in sorted(ks.items(), key=lambda x: -x[1])) or "-"
    L = [f"**ATS score: {r['total']}/100** {label}· based on {r['source']}", "",
         "| Part | Score | Detail |", "|---|---|---|",
         f"| Hard-skill match | {r['hard']}/45 | {len(r['matched'])}/{len(r['matched']) + len(r['missing'])} keywords |",
         f"| Skills placement | {r['place']}/10 | {len(r['not_in_skills'])} matched keywords only in bullets |",
         f"| Job title | {r['title']}/10 | {r['title_note']} |",
         f"| Education | {r['edu']}/10 | requires {r['degree']} |",
         f"| Experience | {r['exp']}/10 | {('%s+ yrs asked' % r['years']) if r['years'] is not None else 'no years stated'} |",
         f"| Parseability | {r['parse']}/15 | " + "; ".join(f"{'✅' if ok else '❌'} {n}{(' (' + d + ')') if d else ''}" for n, ok, _, d in r['parse_checks']) + " |",
         "", f"- **Matched:** {show(r['matched'])}", f"- **Missing:** {show(r['missing'])}"]
    if r["not_in_skills"]:
        L.append(f"- **In bullets but not in Skills:** {', '.join(KW[k]['display'] for k in r['not_in_skills'])}")
    return "\n".join(L)


# ---------- batch mode ----------
def batch(date, min_score):
    sys.path.insert(0, str(ROOT / "scripts"))
    import tailor_resume as tr
    outdir = ROOT / "resumes" / date
    base_pdf = ROOT / "resume" / "Justin_Resume_base.pdf"
    if not base_pdf.exists():  # render the untailored master resume with the same layout
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page()
            pg.set_content(tr.render_html(tr.build(set(), []), 10.5, 0.5))
            pg.pdf(path=str(base_pdf), format="Letter", prefer_css_page_size=True); b.close()
    smap = json.loads((ROOT / "resume/skills_map.json").read_text())["addable"]
    rows, L = [], [f"# ATS check: tailored resumes for {date}", "",
                   "Each tailored resume is scored against its job's own description and compared with the untailored master "
                   "resume (`resume/Justin_Resume_base.pdf`). Scoring is explained at the top of `scripts/ats_check.py`. "
                   "A JD whose board has no public API is scored from its stored keyword list (marked ◇).", "",
                   "| Resume | Job | Master | Tailored | Change | Still missing (true gaps) |", "|---|---|---|---|---|---|"]
    details = []
    for company, jobs in tr.load_targets(date, min_score):
        pdf = outdir / f"Justin_Resume_{tr.company_slug(company)}.pdf"
        if not pdf.exists():
            continue
        for j in sorted(jobs, key=lambda j: -int(j["score"])):
            got = cached_jd(j["id"], j["url"])
            jd_text = got[1] if got else None
            title = (got[0] if got and got[0] else j["title"])
            a = score(base_pdf, title, jd_text, j["skills"].split(";"))
            b = score(pdf, title, jd_text, j["skills"].split(";"))
            gaps = [KW[k]["display"] for k in b["missing"] if k not in smap]
            fix = [KW[k]["display"] for k in b["missing"] if k in smap]
            rows.append((company, j, a, b))
            L.append(f"| [{pdf.name}]({pdf.name}) | {j['title']} ({j['location_bucket']}){'' if jd_text else ' ◇'} | {a['total']} | **{b['total']}** | "
                     f"{b['total'] - a['total']:+d} | {', '.join(gaps) or '-'}{(' · ⚠️ addable but missing: ' + ', '.join(fix)) if fix else ''} |")
            details += ["", f"## {company}: {j['title']} ({j['location_bucket']})", "", fmt(b, title, "(tailored) ")]
    (outdir / "ATS_REPORT.md").write_text("\n".join(L + details) + "\n")
    for company, j, a, b in rows:
        print(f"{a['total']:3d} -> {b['total']:3d}  {company} | {j['title']}")
    print(f"wrote {outdir / 'ATS_REPORT.md'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--resume")
    ap.add_argument("--jd-url"); ap.add_argument("--jd-file"); ap.add_argument("--title", default="")
    ap.add_argument("--date"); ap.add_argument("--min-score", type=int, default=64)
    a = ap.parse_args()
    if a.date:
        return batch(a.date, a.min_score)
    if not a.resume or not (a.jd_url or a.jd_file):
        ap.error("give --date, or --resume with --jd-url / --jd-file")
    if a.jd_url:
        got = fetch_jd(a.jd_url)
        if not got:
            sys.exit("That job board has no public API here; save the JD text to a file and use --jd-file.")
        title, jd = got
    else:
        title, jd = a.title, Path(a.jd_file).read_text()
    print(fmt(score(Path(a.resume), a.title or title, jd), a.title or title))


if __name__ == "__main__":
    sys.exit(main())
