#!/usr/bin/env python3
"""Mock ATS: grade a resume the way the job's own applicant-tracking system would.

Platform is picked from the job URL: *.myworkdayjobs.com -> Workday; everything else -> Greenhouse (the default,
also used for Ashby, Lever and company sites until they get their own mode).

  Workday mode (mocks HiredScore Spotlight + Fit & Gap, per Workday's docs):
    * splits the JD into basic (required) and preferred qualifications, one per bullet
    * keeps only "screenable" ones (a technology, degree, years or graduation date a resume can show);
      soft skills, office attendance, citizenship etc. go to the knockout list instead
    * marks each met / not met against the parsed resume, with the evidence
    * grade: A = all basic met + >=60% preferred met + average match >=0.7 · B = all basic met ·
             C = more than half of basic met · D = otherwise.   (60% / 0.7 / "more than half" are OUR guesses;
             Workday doesn't publish them.)  Pass = A or B.
    * notes when the req is campus/graduate: real HiredScore doesn't grade those, a recruiter reads the pile.
  Greenhouse mode (mocks Talent Matching, per Greenhouse's docs):
    * calibration from the JD: required skills (weight 3), preferred (2), others (1); job title; years asked
    * resume-only inputs: skills (semantic: synonyms map to one skill), job titles, years from employment dates
    * match = 0.6 skills + 0.2 title + 0.2 experience  (weights are OUR guesses; recruiters set their own)
    * Strong >= 0.80 · Good >= 0.65 · Partial >= 0.45 · Limited below · "Needs manual review" if parsing fails.
      Pass = Strong or Good.
  Both: a parse report (the fields an ATS autofills) and a knockout list (questions you answer on the form).

    python3 scripts/mock_ats.py --resume X.pdf --jd-file jd.txt --platform workday|greenhouse [--title T]
    python3 scripts/mock_ats.py --date 2026-11-26      # every tailored resume vs every job it's for
"""
import argparse, csv, json, re, subprocess, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import ats_check as ac  # keyword patterns, JD fetch/cache, section tagging

KW = ac.KW
TODAY = date.today()
MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
DATE = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? \d{4}"
CAMPUS = re.compile(r"(new grad|graduate|campus|university|early career|entry[- ]level|class of|20(26|27) start|\b2027\b)", re.I)
KNOCKOUT = [
    ("US citizenship / US person", r"(u\.?s\.? citizen|us person|u\.s\. person|itar|export control|permanent resident)"),
    ("Security clearance", r"(clearance|secret|\bts/sci\b)"),
    ("Visa sponsorship", r"(sponsor)"),
    ("On-site / in-office days", r"(on-?site|in[- ]office|in person|days per week|days a week|from a .* office|hybrid)"),
    ("Relocation", r"(relocat)"),
    ("Graduation window", r"(graduat\w* (by|between|in|from)|class of 20\d\d|20\d\d (start|graduat)|(spring|summer|fall|winter|december|may|june) 20\d\d)"),
]


# ---------------- resume parsing (what the ATS autofills) ----------------
def parse_date(s, end=False):
    if re.search(r"present|current", s, re.I):
        return TODAY
    m = re.match(r"([A-Za-z]{3})[a-z]*\.? (\d{4})", s.strip())
    return date(int(m[2]), MONTHS[m[1].lower()], 28 if end else 1) if m else None


