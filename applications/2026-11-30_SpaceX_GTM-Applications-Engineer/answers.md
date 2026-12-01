# SpaceX: GTM Applications Engineer (NYC 8954905002 / SF 8946160002)

Resume: `resumes/2026-11-30/Justin_Resume_SpaceX.pdf` · Cover letter: `Justin_Wan_Cover_Letter_SpaceX.pdf` (this folder)
Standard fields: `data/application_answers.json` · Work authorization and self-ID: project doc `claude/application-answers.md`

## Why SpaceX? (company-wide answer; reuse for any SpaceX role)

I build software that runs against hardware and radio links, and SpaceX does that at a scale nobody else does. My research at UW was 802.11 packet capture (500,000+ MAC addresses) and detecting spoofed GPS data with LSTM models, which is the same problem space Starlink works in: untrusted signals, noisy links, and systems that have to stay up. Outside class I've written embedded C++ for an ESP32 wearable on Zephyr RTOS and a controller for an RC plane, so I like software whose failures show up in the physical world. I also build AI agents (NetSentinel, a LangGraph agent with MCP tool servers), and SpaceXSI is shipping agents and developer tools on Grok. I want to work where the problems are hard and the feedback loop is short, and I live in Bellevue, near Starlink in Redmond.

## Role add-on: GTM Applications Engineer

On GTM Apps specifically: I've shipped a user-facing full-stack product (Nest.js API, React/TypeScript front end, JWT + RBAC) by working directly with the people who used it, and I use AI tooling (Claude Code) in my workflow every day. Building the internal software a fast-growing sales org runs on is the kind of ownership I want early in my career.

## Role add-on: Starlink SRE, Observability

For Starlink SRE: I've instrumented a distributed pipeline with Prometheus metrics and Grafana dashboards and run its workers in Docker on Kubernetes. I want to do that work against a network serving millions of users, where observability decides how fast an outage gets found.

## Describe your most technically challenging project (if asked)

My Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the locking right (mutex-guarded critical sections that don't deadlock when a player disconnects mid-hand) took several rewrites. I implemented the WebSocket protocol (RFC 6455) from scratch, with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
