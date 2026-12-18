# GitLab: Intermediate Backend Engineer (Python), AI Platform: Evaluations (Remote)

Apply: https://job-boards.greenhouse.io/gitlab/jobs/8973357002
Resume: `resumes/2026-12-18/Justin_Resume_GitLab.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why GitLab?

Evaluation is the part of AI engineering I find most interesting, because a benchmark that misleads is worse than none. GitLab's evaluation framework decides which models and agents ship, and the posting asks for exactly the skills I built on my own harness: model-as-judge setups, bias checks and repeated runs.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Greenhouse. Remote (US). US range $115,200-$194,400. Includes an on-call rotation.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