def parse_resume(pdf):
    layout = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    flat = ac.resume_text(pdf)
    lines = [l.rstrip() for l in layout.splitlines()]
    sec, sections = None, {}
    for l in lines:
        h = l.strip().upper()
        if h in ("EXPERIENCE", "WORK EXPERIENCE", "PROJECTS", "EDUCATION", "TECHNICAL SKILLS", "SKILLS"):
            sec = h
            continue
        if sec and l.strip():
            sections.setdefault(sec, []).append(l)
    positions = []
    for l in sections.get("EXPERIENCE", sections.get("WORK EXPERIENCE", [])):
        m = re.match(rf"\s*(?P<title>[^•|]+?)\s*\|\s*(?P<company>.+?)\s{{2,}}(?P<start>{DATE})\s*[–—-]\s*(?P<end>{DATE}|Present)", l)
        if m:
            positions.append({"title": m["title"].strip(), "company": m["company"].strip(),
                              "start": parse_date(m["start"]), "end": parse_date(m["end"], end=True)})
    edu = " ".join(s.strip() for s in sections.get("EDUCATION", []))
    grad = re.search(rf"({DATE}|\b20\d\d\b)", edu)
    prof = {
        "name": next((l.strip() for l in lines if l.strip()), ""),
        "email": (re.search(r"[\w.+-]+@[\w-]+\.\w+", flat) or [None])[0],
        "phone": (re.search(r"\d{3}[-. )]\d{3}[-. ]\d{4}", flat) or [None])[0],
        "positions": positions,
        "degree": "B.S." if re.search(r"\b(B\.?S\.?|Bachelor)", edu) else ("M.S." if re.search(r"\b(M\.?S\.?|Master)", edu) else None),
        "school": (re.match(r"\s*(.+?)\s{2,}", sections.get("EDUCATION", [""])[0] + "  ") or [None, None])[1],
        "grad_date": grad[0] if grad else None,
        "text": flat,
    }
    prof["years_total"] = years_union([(p["start"], p["end"]) for p in positions])
    prof["years_swe"] = years_union([(p["start"], p["end"]) for p in positions
                                     if re.search(r"(engineer|developer|programmer)", p["title"], re.I)])
    issues = []
    for f in ("name", "email", "phone", "degree", "school"):
        if not prof[f]:
            issues.append(f"{f} not found")
    if not positions:
        issues.append("no work history parsed")
    if not prof["grad_date"]:
        issues.append("graduation date missing (Education has no date) -> autofill leaves it blank; "
                      "graduation-window questions and filters can't see it")
    prof["issues"] = issues
    return prof


def years_union(iv):
    iv = sorted((s, e) for s, e in iv if s and e)
    tot, cur = 0, None
    for s, e in iv:
        if cur and s <= cur[1]:
            cur = (cur[0], max(cur[1], e))
        else:
            if cur:
                tot += (cur[1] - cur[0]).days
            cur = (s, e)
    if cur:
        tot += (cur[1] - cur[0]).days
    return round(tot / 365.25, 1)


def has(skill, text):
    return ac.find(skill, text) > 0


# ---------------- knockouts (form questions, not resume) ----------------
def knockouts(jd):
    out = []
    for name, pat in KNOCKOUT:
        m = re.search(rf"[^.\n]*{pat}[^.\n]*", jd, re.I)
        if m:
            out.append((name, m[0].strip()[:160]))
    return out


# ---------------- Workday / HiredScore mock ----------------
ANY = re.compile(r"(\bor\b|and/or|one of|such as|e\.g\.|at least one|any of|similar)", re.I)
SOFT_ONLY = re.compile(r"(communicat|team|collaborat|passion|curious|ownership|attention to detail|multitask|adapt|"
                       r"customer|self-start|interpersonal|problem[- ]solv|learn)", re.I)


def qualifications(jd):
    items = {"basic": [], "preferred": []}
    for tag, s in ac.jd_sections(jd):
        if tag == "other" or len(s) < 12 or s.endswith(":") and len(s) < 60:
            continue
        if re.fullmatch(r"[A-Za-z /&'-]+:?", s) and len(s) < 45:  # a heading
            continue
        items["basic" if tag == "required" else "preferred"].append(s.lstrip("-•* ").strip())
    return items


def evaluate(q, prof):
    t = prof["text"]
    kws = [k for k in KW if ac.find(k, q)]
    yrs = ac.required_years(q)
    if re.search(r"(ph\.?d|master'?s|\bm\.?s\.?\b)", q, re.I) and not re.search(r"(bachelor|b\.?s\.?\b|\bbs\b|or equivalent)", q, re.I):
        return {"q": q, "screenable": True, "met": prof["degree"] in ("M.S.",), "score": 0.0, "why": "asks for MS/PhD"}
    if yrs == 0:
        return {"q": q, "screenable": True, "met": True, "score": 1.0, "why": "0 years accepted"}
    if yrs is not None:
        pro = re.search(r"(professional|industry|work)", q, re.I)
        have = prof["years_swe"] if pro else prof["years_total"]
        newgrad_ok = re.search(r"new grad|or equivalent", q, re.I)
        ok = have >= yrs or bool(newgrad_ok)
        return {"q": q, "screenable": True, "met": ok, "score": 1.0 if ok else min(have / yrs, 1),
                "why": f"asks {yrs}+ yrs; resume shows {have} yrs {'SWE-titled' if pro else 'total'}" + (" (new grad accepted)" if newgrad_ok else "")}
    if re.search(r"(bachelor|\bb\.?s\.?\b|\bbs\b|degree)", q, re.I) and not kws:
        return {"q": q, "screenable": True, "met": prof["degree"] is not None, "score": 1.0 if prof["degree"] else 0.0,
                "why": f"degree found: {prof['degree']}"}
    if re.search(r"(graduat|class of)", q, re.I):
        ok = prof["grad_date"] is not None
        return {"q": q, "screenable": True, "met": ok, "score": 1.0 if ok else 0.0,
                "why": "graduation date on resume" if ok else "no graduation date on resume -> can't be verified"}
    if not kws:
        return {"q": q, "screenable": False, "met": None, "score": None, "why": "not screenable from a resume"}
    found = [k for k in kws if has(k, t)]
    frac = len(found) / len(kws)
    any_mode = bool(ANY.search(q))
    met = bool(found) if any_mode else frac >= 2 / 3
    return {"q": q, "screenable": True, "met": met, "score": 1.0 if (any_mode and found) else frac,
            "why": f"{'any of' if any_mode else 'needs'} {', '.join(KW[k]['display'] for k in kws)}; "
                   f"found {', '.join(KW[k]['display'] for k in found) or 'none'}"}


