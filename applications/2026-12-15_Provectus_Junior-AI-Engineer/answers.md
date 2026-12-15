# Provectus: Junior AI Engineer (New York, NY)

Apply: https://jobs.lever.co/provectus/0ace7e70-b83d-44e1-b895-b9176662fbf2
Resume: `resumes/2026-12-15/Justin_Resume_Provectus.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Provectus?

Provectus builds production AI systems with Claude and AWS for banks, insurers and healthcare companies, and pairs junior engineers with a senior mentor on real engagements. I've built agents with Claude and MCP on my own; I want to learn how that work holds up inside a customer's systems.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Tell us about something you built with an LLM API

My AI network security agent uses the Claude API through LangGraph. It reads a flagged network flow, calls CVE retrieval tools exposed as MCP servers, and writes a threat report. I built an LLM-as-judge harness to score the reports and used it to pick the prompt and tool setup.

## Form notes

Lever form. NYC hybrid, 3 days a week onsite in SoHo. No visa sponsorship (not needed).

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
