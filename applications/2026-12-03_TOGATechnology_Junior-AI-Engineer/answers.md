# TOGA Technology: Junior AI Engineer (Naperville, IL)

Apply: https://recruiting.paylocity.com/Recruiting/Jobs/Details/4697285
Resume: `resumes/2026-12-03/Justin_Resume_TOGATechnology.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why TOGA Technology?

TOGA builds AI assistants and agent workflows that connect to the knowledge and tools people already use at work, and that is the problem I keep choosing in my own projects. I like that the posting cares about engineering foundations and evaluation, not just demos: the most useful thing I learned building my security agent was how to measure whether it was right.

## Something you built with LLMs and what you learned

See the evaluation answer above. The short version: an agent that looks right in a demo can still be wrong on a third of cases, and an evaluation harness with bias controls is what showed me which version to keep.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
