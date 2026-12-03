# Knight Federal Solutions: JR Platform Engineer (Newport, RI)

Apply: https://recruiting.paylocity.com/Recruiting/Jobs/Details/4699620
Resume: `resumes/2026-12-03/Justin_Resume_KnightFederalSolutions.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Knight Federal Solutions?

The role sits between AI agents and the infrastructure they run on, which is where my projects keep ending up. I haven't run self-hosted inference engines like vLLM yet and would like to learn them on a team that does it in production.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
