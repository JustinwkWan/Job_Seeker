# Harvard Medical School (Immunology, ImmGen): Scientific AI Engineer (Boston, MA)

Apply: https://jobs.smartrecruiters.com/harvarduniversity/3743990017553026
Resume: `resumes/2026-12-21/Justin_Resume_HarvardUniversity.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why this position?

ImmGen wants an agent that answers scientists' questions from its data through MCP tools, with guardrails against hallucinated or invalid results. I have built an MCP-based agent with an evaluation harness and want to apply it where getting the answer right matters to research.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

SmartRecruiters (Harvard). Boston, on campus; 2-year term, 35 hrs/week. Minimum 5 years post-secondary education or relevant work; computational biology background preferred. No visa sponsorship.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