def workday_grade(prof, jd, title):
    qs = qualifications(jd)
    if not qs["basic"]:  # no labelled sections: treat every keyword/degree/years line as basic
        qs["basic"] = [s for _, s in ac.jd_sections(jd) if any(ac.find(k, s) for k in KW) or ac.required_years(s)]
    ev = {k: [evaluate(q, prof) for q in v] for k, v in qs.items()}
    b = [e for e in ev["basic"] if e["screenable"]]
    p = [e for e in ev["preferred"] if e["screenable"]]
    bmet = sum(e["met"] for e in b)
    pmet = sum(e["met"] for e in p)
    scores = [e["score"] for e in b + p]
    avg = sum(scores) / len(scores) if scores else 0
    if b and bmet == len(b):
        grade = "A" if ((not p or pmet / len(p) >= 0.6) and avg >= 0.7) else "B"
    elif b and bmet > len(b) / 2:
        grade = "C"
    elif b:
        grade = "D"
    else:
        grade = "Ungraded"
    return {"platform": "Workday", "result": grade, "passed": grade in ("A", "B"),
            "detail": f"basic {bmet}/{len(b)} met · preferred {pmet}/{len(p)} met · avg match {avg:.2f}",
            "campus": bool(CAMPUS.search(title)), "items": ev}


# ---------------- Greenhouse / Talent Matching mock ----------------
TITLE_STOP = {"i", "ii", "iii", "new", "grad", "graduate", "early", "career", "junior", "jr", "associate", "level", "the", "and",
              "of", "multiple", "levels", "2027", "2026", "sr", "senior", "staff", "starlink", "starship"}


def greenhouse_grade(prof, jd, title, fallback_skills=None):
    if not prof["positions"] or len(prof["text"].split()) < 150:
        return {"platform": "Greenhouse", "result": "Needs manual review", "passed": False, "detail": "resume not parsed"}
    cal = ac.jd_keywords(jd) if jd else {s: 2 for s in (fallback_skills or []) if s in KW}
    got = {k: w for k, w in cal.items() if has(k, prof["text"])}
    skill = sum(got.values()) / (sum(cal.values()) or 1)
    words = [w for w in re.findall(r"[a-z]+", re.sub(r"\(.*?\)", "", title.lower())) if w not in TITLE_STOP and len(w) > 2]
    best = 0.0
    for pos in prof["positions"]:
        pt = pos["title"].lower()
        hit = sum(1 for w in words if re.search(rf"\b{w[:6]}", pt))
        best = max(best, hit / len(words) if words else 1)
    yrs = ac.required_years(jd or "")
    exp = 1.0 if not yrs else min(prof["years_total"] / yrs, 1.0)
    match = 0.6 * skill + 0.2 * best + 0.2 * exp
    tier = "Strong Match" if match >= .80 else "Good Match" if match >= .65 else "Partial Match" if match >= .45 else "Limited Match"
    return {"platform": "Greenhouse", "result": tier, "passed": tier in ("Strong Match", "Good Match"),
            "detail": f"match {match:.2f} = skills {skill:.2f}×0.6 + title {best:.2f}×0.2 + experience {exp:.2f}×0.2"
                      f" (asks {yrs if yrs is not None else 'no'} yrs; resume {prof['years_total']} yrs from job dates)",
            "matched": [KW[k]["display"] for k in got], "missing": [KW[k]["display"] for k in cal if k not in got],
            "source": "full JD" if jd else "keyword list only"}


def platform_of(url):
    return "workday" if "myworkdayjobs.com" in (url or "") else "greenhouse"


