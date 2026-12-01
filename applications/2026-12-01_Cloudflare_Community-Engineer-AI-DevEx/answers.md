# Cloudflare: Community Engineer, AI & Developer Experience (Austin / SF hybrid 8406907)

Resume: `resumes/2026-12-01/Justin_Resume_Cloudflare.pdf` · Cover letter: `Justin_Wan_Cover_Letter_Cloudflare.pdf` (this folder)

## Why Cloudflare?

Cloudflare runs a large share of the Internet, and its developer platform is one of the places where AI agents and builders actually deploy things. I've spent the last year building agents (a LangGraph security agent with MCP tool servers, a Claude API RAG service) and teaching 250+ students as a TA. This role combines the two: building real demos with AI tools and turning them into content that helps other builders get started.

## Share a technical piece of content or project you're proud of (if asked)

NetSentinel (https://github.com/JustinwkWan/netsentinel): a ReAct agent that investigates flagged network flows, pulls CVE and threat-intel data through MCP tool servers, and writes structured threat reports, evaluated with an LLM-as-judge harness that corrects for position and verbosity bias.

## Describe your most technically challenging project (if asked)

My Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the locking right (mutex-guarded critical sections that do not deadlock when a player disconnects mid-hand) took several rewrites. I implemented the WebSocket protocol (RFC 6455) from scratch, with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
