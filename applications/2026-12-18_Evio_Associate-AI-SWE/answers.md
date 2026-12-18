# Evio: Associate AI Software Engineer (Remote US)

Apply: https://job-boards.greenhouse.io/evio/jobs/4765515005
Resume: `resumes/2026-12-18/Justin_Resume_Evio.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Evio?

Evio builds software for pharmacy and health care, where a small bug can reach a patient. I like that the role pairs AI tools with careful review, because that is how I already work: I use Claude Code daily, and I built an evaluation harness before trusting my own agent's output.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Greenhouse. Remote US. Base $85,000-$100,000.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
