# Cencora: Engineer I, AI Engineering (Applied/GenAI) (Remote (Pennsylvania))

Apply: https://myhrabc.wd5.myworkdayjobs.com/Global/job/Remote-Pennsylvania/Engineer-I--AI-Engineering--Applied-GenAI-_R2613668
Resume: `resumes/2026-12-03/Justin_Resume_Cencora.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Cencora?

Cencora sits in the middle of how medicine reaches patients, so applied AI there affects real decisions about supply and care. The role's focus on validation, documentation and responsible use matches how I already work: in my own projects, measuring whether the model is right has mattered more than building the first version.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
