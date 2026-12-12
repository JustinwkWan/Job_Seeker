# SpaceX: New Graduate Software Engineer (Starshield) (Hawthorne, CA)

Apply: https://boards.greenhouse.io/spacex/jobs/8743440002
Resume: `resumes/2026-12-12/Justin_Resume_SpaceX.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why this company?

Starshield builds the software that keeps hundreds of satellites reliable and secure for government users. I've spent my research time on network security (802.11 capture, GPS spoofing detection) and my project time on C++ systems and protocols, and this team puts both to work on a mission I care about.

## Most technically challenging project

The multi-threaded Poker Server in C++. Each client gets its own thread, so shared game state is guarded with mutexes, and I implemented the WebSocket protocol (RFC 6455) from scratch for the browser client, including the handshake and frame parsing. Tracking down race conditions between player threads taught me to reason carefully about locking and to test concurrency paths on purpose.

## Something you built that you're proud of

NetSentinel (github.com/JustinwkWan/netsentinel): I built the pipeline from data ingestion through the LangGraph agent to the threat-report UI, and the evaluation harness that told me when the agent was wrong.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.

## Form notes

Greenhouse form. SpaceX is ON HOLD per Justin (2026-11-30): don't fill unless he OKs. Knockouts: US person (ITAR), ability to obtain TS clearance, class of 2026/2027 (June 2026 grad fits).
