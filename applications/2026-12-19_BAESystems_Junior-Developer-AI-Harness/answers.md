# BAE Systems: Junior Developer, AI Harness Development (McLean, VA)

Apply: https://jobs.baesystems.com/global/en/job/129994BR/Junior-Developer-%E2%80%94-AI-Harness-Development
Resume: `resumes/2026-12-19/Justin_Resume_BAESystems.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why BAE Systems?

BAE is building the harness that connects language models to defense systems, where every tool call has to be secure and accountable. My agent project is a small version of that problem.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

BAE careers. McLean, VA on-site. $118,095-$200,762. Ability to obtain clearance (TS/SCI preferred). Posting asks for extensive architecture/DevSecOps experience: a stretch.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
