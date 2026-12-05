# Affirm: Software Engineer I, Backend (Remote US)

Apply: https://job-boards.greenhouse.io/affirm/jobs/8222697003
Resume: `resumes/2026-12-05/Justin_Resume_Affirm.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Affirm?

Affirm's product depends on payments being correct and systems staying up, and the posting describes engineers who own their metrics and on-call work from the start. I want a first job where backend reliability is the main job, with a team that reviews code closely. Clear, predictable pricing for consumers is also a product I'd be glad to work on.

## Most technically challenging project

My Poker Server: a multi-threaded C++ server with a thread-per-client model. The hard part was keeping shared game state consistent when several clients act at once. I guarded every critical section with mutexes, kept lock scopes small to avoid deadlocks, and implemented the WebSocket protocol (RFC 6455) myself with strict validation on untrusted frames.

## Role-specific note

Relevant to this role: Python and backend APIs (Nest.js, 10+ REST APIs), MySQL, AWS, Docker and Kubernetes, Prometheus/Grafana monitoring, code review in an Agile team.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site, and can start two weeks from an offer.
