# SpaceX: Software Security Engineer, Infrastructure (Starlink) (Redmond, WA or Hawthorne, CA)

Apply: https://job-boards.greenhouse.io/spacex/jobs/8969471002 (Redmond) · https://job-boards.greenhouse.io/spacex/jobs/8969453002 (Hawthorne)
Resume: `resumes/2026-12-03/Justin_Resume_SpaceX.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

**On hold in QUEUE.md: Justin said "no SpaceX for now" (2026-11-30).**

## Role add-on: Security, Infrastructure

I'm drawn to security work that is built into the platform rather than bolted on. My research on spoofed sensor data and my security agent project both start from the same question this role asks: what can an attacker reach, and how do you stop it at the infrastructure layer.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
