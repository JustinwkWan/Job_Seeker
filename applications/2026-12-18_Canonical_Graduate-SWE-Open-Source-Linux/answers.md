# Canonical: Graduate Software Engineer, Open Source and Linux (Remote)

Apply: https://job-boards.greenhouse.io/canonical/jobs/8456286
Resume: `resumes/2026-12-18/Justin_Resume_Canonical.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Canonical?

Canonical's work is open source that the world runs on, and Linux is where most of my projects live: a packet-capture pipeline, a multi-threaded server and an RTOS firmware build. I want to learn to write software in the open, reviewed by a community, at a company that values that discipline.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.

## Form notes

Greenhouse. Home-based (Americas). New Grad 2027 posting; Justin applies anyway. Canonical's process includes a written interview and aptitude assessments.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
