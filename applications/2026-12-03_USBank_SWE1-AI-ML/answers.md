# U.S. Bank: Software Engineer 1, AI/ML Engineer (Chicago, IL)

Apply: https://usbank.wd1.myworkdayjobs.com/US_Bank_Careers/job/Chicago-IL/Software-engineer-1---AI-ML-Engineer--Generative-AI-_2026-0027055
Resume: `resumes/2026-12-03/Justin_Resume_USBank.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why U.S. Bank?

A bank has to put AI into production carefully: models need monitoring, and services need to be reliable and explainable. The MLOps focus of this role matches the parts of my projects I care most about, deployment and measurement, and I'm glad to work from the Chicago office.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
