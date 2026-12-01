# SpaceX: Software Engineer, Evaluation Infrastructure (Palo Alto 8946075002)

Resume: `resumes/2026-12-01/Justin_Resume_SpaceX.pdf` · Cover letter: `Justin_Wan_Cover_Letter_SpaceX.pdf` (this folder)

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

## Role add-on: Software Engineer, Evaluation Infrastructure

On Eval Infra specifically: I built an LLM-as-judge evaluation harness for my LangGraph security agent, with mitigations for position and verbosity bias so the scores reflected answer quality. Keeping eval signal trustworthy at the scale of Grok training is the same problem with far higher stakes.

## Describe your most technically challenging project (if asked)

My Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the locking right (mutex-guarded critical sections that do not deadlock when a player disconnects mid-hand) took several rewrites. I implemented the WebSocket protocol (RFC 6455) from scratch, with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
