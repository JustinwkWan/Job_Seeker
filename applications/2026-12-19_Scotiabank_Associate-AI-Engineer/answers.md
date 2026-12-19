# Scotiabank: Associate AI Engineer (Dallas, TX)

Apply: https://jobs.scotiabank.com/job/Dallas-Associate-AI-Engineer-TX-75219/609123917/?ats=successfactors
Resume: `resumes/2026-12-19/Justin_Resume_Scotiabank.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Scotiabank?

Scotiabank is putting generative AI and agents into real banking workflows, where an answer has to be correct, secure and explainable. The team pairs new graduates with experienced engineers and architects, and the posting names MCP, context engineering and multi-agent orchestration, which are the tools I already use.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

SuccessFactors (jobs.scotiabank.com). Dallas, TX. No salary listed. Posting shows no date; list date Dec 18.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
