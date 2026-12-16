# Roblox: Security Software Engineer, Early Career (San Mateo, CA (Tue-Thu on-site))

Apply: https://careers.roblox.com/jobs/8431693
Resume: see `resumes/2026-12-16/` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Roblox?

Roblox has to protect a very large community, many of them young, against account takeover, fraud and abuse. I've threat-modeled adversaries in research and built an agent that investigates suspicious network flows, and I'd like to do that work on a platform where it matters this much.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Greenhouse (careers.roblox.com). Onsite Tue-Thu San Mateo. Class-of-2027 posting.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
