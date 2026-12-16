# SpaceX: Full Stack Software Engineer (CI/CD) (Hawthorne, CA (on-site))

Apply: https://boards.greenhouse.io/spacex/jobs/8987261002
Resume: see `resumes/2026-12-16/` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why SpaceX?

Every SpaceX vehicle's software goes through CI/CD before it flies, so the build and test systems decide how fast the whole company can move. I like infrastructure work that other engineers depend on, and this role is that work.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

Greenhouse. On-site Hawthorne. ITAR (US person).

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
