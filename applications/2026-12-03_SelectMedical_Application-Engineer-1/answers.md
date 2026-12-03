# Select Medical: Application Engineer 1 (Mechanicsburg, PA)

Apply: https://jobs-selectmedicalcorp.icims.com/jobs/393484/job
Resume: `resumes/2026-12-03/Justin_Resume_SelectMedical.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Select Medical?

Select Medical's data work supports rehabilitation and critical care, so a pipeline that runs correctly helps clinicians spend time on patients. I'd like to build automation with that kind of direct effect.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
