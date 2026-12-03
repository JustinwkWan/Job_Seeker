# Metis Strategy: Associate, AI Engineer - Internal Technology (Washington, DC)

Apply: https://ats.rippling.com/metis-strategy/jobs/ae2ba2d5-f5f0-4a45-ab1a-e679c3a7b628
Resume: `resumes/2026-12-03/Justin_Resume_MetisStrategy.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Metis Strategy?

The role is to build Claude skills, agents and MCP connectors and teach people to build their own, which is the work I'd choose for myself. The posting asks for 2 to 5 years; I have one internship plus research, but I've built with exactly these tools and I can show the code.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
