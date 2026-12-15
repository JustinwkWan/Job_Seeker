# Capgemini: Junior AI-Native Software Engineer (New York, NY / Atlanta, GA)

Apply: https://careers.capgemini.com/job/New-York-Junior-AI-Native-Software-Engineer/1466031033/
Resume: `resumes/2026-12-15/Justin_Resume_Capgemini.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Capgemini?

Capgemini is building delivery teams where engineers use AI assistants as a normal part of the work, and the junior role is designed for recent graduates. I already work that way on my own projects and want to learn how it is done on client systems. I'm willing to relocate, as the posting asks.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## How do you validate AI-generated code?

I treat it like a pull request from a teammate: read it, run the tests, and check the edge cases myself. On my security agent project I went further and built an LLM-as-judge harness with bias controls, because model output that looks right is not always right.

## Form notes

Capgemini careers (SuccessFactors). Relocation required (willing). NYC or Atlanta.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
