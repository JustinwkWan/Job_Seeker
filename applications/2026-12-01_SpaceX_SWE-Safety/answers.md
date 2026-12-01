# SpaceX: Software Engineer, Safety (Palo Alto 8966712002)

Resume: `resumes/2026-12-01/Justin_Resume_SpaceX.pdf` · Cover letter: `Justin_Wan_Cover_Letter_SpaceX.pdf` (this folder)

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

## Role add-on: Software Engineer, Safety

On Safety specifically: I designed a JWT + RBAC authorization model that blocked privilege escalation at the API layer, built a LangGraph security agent that investigates flagged network flows, and researched detecting fabricated sensor data. Building the tools that reviewers and legal teams use to protect people on X is security work with direct user impact, and I want that ownership.

## Describe your most technically challenging project (if asked)

My Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the locking right (mutex-guarded critical sections that do not deadlock when a player disconnects mid-hand) took several rewrites. I implemented the WebSocket protocol (RFC 6455) from scratch, with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
