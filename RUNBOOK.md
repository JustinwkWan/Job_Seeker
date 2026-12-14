# Runbook

The scheduled tasks follow this file. Edit it to change how the search behaves.

---

## Daily run (every day, ~10:45am Pacific)

**Freshness rule — the core of this search.** Justin only wants postings **from the last 24 hours**, measured by
the **company's own posting date**, not the date a job list picked it up. "Fresh" means posted since the previous
day's run: a timestamp within 24 hours of now, or, where only a date is shown, today or yesterday (Pacific).
A job list adding a req that the company posted weeks ago is **stale**, and stale postings are dropped: not scored,
not shown, just counted. If a page shows no posting date at all, fall back to the list's date and say so.
The run is daily, weekends included, so nothing ages out between runs.

**Catch-up window (added 2026-12-09, Justin's request).** The job lists lag by hours, so a req posted in the morning
before the previous run often reaches the lists only after that run, and the strict 24-hour rule then drops it
forever (Dec 9: Persona AI, Rockwell, JPMorgan and 8 more). So a posting also counts when its company posting date
is **up to 36 hours old** (the 12 hours before the previous run) **and it is not already in `data/jobs.csv`**.
Score it like any other posting, with freshness **2**, and mark it **⏪** in the daily file. Older than 36 hours
is stale. The watchlist and board scans use `--days 1.5` so their exact-timestamp boards cover the same window.

**Excluded companies:** skip every company listed in `data/excluded_companies.json` (currently Amazon/AWS,
TikTok and ByteDance). `fetch_listings.py` drops them automatically; also leave them out of web searches,
the "Not read yet" table, and every section of the daily file.

**Blocked websites:** never visit or link any site in `data/blocked_sites.json` (currently jobright.ai).
Don't WebFetch a URL on those domains, pass them as `blocked_domains` on **every** WebSearch, and never use
one as a job's link anywhere in the daily file. `fetch_listings.py` blanks candidate URLs on blocked sites
(`url: ""`). For those postings (mostly the ones sourced from jobright), go to the **company's own careers
site / ATS** instead and read, date-check and score the job from there: search `"<company>" "<exact title>"`
restricted to the ATS domains plus the company's careers domain (if you don't know it, one WebSearch for
`"<company>" careers` finds it), and use that official page as the job's link. The jobright GitHub list (github.com)
is still used as a candidate source; only jobright.ai itself is blocked.

**Scope (broadened 2026-11-30): every new-grad / entry-level software role in the US or remote US.** Any US
city or state counts (bucket `Other US` beside Seattle / California / New York / Remote). Non-US postings are
dropped. Titles that say new grad / early career / entry level / university grad also pass the softer title
excludes (QA/test, embedded, data, solutions/support engineer) so the score decides; senior, intern, hardware,
clearance and non-engineering titles are still dropped. This roughly quintuples the candidate count (20 → ~100
on 2026-11-30).

**No reading cap; read in the main run, in parallel batches.** Read the description of **every** fresh candidate.
**Do not hand page reading to subagents:** in an unattended scheduled run their WebSearch/WebFetch calls wait on a
permission prompt nobody answers, and every fetch fails (2026-12-01 and 12-02: 165 postings left "Not read").
Instead issue 8–10 WebSearch/WebFetch calls per turn from the main run. Greenhouse, Ashby and Lever postings can
also be read through their public JSON APIs from the shell. A run that ends with more than 10 "Not read" postings
must say why at the top of the daily file.

1. **Pull candidates**
   ```bash
   python3 scripts/fetch_listings.py --days 1 --out /tmp/candidates.json
   ```
   This clones seven community job lists from GitHub (SimplifyJobs, vanshb03, speedyapply SWE + AI, jobright,
   resumax, dreamworkhq),
   keeps postings the lists date today or yesterday that match the roles and locations in `profile.md`,
   merges the same job listed in several places, and drops anything already in `data/jobs.csv`.
   The list date is only a first filter; step 3 checks the company's own date.

