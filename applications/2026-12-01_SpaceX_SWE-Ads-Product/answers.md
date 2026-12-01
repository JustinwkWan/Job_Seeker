# SpaceX: Software Engineer, Ads Product (Palo Alto 8946067002)

Resume: `resumes/2026-12-01/Justin_Resume_SpaceX.pdf` · Cover letter: `Justin_Wan_Cover_Letter_SpaceX.pdf` (this folder)

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

## Role add-on: Software Engineer, Ads Product

On Ads specifically: the team wants early-career engineers who ship fast, and I've shipped a full-stack product (Nest.js API, React/TypeScript) on a two-week demo cycle. I build with LLMs (Claude API + RAG, a LangGraph agent with an LLM-as-judge eval harness), and using models to make ads more relevant on a platform the size of X is a problem I want to learn from the inside.

## Describe your most technically challenging project (if asked)

My Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the locking right (mutex-guarded critical sections that do not deadlock when a player disconnects mid-hand) took several rewrites. I implemented the WebSocket protocol (RFC 6455) from scratch, with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
