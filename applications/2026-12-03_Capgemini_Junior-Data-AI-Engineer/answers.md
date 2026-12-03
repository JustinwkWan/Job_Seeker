# Capgemini: Junior Data & AI Engineer (New York, NY)

Apply: https://careers.capgemini.com/job/New-York,-NY-Junior-Data-&-AI-Engineer-NY-10001/1462693533/
Resume: `resumes/2026-12-03/Justin_Resume_Capgemini.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Capgemini?

Capgemini puts data and AI into practice across many industries, which would let me learn how different clients use the same tools. I'm open to relocation, as the posting asks.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
