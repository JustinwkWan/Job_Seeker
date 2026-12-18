# Embedding VC: Software Engineer, GTM (San Carlos)

Apply: https://jobs.ashbyhq.com/embedding-vc/868b2cb4-ff65-440a-98c1-d97888018990
Resume: `resumes/2026-12-18/Justin_Resume_EmbeddingVC.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Embedding VC?

Embedding VC is building agent products for go-to-market teams, and the posting reads like a description of my own projects: tool-using agents, MCP servers and an evaluation harness. I want to build agents for users who will notice when they are wrong.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Ashby. San Carlos, CA (hybrid allowed). $200K-$300K+ TC.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
