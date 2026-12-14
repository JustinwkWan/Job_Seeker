# Lazarus AI: Forward Deployed Software Engineer (Remote, US)

Apply: https://job-boards.greenhouse.io/lazarusenterprises/jobs/5325992007
Resume: `resumes/2026-12-14/Justin_Resume_LazarusAI.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Lazarus?

Lazarus works on the step where most AI projects stall: making a model's behavior auditable and dependable enough for regulated customers to run it in production. I've spent the last year building an LLM agent and then building the evaluation to check it, and I want a role where that checking is done with clients on their real use cases.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Most of the later work was prompt and tool design, and I measured every change with an LLM-as-judge harness after finding the judge favored longer answers and whichever answer came first; I added position swapping and verbosity controls before trusting its scores.

## Describe your experience with prompt engineering

On the security agent I iterated on the system prompt, tool descriptions and report format, and compared versions with the LLM-as-judge harness instead of reading a few outputs by eye. On my poker server I built a Claude API service with retrieval (RAG) that returns structured feedback, where the prompt had to produce a fixed output format every time.

## Form notes

Greenhouse form. Remote US; WA is on the preferred-states list. Posting asks for 1-3 years in a technical role (internship, research and TA work count toward it).

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site at a client.
