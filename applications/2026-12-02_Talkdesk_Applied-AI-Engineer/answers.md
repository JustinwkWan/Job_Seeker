# Talkdesk: Applied AI Engineer (Remote US)

Apply: https://job-boards.greenhouse.io/talkdesk2/jobs/8400416
Resume: `resumes/2026-12-02/Justin_Resume_Talkdesk.pdf` · Cover letter: `Justin_Wan_Cover_Letter_Talkdesk.pdf` (this folder)
Standard fields: `data/application_answers.json` (US residence, sponsorship). The posting says applications close at least 5 days after 12/01/2026.

## Why Talkdesk?

Talkdesk is moving customer service onto AI agents, and partners have to deploy those agents for real customers. I like building the reusable piece (a template, an integration, an evaluation suite) that lets other engineers ship faster, and I like teaching. This role is both, on a new team where the first assets get built from scratch.

## Describe an LLM application you built

NetSentinel is a ReAct agent in LangGraph that investigates flagged network flows. It decides which tools to call, pulls CVE and threat-intel data through MCP tool servers, and writes a structured threat report. I built an LLM-as-judge evaluation harness with position and verbosity bias mitigations to score its classifications and reasoning, so I could tell whether a prompt or tool change actually helped. Separately, my Poker Server has a Claude API service that retrieves strategy context with RAG and returns structured feedback after each hand.

## Tell us about a time you helped another engineer get unstuck

As a TA for Data Structures and Neural Networks I held office hours for 250+ students. Most questions were bugs in code I hadn't written. I'd have the student explain what they expected, reproduce the failure, then narrow it down together instead of handing over a fix. I wrote walkthroughs for the problems that came up repeatedly so the next student could solve it alone.