def grade(pdf, jd, title, platform, fallback_skills=None):
    prof = parse_resume(pdf)
    r = workday_grade(prof, jd, title) if platform == "workday" else greenhouse_grade(prof, jd, title, fallback_skills)
    r["parse_issues"], r["knockouts"] = prof["issues"], knockouts(jd or "")
    r["profile"] = {k: prof[k] for k in ("degree", "grad_date", "years_total", "years_swe")}
    r["profile"]["positions"] = [f"{p['title']} @ {p['company']}" for p in prof["positions"]]
    return r


def fmt(r):
    L = [f"**{r['platform']} mock: {r['result']}** {'✅ PASS' if r['passed'] else '❌ FAIL'} · {r['detail']}"]
    if r.get("campus") and r["platform"] == "Workday":
        L.append("- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.")
    if r["platform"] == "Workday":
        for k in ("basic", "preferred"):
            for e in r["items"][k]:
                mark = "⚪" if not e["screenable"] else ("✅" if e["met"] else "❌")
                L.append(f"- {mark} *{k}* — {e['q'][:110]} → {e['why']}")
    else:
        L.append(f"- Matched: {', '.join(r['matched']) or '-'}")
        L.append(f"- Missing: {', '.join(r['missing']) or '-'}  ({r['source']})")
    L.append(f"- Parsed: {r['profile']['degree']}, grad date {r['profile']['grad_date'] or '**missing**'}, "
             f"{r['profile']['years_total']} yrs total / {r['profile']['years_swe']} yrs SWE-titled; " + "; ".join(r["profile"]["positions"]))
    if r["parse_issues"]:
        L.append("- ⚠️ Parse issues: " + "; ".join(r["parse_issues"]))
    if r["knockouts"]:
        L.append("- 📝 Knockout questions to expect (answered on the form, not graded from the resume): " +
                 "; ".join(f"**{n}**" for n, _ in r["knockouts"]))
    return "\n".join(L)


def batch(d, min_score):
    import tailor_resume as tr
    outdir = ROOT / "resumes" / d
    rows, details, fails = [], [], 0
    for company, jobs in tr.load_targets(d, min_score):
        pdf = outdir / f"Justin_Resume_{tr.company_slug(company)}.pdf"
        for j in sorted(jobs, key=lambda j: -int(j["score"])):
            got = ac.cached_jd(j["id"], j["url"])
            jd, title = (got[1], got[0] or j["title"]) if got else (None, j["title"])
            plat = platform_of(j["url"])
            if plat == "workday" and not jd:
                plat_note = " (no JD text; fell back to Greenhouse mode)"
                plat = "greenhouse"
            else:
                plat_note = ""
            r = grade(pdf, jd, title, plat, j["skills"].split(";"))
            fails += not r["passed"]
            rows.append(f"| [{pdf.name}]({pdf.name}) | {j['title']} ({j['location_bucket']}) | {r['platform']}{plat_note} | "
                        f"{r['result']} | {'✅' if r['passed'] else '❌'} |")
            details += ["", f"## {company}: {j['title']} ({j['location_bucket']})", "", fmt(r)]
    head = [f"# Mock ATS results: resumes for {d}", "",
            "Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, "
            "Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. "
            "Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.", "",
            f"**{len(rows) - fails}/{len(rows)} pass.**", "",
            "| Resume | Job | ATS | Result | Pass |", "|---|---|---|---|---|"]
    (outdir / "MOCK_ATS_REPORT.md").write_text("\n".join(head + rows + details) + "\n")
    print(f"{len(rows) - fails}/{len(rows)} pass -> {outdir / 'MOCK_ATS_REPORT.md'}")
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--resume"); ap.add_argument("--jd-file"); ap.add_argument("--jd-url")
    ap.add_argument("--title", default=""); ap.add_argument("--platform", choices=["workday", "greenhouse"])
    ap.add_argument("--date"); ap.add_argument("--min-score", type=int, default=64)
    a = ap.parse_args()
    if a.date:
        return batch(a.date, a.min_score)
    if not a.resume or not (a.jd_file or a.jd_url):
        ap.error("give --date, or --resume with --jd-file/--jd-url")
    if a.jd_url:
        got = ac.fetch_jd(a.jd_url)
        if not got:
            sys.exit("Couldn't fetch that JD; save it to a file and use --jd-file.")
        title, jd = got
    else:
        title, jd = a.title, Path(a.jd_file).read_text()
    plat = a.platform or platform_of(a.jd_url)
    r = grade(Path(a.resume), jd, a.title or title, plat)
    print(fmt(r))
    return 0 if r["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
