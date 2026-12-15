# Sparksoft: Forward Deployed Engineer, Applied AI (Remote)

Apply: https://job-boards.greenhouse.io/sparksoftcorporation/jobs/5326415007
Resume: `resumes/2026-12-15/Justin_Resume_Sparksoft.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Sparksoft?

Sparksoft builds AI agents for federal health programs and connects them to the customer's own systems and access controls. I want my first role to be close to the people using the software, and this one is.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Describe a multi-step agent workflow you built

My network security agent takes a flagged flow, plans an investigation as a ReAct loop in LangGraph, calls CVE retrieval tools exposed through MCP servers, and writes a structured threat report. An LLM-as-judge harness scored the reports so I could compare prompt and tool setups.

## Form notes

Greenhouse. Remote, or hybrid if local to Maryland. Federal work may need a background check.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