1b. **Check the watchlist companies** (`data/watchlist.json`, ~20 Seattle-area employers Justin picked)
   ```bash
   python3 scripts/fetch_watchlist.py --days 1.5 --out /tmp/watchlist.json
   ```
   This queries Workday, Greenhouse, and Ashby boards directly (exact first-published timestamps on
   Greenhouse/Ashby) and returns entry-level software roles in his locations **with the full job description
   included**, so score these from the `description` field without fetching the page. Watchlist jobs go first
   and are labeled ⭐ Watchlist in the daily file. Takes ~2 minutes. **Shield AI is Justin's top target**
   (`"any_us_location": true`): its software reqs in any US office are kept with location bucket `Other US`
   (Arlington VA, Dallas, Boston, "United States"), so score and list them like any other watchlist job and
   note the office plus any SECRET-clearance or in-person requirement in the notes. For each `"type": "search"` company
   (Meta, Google, Stripe, Uber, Oracle, PACCAR, Alaska Airlines, Costco, Redfin), run one WebSearch such as
   `"<company>" software engineer (new grad OR "early career" OR "entry level" OR university) Seattle`
   with `allowed_domains` set to that company's `domains`, and keep only postings from the last 24 hours.
   If a board errors, note it in the daily file and continue.

1c. **Wider net: plain Software Engineer / Backend Engineer roles** (`data/boards.json`, ~120 tech-company boards)
   ```bash
   python3 scripts/fetch_watchlist.py --file data/boards.json --days 1.5 --out /tmp/boards.json
   ```
   Same script and output fields as 1b, but over a wider set of Greenhouse / Ashby / Lever boards, and these
   jobs are **not** labeled ⭐ Watchlist (source `boards`). Titles don't need "new grad" or "I": any software /
   backend / full-stack / AI-ML engineer title without a senior qualifier (Senior, Staff, Principal, Lead, III+)
   is checked. **Experience rule:** the script drops a posting whose description asks for more than 2 years
   (`MAX_YOE = 2`). When you score one, confirm the required years yourself: keep it only if the *required*
   experience is 2 years or less (0–2, 1+, 2+, "2–4" all pass; 3+ goes under Not eligible). A posting that names
   no years and no level is scored as 0–2 years (level fit 17) and flagged "no level stated". Takes ~1–2 minutes.
   To add a company, copy an entry in `data/boards.json` (the slug is in its job-board URL).

2. **Supplementary searches (5–8 WebSearch calls)** for early-career roles the lists miss, restricted to
   ATS domains (`jobs.ashbyhq.com`, `job-boards.greenhouse.io`, `jobs.lever.co`), e.g.:
   - "new grad" "software engineer" 2026 (no location, US-wide)
   - "entry level" "software engineer" remote United States
   - "Software Engineer I" (Austin OR Boston OR Chicago OR Denver OR Atlanta)
   - "Software Engineer I" Seattle
   - "AI Engineer" entry level OR "0-2 years"
   - "Backend Engineer" new grad remote
   - "Software Engineer I" New York
   - "Machine Learning Engineer I" California
   - "Software Engineer" "0-2 years" OR "1+ years" Seattle
   - "Backend Engineer" "0-2 years" OR "1+ years of experience"
   Search results carry no dates, so open each hit that isn't already in `data/jobs.csv` and keep it only
   if its posting date is within the last 24 hours.

3. **Read every fresh candidate's job description.** Watchlist and boards jobs already carry their description
   (score them from it). Watchlist jobs first, then Seattle and Remote, then California / New York, then
   Other US, each by `title_prescore`. Job URLs from the candidates file can't be fetched directly; for each, WebSearch
   `"<company>" "<exact title>"` with `allowed_domains` set to the ATS domains above plus the company's careers
   domain if known (e.g. pinterestcareers.com, careersatdoordash.com, careers.microsoft.com), then WebFetch the
   matching result. If no official page turns up, retry once without `allowed_domains` (still with the blocked
   sites as `blocked_domains`); an aggregator copy (builtin, techstars, anitab, freehire, employbl,
   general-catalyst/8vc job boards) is fine, but check the location matches and use the company's posting date,
   not the aggregator's. Never fall back to a blocked site.
   - **First check the posting date.** Older than 24 hours → **stale**: stop reading, record it, move on.
   - If a page won't load or has no requirements text after the retry, list it under "Not read yet"
     (with no link if the only one found is on a blocked site).
   - Otherwise extract: posting date, required quals, preferred quals, YOE, degree, graduation window,
     location, salary, clearance/export control, and every named technology.

4. **Score** each fresh posting you read with `rubric.md` against `profile.md`. Apply the eligibility gate first.
   A class-of-2027 graduation window is **not** a gate: score it (level fit 15) and add the 🎓 flag.

