# eClerx: AI Engineer (New York, NY, hybrid)

Apply: https://fa-ewji-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/86124
Resume: `resumes/2026-12-14/Justin_Resume_eClerx.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why eClerx?

eClerx's US AI Organization takes agentic workflows from demos to software that clients in financial services actually run. That handoff, from a promising prototype to something tested against real requirements, is the work I want to learn first, with senior engineers to learn it from.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Tell us about testing an AI output against requirements

Same project: I ran the agent on flagged flows and had an LLM-as-judge harness score each threat report for accuracy of classification and reasoning, with position swapping and verbosity controls so the scores reflected correctness rather than length.

## Form notes

Oracle Recruiting Cloud (eClerx CX_1 site): needs an email verification code, so the apply run will likely stop at "needs you: sign-in". Hybrid NYC.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
