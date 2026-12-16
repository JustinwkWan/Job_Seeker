# Burson: Data Platform Engineer (New York, NY (hybrid))

Apply: https://www.bursonglobal.com/careers/jobs?gh_jid=5511433008
Resume: see `resumes/2026-12-16/` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Burson?

Burson's work runs on data about what people are saying, and this team keeps the platform that delivers it running. I like infrastructure work where containers, CI/CD and cloud services come together, and this role is that work on Google Cloud.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Greenhouse (bursonglobal.com careers page). NYC hybrid.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