5. **Append every posting you looked at to `data/jobs.csv`**: scored, not eligible, not read yet, **and stale**
   (tier `Stale`, `jd_read=no`, `flags` = the company's posting date). Recording stale ones keeps them from being
   re-read tomorrow. Columns:
   `date_found,id,company,title,location_bucket,locations,url,date_posted,category,jd_read,eligible,score,tier,yoe_required,grad_window,salary,skills,missing_keywords,flags,source`
   - `date_posted`: the company's posting date when you found one, otherwise the list's date.
   - `skills`: semicolon-separated **canonical** names (vocabulary below) of every technology the JD names. Empty if not read.
   - `missing_keywords`: canonical names from the JD that are not on the resume.
   - `source`: semicolon-separated list from the candidate's `sources` (`simplify`, `vansh`, `speedyapply`, `speedyapply-ai`, `jobright`, `resumax`, `dreamworkhq`, `watchlist`, `boards`), or `search`.
   - resumax mixes new-grad and experienced roles, so apply the 2-years-or-less rule strictly there. dreamworkhq links go to
     dreamworkhq.com pages: use them to read the JD if needed, but link the company's own posting when you can find it.
   - `flags`: include `class-of-2027 window` when it applies, so the monthly report can track it.
   - Use Python's `csv` module to append; never hand-edit quoting.

6. **Build the application materials immediately after scoring**, for every job scoring 65 or more (Apply today +
   Worth a look), every run. Do 6a–6f for each job before writing the daily file.

6a. **Tailored resume** (reads today's rows from `data/jobs.csv`, so step 5 comes first):
   ```bash
   python3 scripts/tailor_resume.py --date YYYY-MM-DD
   ```
   One PDF per company, `resumes/YYYY-MM-DD/Justin_Resume_<Company>.pdf` (spaces and punctuation dropped; a company
   with several qualifying reqs gets one resume covering all of them), plus `resumes/YYYY-MM-DD/README.md` listing
   what was added and the verification results. The script adds to Technical Skills only the JD keywords Justin has
   but doesn't list (from `resume/skills_map.json`, each with its proof), never a true gap. It reorders Projects by
   relevance and keeps everything on one US Letter page (font never below 9.5pt).
   It exits non-zero if any resume fails a check: 1 page, Letter size, file name, every original bullet present,
   every added keyword printed, every addition backed by evidence, and no word on the page that isn't from the master
   resume or an approved keyword. **Fix the failure before committing; never commit a failing resume.**
   In the daily file, add a `- **Tailored resume:** [Justin_Resume_<Company>.pdf](../resumes/YYYY-MM-DD/Justin_Resume_<Company>.pdf)`
   line to each Apply today / Worth a look job (65+). Note any true gap the resume can't cover in the summary.
   When the master resume changes, update `resume/base.json`. When Justin confirms a new skill, add it to `resume/skills_map.json`.

6b. **ATS-check the tailored resumes** against each job's own description:
   ```bash
   python3 scripts/ats_check.py --date YYYY-MM-DD
   ```
   It writes `resumes/YYYY-MM-DD/ATS_REPORT.md`, scoring each tailored resume out of 100 and comparing it with the
   untailored master. The parts are hard-skill match (45), skills placement (10), job title (10), education (10),
   experience (10) and parseability (15). JD text comes from the Greenhouse / Ashby / Lever public APIs and is cached
   in `data/jd/`. Other boards fall back to the stored keyword list (◇). If the report shows "addable but missing",
   the tailoring missed a skill Justin has: add its JD wording to `resume/skills_map.json` / `resume/ats_keywords.json`
   and rebuild. Link the report from the daily file and mention the before → after scores of the top jobs in the summary.
   One-off check: `python3 scripts/ats_check.py --resume <pdf> --jd-url <greenhouse/ashby/lever url>` (or `--jd-file jd.txt`).

6c. **Mock ATS: make sure every tailored resume passes the ATS its job is posted on.**
   ```bash
   python3 scripts/mock_ats.py --date YYYY-MM-DD
   ```
   The platform comes from the job link: `myworkdayjobs.com` uses the **Workday** mock (HiredScore A–D, where passing is
   A or B). Everything else defaults to the **Greenhouse** mock (Talent Matching Strong/Good/Partial/Limited, where
   passing is Strong or Good). Run `tailor_resume.py` first so the JD text is cached in `data/jd/`; the tailoring then
   uses every keyword in the full JD. The script writes `resumes/YYYY-MM-DD/MOCK_ATS_REPORT.md` and exits non-zero if any
   resume fails. To fix a failure:
   - Check the report's missing items. If one is a skill Justin has, add it to `resume/skills_map.json` (with evidence)
     or `resume/ats_keywords.json`, then rebuild and re-run.
   - If it still fails, the blockers are true gaps or unknowns (MS/PhD, 3+ years, missing tech). **Never add a skill
     Justin doesn't have to make it pass.** Keep the resume, mark it ❌ in the daily file with the blocking items, and
     say so in the summary.
   In the daily file, put the mock result next to each tailored resume link (e.g. "Greenhouse: Strong Match ✅").
   Also list the knockout questions the report flags (citizenship, clearance, sponsorship, on-site, graduation window).

6d. **Write a new cover letter for every 65+ job, every run** (one per role; same-role reqs in two cities share one):
   write `applications/YYYY-MM-DD_<Company>_<Role>/cover_letter.md` from the job description, the master resume
   (`resume/base.json`) and `data/application_answers.json` → `experience_for_questions`. About 250–350 words, one page.
   Claim only what those files back up; never claim a true gap. Don't put work-authorization, citizenship, ITAR,
   or self-ID answers in the cover letter. Graduation date stays out. **Always say Justin is willing to work from anywhere** (any location, including fully
   on-site). Style: direct and factual, no em or en
   dashes, no "it's not X, it's Y" pivots, no promotional tone, no padding to lists of three.
   Render it: `python3 scripts/cover_letter_pdf.py <dir>/cover_letter.md --company <Company>` (must be 1 page).
6e. **Essay answers**: write `<dir>/answers.md` with answers to every free-text question the form asks (or is likely
   to ask: "Why <Company>?", "most challenging project"). Reuse an earlier company-wide answer when one exists
   (e.g. `applications/*SpaceX*/answers.md` → "Why SpaceX?") and add a role-specific line.
6f. **Add each job to `applications/QUEUE.md`** (next number, job, score, official apply link, resume path,
   application folder, empty Status). First confirm the posting is still open on the company's own page and use that
   page as the apply link (never an aggregator such as jobfound.org); a closed posting gets Status `closed` and no form.

7. **Write `daily/YYYY-MM-DD.md`** using the layout of the most recent file in `daily/`:
   summary line (candidates pulled, fresh, stale dropped, read, scored) → **Apply today** (**every** job scoring 80+,
   best first; no cap and no topping up with lower scores, so if nothing hits 80, say so) → **Worth a look** →
   **Stretch / Skip** → **Not eligible** (reason) → **Not read yet** (every fresh posting whose page couldn't be read,
   as a table) → **Resume notes** (keyword gaps that showed up in 2+ postings today).
   - **At most 3 jobs per company across the scored tiers** (Apply today / Worth a look / Stretch). Show that
     company's best 3 there; put the rest in a compact **More from <company>** table (score, title, location, link,
     one-line note) right after Stretch / Skip.
   - **Stale postings aren't shown.** Give one line: "N stale postings dropped (company date older than 24h)".
   - Each job in Apply today and Worth a look: company, title, score, location, salary, posted date, apply link,
     a one-line score breakdown, why it fits, matched keywords, missing keywords split into "you have it, add it"
     vs "true gap", and one resume tweak. Lower tiers can be table rows.
   - If no fresh postings turned up at all, still write the file saying so.
   - Each 65+ job gets its tailored resume link, mock-ATS result and cover letter link.

8. **Commit and push**: `git add -A && git commit -m "Daily search YYYY-MM-DD: N fresh, M scored" && git pull --rebase && git push`.

9. **Notify**: the count of fresh postings, how many scored 65+ and 80+, the top 3 with scores and links, and how
   many new QUEUE.md rows are ready for the apply run.

### Model tiers (three scheduled tasks, set 2026-11-30)

| Run | Scheduled task | Model | When (Pacific) | Why this tier |
|---|---|---|---|---|
| Search, score, resumes, cover letters, essays (steps 1–9) | Daily job search | Opus | 10:45 | Writing quality and scoring judgment matter most |
| Fill applications ("Apply" section) | Daily apply | Sonnet | started by the search run after its push (fallback 14:17) | Long browser sessions; reliable but cheaper |
| Gmail → sheet ("Tracker" section) | Application tracker | Haiku | 19:43 | Simple email classification and row updates |

The search run starts the apply run itself (fire_trigger on "Daily apply") as soon as its push succeeds. The apply
task's own 14:17 schedule is a fallback: it skips if main already has an "Apply run <today>" commit, so the apply
run always makes that commit, even when nothing was filled.

---

## Apply (the "Daily apply" scheduled task, Sonnet; also run on request)

Justin wants every **Apply today (80+) and Worth a look (65–79)** job filled in end to end in his own Chrome, stopped with **only the Submit
button left**. He reviews and presses Submit himself. **Never click Submit / Send / Apply on the final step.**

0. **Skip Workday** (`*.myworkdayjobs.com`, decided 2026-11-30): it needs Justin's sign-in nearly every time.
   Don't open it; set the row's Status to `Workday: Justin applies` and list it in the notification with its
   apply link, resume and cover letter so he can do it himself.
0b. **Fill in parallel.** Split the remaining rows into 3–5 groups (at most 4 forms each) and give each group to
   a subagent (Agent tool, model `sonnet`) with this section, the row's paths and the answer bank. Each subagent
   opens its **own** new tabs, never touches another agent's tab, focuses a field in its own tab immediately
   before typing, and reads every field back at the end. It returns, per row: status, tab id, blanks left,
   agreements left for Justin, new questions. The main run merges the results into QUEUE.md and commits once.
   If a subagent reports text landing in the wrong field or tab, has no Chrome tools, or its tool calls are
   refused or time out waiting for permission (seen with subagent web fetches in unattended runs), stop the
   parallel run and finish the remaining rows one at a time in the main run.
   The apply run must run **on Justin's computer** (the scheduled task requires it): a cloud run has no Chrome.
1. **Check the browser first.** Load the `chrome-browser` skill and use Claude in Chrome (his signed-in Chrome),
   one new tab per application. Materials are already built (step 6). If Chrome or the computer can't be reached, skip step 2 and
   say "Browser not reachable: forms not filled" at the top of the daily file's Apply section and in the notification.
2. **Fill the form** at the official apply link, in QUEUE.md order, one tab per job:
   - Every answer comes from `data/application_answers.json`, including work authorization, sponsorship,
     ITAR/US-person and voluntary self-identification (kept in the repo at Justin's request, 2026-11-30).
   - **Use the Claude in Chrome extension** (`mcp__claude-in-chrome__*`). Its clicks are trusted input, and its
     `file_upload` tool attaches files directly. If it isn't connected, stop and tell Justin before falling back
     (see "Fallback: AppleScript Chrome control" below); don't spend the run debugging the fallback.
   - Upload the tailored resume `resumes/YYYY-MM-DD/Justin_Resume_<Company>.pdf` and the cover-letter PDF with
     `file_upload` from the local clone. Greenhouse's CSP blocks fetching them from GitHub inside the page.
   - Transcript asked for: upload `Justin_Wan_UW_Unofficial_Transcript.pdf` from Justin's private Google Drive (Drive
     connector; download it outside the clone and never commit it, the repo is public). Education facts (GPA 3.59, Bothell) follow the transcript since 2026-12-08; graduation / end date is June 2026 and start
     Sep 2022 (Justin, 2026-12-10). Salary fields: 80th percentile of the posted band (answer bank).
   - "How did you hear": LinkedIn. "Worked here before": No. Start date: two weeks from today's date.
   - A question the saved answers don't cover: leave it blank, add it to `questions_for_justin` in
     `data/application_answers.json`, list it in the daily file, and ask Justin in the notification. When he
     answers, move the answer into its section and delete it from `questions_for_justin`.
   - Optional fields the answer bank has nothing for (Twitter, "other website", etc.) may stay blank and do not
     block auto-submit (Justin, 2026-12-12). Required fields still must be filled from the bank or tailored files.
   - If the site needs an account, a password, an email code or a CAPTCHA, stop on that form and list it as
     "needs you: sign-in". Never create accounts or enter passwords.
   - **Before stopping, read every field back** (value shown and no "required" error) and fix any that didn't take.
     A dropdown that shows a value can still be empty to the form if it was set programmatically.
   - Leave the tab open on the final review page with Submit unclicked.

3. **Report**: update each job's Status in QUEUE.md (`filled, waiting for Submit` / `needs you: sign-in` /
   `closed`; `submitted` once Justin confirms). In today's daily file, add an "Applications ready to submit" table
   (company, role, tab/link, cover letter, blanks left). Commit ("Apply run YYYY-MM-DD: N filled"), `git pull --rebase`,
   push, and notify: forms waiting for Submit first (or "Browser not reachable: forms not filled"), then sign-ins
   needed, then questions for Justin.

