# Gauntlet: Software Engineer, Early Career (NYC / SF / LA / Remote US)

Apply: https://jobs.lever.co/gauntlet/2e8b0930-3890-444d-8bce-ff30228f9565
Resume: `resumes/2026-12-17/Justin_Resume_Gauntlet.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Gauntlet?

Gauntlet builds risk models and infrastructure that move real money on-chain, so correctness and performance both matter. My strongest work is concurrent C++ systems and AI agents with real evaluation, and this team wants both.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and the shared table state is guarded by mutexes, so the hard part was making every action safe under concurrent access without stalling the game. I also implemented the WebSocket protocol (RFC 6455) from scratch, which meant parsing and validating every untrusted client frame myself. A Claude API RAG service then gives players structured feedback after each hand.

## Form notes

Lever. NYC, SF, LA or remote US (Canada remote also listed).

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
