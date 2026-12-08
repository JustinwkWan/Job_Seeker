# Built Technologies: Software Engineer I - Internal Tooling (Nashville, TN)

Apply: https://job-boards.greenhouse.io/getbuilt/jobs/4761399005
Resume: `resumes/2026-12-08/Justin_Resume_BuiltTechnologies.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Tell us about an application you built yourself. What was the problem you were solving, how did you build it, how did you measure success?

I built an AI network security agent. When a network monitoring tool flags a flow, someone still has to look up related vulnerabilities, check threat data and write up what happened. I wanted an agent to do that first pass.

It is a ReAct agent in Python, orchestrated with LangGraph. It calls CVE retrieval tools, uses RAG for context, and reaches several vulnerability and threat-intel sources through MCP tool servers, so every source has the same interface. The output is a structured threat report shown in a small UI. I built the pipeline from data ingestion through the agent to the report.

I measured it with an LLM-as-judge evaluation harness that scores the agent's classification accuracy and its reasoning. Judges tend to favor whichever answer comes first and whichever is longer, so I added mitigations for both biases. It is a personal project with no outside users yet, so the evaluation harness is my measure of success, not adoption. Code: https://github.com/JustinwkWan/netsentinel

## Tell us about a time you took ownership of something difficult, figured it out without a playbook, and saw it through.

I wrote a multi-threaded C++ poker server and decided to implement the WebSocket protocol from the RFC instead of using a library. The RFC was my guide. I worked through the handshake and framing and wrote strict validation for frames coming from untrusted clients. Each client had its own thread, so I also had to keep shared game state consistent with mutex-guarded critical sections. Once the server worked I connected a React and TypeScript client and added a Claude API service that retrieves strategy context and returns structured feedback after each hand.

## What is your salary requirement?

Open / negotiable. (The posting lists $85,000 to $115,000.)

## Nashville on-site five days a week / available within two months

Yes to both: willing to relocate and work fully on-site, and available two weeks from an offer.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