### Per-site notes

**Greenhouse** (`job-boards.greenhouse.io`): one page. Dropdowns are react-select comboboxes; open each with a real
click and click the option. Setting them through JavaScript (react-select `selectOption`) displays the value but the
form still reports the field as required on Submit (found 2026-11-30, SpaceX #1). Fast method that works (SpaceX #2–3):
focus the field's input by its label with `javascript_tool`, then use real keystrokes (`computer` type) to filter,
and press Return to pick the highlighted option; wait 2 s before Return on School/Degree/Discipline/Location, and
press Escape after the multi-select Active Security Clearance. Batch a whole form in one `browser_batch`. School, Degree and Discipline
search as you type; Location (City) needs the typed city, then pick "Bellevue, Washington, United States".
GPA is a 0.1-step list: 3.59 → "3.6 out of 4.0". Race appears only after Hispanic/Latino = No.
Cloud-browser test (2026-12-14): from the cloud workspace's headless Chromium, Greenhouse accepted the filled form but then asked for an 8-character code emailed to Justin, so cloud submits don't work there; Ashby's invisible reCAPTCHA would likely flag it too. Use Claude in Chrome.

**Workday** (`*.myworkdayjobs.com`): **skipped by the apply run since 2026-11-30** (Justin applies himself). Notes
kept for when he asks for help on one. Every company is a separate tenant with its own account.
- Sign-in: Workday requires an account per company. Never create it or type a password: stop on the sign-in page,
  mark the job "needs you: sign-in", and continue once Justin has signed in (Chrome keeps the session).
- Flow: Apply → "Apply Manually" (skip "Autofill with Resume", which creates duplicate, mis-parsed entries) →
  My Information → My Experience → Application Questions → Voluntary Disclosures → Self Identify → Review.
  Stop on **Review**; the Submit button is there.
- My Information: "How did you hear" is a nested picker (pick the source category, then LinkedIn); "Previously
  worked here": No; country United States; phone type Mobile.
- My Experience: add the Digital Omni internship and the UW roles from `resume/base.json`, Education (UW, B.S.
  Computer Science & Software Engineering if listed, else Computer Science; start Sep 2022, end June 2026 per Justin 2026-12-10), then upload the tailored resume with `file_upload` on the resume drop zone.
  Leave Websites/LinkedIn filled from the answer bank.
- Dropdowns are buttons that open a listbox; multi-selects are search boxes with checkboxes. Dates are MM/YYYY
  segmented fields: type the digits into each segment.
- Self Identify (disability form CC-305) needs a name and today's date plus the disability answer from the bank.
- Each page validates on "Save and Continue"; read the error banner at the top and fix before moving on.
- **Workday sign-in helper (2026-12-13):** Justin double-clicks the "Workday Sign-in" Desktop app (or runs `./tools/workday-signin.sh --from-queue`) himself. It signs in to each waiting Workday job in his normal Chrome through AppleScript (Chrome setting: Allow JavaScript from Apple Events), in a minimized window it closes afterwards, using the Keychain password, then notifies him. Chrome keeps those sign-ins, so the apply run (or "Workday is ready") opens its own tabs already signed in and fills each job to Review. Claude never starts the helper itself (it enters a password). Note: Workday shows the progressBar on the Create Account/Sign In page too, so check for the email/password boxes, not the progress bar.

### Fallback: AppleScript Chrome control (`mcp__remote-devices__Control_Chrome__*`)
Only when the extension can't connect. Needs Chrome → View → Developer → **Allow JavaScript from Apple Events**
(turn it off afterward). Its JavaScript runs in an isolated world and its events are untrusted, so react-select and
Workday dropdowns won't open. It is good for text fields and uploads only (files relayed from a github.com tab with
`postMessage`, since the job site's CSP blocks GitHub). Leave dropdowns to Justin and say so.

---

## Tracker (the "Application tracker" scheduled task, Haiku, 19:43 Pacific)

Sheet: **Job Application Tracker**, https://docs.google.com/spreadsheets/d/1r4XD2En0-kF5BoFAUTWw9RxJeaFbAzebGfUZQfwHVkE
(id `1r4XD2En0-kF5BoFAUTWw9RxJeaFbAzebGfUZQfwHVkE`). Tab `Applications` has one row per job (65+), tab `Summary`
counts statuses with formulas. Columns: Date found | Company | Role | Location | Score | Tier | Job board |
Apply link | Resume | Cover letter | Status | Date applied | Last updated | Latest email | Next step | Notes.
Links are `=HYPERLINK(url,"label")` formulas; resume and cover-letter links point at the files on GitHub.

Status values (dropdown): To check, Materials ready, Filled, waiting for Submit, Needs sign-in, Submitted, OA,
Interview, Offer, Rejected, Closed, Skipped. Never move a row backwards (an OA row never returns to Submitted).

The "Application tracker" scheduled task runs in the evening, after the search and apply runs, and:
1. **Syncs from the repo**: adds a row for every 65+ job in today's `data/jobs.csv` / `applications/QUEUE.md` that
   the sheet lacks (match on the apply link), and copies QUEUE.md Status changes into the sheet.
2. **Reads Gmail** (last 2 days, plus anything unread from companies in the sheet): application confirmations,
   rejections, online assessments (HackerRank, CodeSignal, Codility, HireVue and the like), interview requests and
   offers. Match each email to a row by company (and role when the email names it). Set Status, Latest email
   (`YYYY-MM-DD: <subject>`), Next step (OA deadline, who to reply to), Last updated. A confirmation email ("we
   received your application") sets Submitted and Date applied when the row was still Filled/Materials ready.
   Never reply to, label, archive or delete email.
3. Notifies Justin only when something changed: new OA/interview/offer first (with deadlines), then rejections.

---

## Monthly run (first weekday of the month)

1. Load `data/jobs.csv`. Use rows with `jd_read=yes` from the previous calendar month for skill stats,
   all non-`Stale` rows for volume stats (rows before 2026-11-04 used a 4-day window, so say so when comparing). Compare against the month before when it exists.
2. Write `monthly/YYYY-MM.md` (the month being reviewed) with:
   - **Volume:** postings found, read, eligible; split by role type and location bucket; top hiring companies
   - **Skill demand:** top 25 canonical skills by share of read postings, with change vs last month (▲/▼ points)
   - **What's new:** skills that appeared for the first time or rose ≥5 points; new tools added to the vocabulary
   - **Eligibility trends:** share of postings that excluded a June 2026 grad, required MS, or wanted 2+ years
   - **Pay:** median posted base salary by location bucket where listed
   - **What this means for Justin:** 3–5 concrete actions (skill to learn, keyword to add, project to build, role type to prioritize)
   - Note sample size; call a change a trend only with ≥20 read postings in both months.
3. Append that month's skill counts to `data/skill_trends.csv`: `month,skill,count,share,read_postings`.
4. If any recommendation changes how Justin should be scored, propose an edit to `profile.md` in the
   report instead of changing it silently.
5. Commit and push: `git commit -m "Monthly trends YYYY-MM"`.

---

## Canonical skill vocabulary
Map JD wording to these names (lowercase). If a JD names a tool not listed, add it as a new lowercase
name and list it under "new tools" in that day's file; that is how new trends surface.

**Languages:** python, java, typescript, javascript, c++, c, go, rust, scala, kotlin, c#, ruby, swift, sql, bash
**Web / backend:** react, node.js, nest.js, next.js, django, flask, fastapi, spring, graphql, rest-apis, grpc, websockets, html, css
**Data:** mysql, postgresql, nosql, mongodb, redis, dynamodb, kafka, spark, airflow, snowflake, arrow, parquet, iceberg, elasticsearch
**Cloud / infra:** aws, gcp, azure, docker, kubernetes, terraform, ci-cd, github-actions, linux, prometheus, grafana, observability
**AI / ML:** llm, rag, agents, langchain, langgraph, mcp, vector-db, embeddings, prompt-engineering, evals, fine-tuning, pytorch, tensorflow, jax, cuda, ml-infra, inference, ai-assisted-dev, openai-api, claude-api, hugging-face
**Systems / CS:** distributed-systems, concurrency, data-structures-algorithms, operating-systems, networking, compilers, databases-internals, performance, security
**Practices:** testing, code-review, agile, on-call, system-design
