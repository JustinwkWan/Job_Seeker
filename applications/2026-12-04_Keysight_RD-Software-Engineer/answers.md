# Keysight Technologies: R&D Software Engineer (Calabasas, CA)

Apply: https://jobs.keysight.com/external/jobs/60963
Resume: `resumes/2026-12-04/Justin_Resume_KeysightTechnologies.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Keysight Technologies?

Keysight's design software sits between engineers and the hardware they build, and this team works on the APIs and performance features that make design automation possible. I want C++ work where performance and correctness both matter and where I can learn a technical domain in depth.

## Most technically challenging project

The Poker Server. I built a multi-threaded C++ game server with a thread-per-client model, so several connections read and change the same game state at once. Getting that right meant guarding every critical section with mutexes and thinking through the order in which locks are taken. I also implemented RFC 6455 from scratch with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.

## Role-specific note

Relevant to this role: multi-threaded C++ server, C++ firmware on Zephyr RTOS, REST API layer at Digital Omni, CI/CD pipeline on AWS. EDA domain is new to me.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site, and can start two weeks from an offer.
