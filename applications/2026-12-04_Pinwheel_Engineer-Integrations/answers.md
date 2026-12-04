# Pinwheel: Engineer, Integrations (New York, NY (hybrid, 3 days in office))

Apply: https://job-boards.greenhouse.io/pinwheelapi/jobs/8223512003
Resume: `resumes/2026-12-04/Justin_Resume_Pinwheel.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Pinwheel?

Pinwheel's integrations are the product: every payroll platform is a different system, and keeping thousands of them working is engineering I find interesting. I like a small, well-funded team where an early engineer's work reaches large consumer brands quickly.

## Most technically challenging project

The Poker Server. I built a multi-threaded C++ game server with a thread-per-client model, so several connections read and change the same game state at once. Getting that right meant guarding every critical section with mutexes and thinking through the order in which locks are taken. I also implemented RFC 6455 from scratch with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.

## Role-specific note

Relevant to this role: reading protocol specs and building against them (RFC 6455 from scratch), parsing raw network data (PyShark, 500,000+ MACs), and building REST APIs at Digital Omni.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site, and can start two weeks from an offer.
