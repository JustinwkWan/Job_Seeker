# Appian: Software Engineer II - Customer Networking (McLean, VA)

Apply: https://job-boards.greenhouse.io/appian/jobs/8473884
Resume: `resumes/2026-12-11/Justin_Resume_AppianCorporation.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Appian?

Appian's customers connect sensitive internal systems to its cloud, so the networking team's work directly affects security and reliability. I want to work at the network layer on a product that enterprises depend on.

My protocol and packet-capture work maps to the team's TCP/IP and Linux networking focus.

## Most technically challenging project

The Poker Server. I wrote a multi-threaded C++ game server with a thread-per-client model, where every connection reads and changes shared game state. Getting the mutex-guarded critical sections right without deadlocks or races took careful design and a lot of debugging. I also implemented the WebSocket protocol (RFC 6455) from scratch, validating every frame from untrusted clients, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.

## Form notes

Greenhouse form. SWE II level; Go and IPsec/K8s operators are gaps.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
