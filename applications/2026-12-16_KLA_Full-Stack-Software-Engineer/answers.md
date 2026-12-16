# KLA: Full Stack Software Engineer (Ann Arbor, MI)

Apply: https://kla.wd1.myworkdayjobs.com/Search/job/Ann-Arbor-MI/Full-Stack-Software-Engineer_2644649
Resume: see `resumes/2026-12-16/` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why KLA?

KLA's field engineers keep inspection tools running inside chip fabs, and this team builds the software they use to support those tools remotely. I'd like to build full-stack software with real security constraints for people who depend on it in the field.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Workday (Justin applies). Ann Arbor. Posting asks BS + 2 years.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
