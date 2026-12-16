# Roblox: Machine Learning Engineer, Early Career (San Mateo, CA (Tue-Thu on-site))

Apply: https://careers.roblox.com/jobs/8486186
Resume: see `resumes/2026-12-16/` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Roblox?

Roblox runs machine learning on a platform with millions of creators and players, from safety to discovery. I've trained sequence models on noisy real-world signals and built evaluation for LLM output, and I'd like to learn how ML systems are built and measured at Roblox's scale.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Greenhouse (careers.roblox.com). Onsite Tue-Thu San Mateo. Class-of-2027 posting; Justin applies anyway.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
