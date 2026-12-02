# Octant Bio: Software Engineer, Agentic Discovery (Emeryville, on-site)

Apply: https://job-boards.greenhouse.io/octantbio/jobs/6277072004 (company page: https://www.octant.bio/jobs?gh_jid=6277072004)
Resume: `resumes/2026-12-02/Justin_Resume_OctantBio.pdf` · Cover letter: `Justin_Wan_Cover_Letter_OctantBio.pdf` (this folder)
Standard fields: `data/application_answers.json`.

## Personal statement (required, 150 to 250 words): what motivates you to apply software engineering and AI/ML skills to drug discovery?

**Justin: please read and adjust. The posting asks for something specific that sparked your interest; this draft uses your own projects only, so add a personal reason if you have one.** (~190 words)

Most of my work so far has been about one question: when can you trust what a system tells you? In my research at the University of Washington I worked on detecting fabricated sensor data, and trained LSTM models that flag spoofed GPS coordinates with 92% accuracy. In my agent project, NetSentinel, I built a LangGraph agent that investigates network threats by calling retrieval tools and MCP servers, and then had to build an LLM-as-judge evaluation harness because the agent's confident reports weren't always right.

Drug discovery raises the stakes on that question. An agent that helps a chemist plan the next experiment is only useful if its answers are cited, checkable and measured against real outcomes, and a wrong answer costs weeks of lab time. That is the kind of agent engineering I want to do: tools wired to real data, knowledge an agent can cite, and evaluations that show whether it actually helps a scientist decide better.

I don't know the biology yet, and I'm drawn to a team where I would learn it next to the chemists and biologists who use what I build.

## Most technically challenging project

NetSentinel's evaluation: the agent's threat reports read convincingly even when wrong, so I built an LLM-as-judge harness with position and verbosity bias mitigations to score classification accuracy and reasoning separately, then used it to compare prompt and tool changes.
