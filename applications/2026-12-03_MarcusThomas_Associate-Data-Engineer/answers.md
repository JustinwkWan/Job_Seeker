# Marcus Thomas: Associate Data Engineer (Cleveland, OH)

Apply: https://ats.rippling.com/marcus-thomas-careers/jobs/59d4c6f9-0547-4c73-9832-2e467f01ff92
Resume: `resumes/2026-12-03/Justin_Resume_MarcusThomas.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Marcus Thomas?

An agency's data work turns campaign data into decisions clients act on, which is a fast way to see the effect of a good pipeline. I like that the posting values organization and documentation as much as technical skill.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
