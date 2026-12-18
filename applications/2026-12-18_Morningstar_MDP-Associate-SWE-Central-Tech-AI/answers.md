# Morningstar: MDP Associate Software Engineer, Central Tech AI (Chicago)

Apply: https://morningstar.wd5.myworkdayjobs.com/morningstar/job/Chicago/Associate-Software-Engineer--Central-Tech-AI-_REQ-059108
Resume: `resumes/2026-12-18/Justin_Resume_Morningstar.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Morningstar?

Morningstar's AI work has to be right, because investors act on it. That is why the posting asks for test harnesses, evals and role-based access around agents, and it is the part of AI engineering I care about most: my LLM-as-judge harness exists because I didn't trust my agent's output until I could measure it.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Workday (Justin applies himself). Chicago, development program cohort. Degree completed or completing by June 2027 qualifies.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
