# Niagara Bottling: Systems Development Engineer I (Diamond Bar, CA)

Apply: https://niagarawater.wd5.myworkdayjobs.com/niagara/job/Corp-Main---Diamond-Bar-CA/Systems-Development-Engineer-I_R57494
Resume: `resumes/2026-12-03/Justin_Resume_NiagaraBottling.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Niagara Bottling?

Predictive maintenance turns sensor data into fewer breakdowns on a production line, which is a direct and measurable use of software. My wearable sensor project and my data pipeline research are small versions of the same problem.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
