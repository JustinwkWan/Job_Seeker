# SpaceX: Software Engineer, Human Data (Palo Alto)

Apply: https://boards.greenhouse.io/spacex/jobs/8986955002
Resume: `resumes/2026-12-18/Justin_Resume_SpaceX.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why SpaceX?

Company-wide answer: see `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md` ("Why SpaceX?").

Role add-on: Human data tools are full-stack products whose output is training and evaluation data, and data quality decides model quality. My LLM-as-judge harness taught me how easily an evaluation can mislead, and I'd like to build tools that collect data people can trust.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Greenhouse. Palo Alto. $175,000-$225,000. ITAR: US person questions. Extended hours when needed.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
