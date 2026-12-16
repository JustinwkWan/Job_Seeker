# GALT: Entry Level Software Engineer (San Diego, CA (on-site))

Apply: https://galtaero.applicantpro.com/jobs/4306561
Resume: see `resumes/2026-12-16/` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why GALT?

GALT builds software for aerospace and defense customers, and this role touches almost every layer I've worked on: Linux, networking, back-end services, front ends and containers. I'd like to start somewhere I can work across that whole stack.

## Most technically challenging project

My poker server. It is a multi-threaded C++ server with a thread per client, so every change to shared game state had to be guarded with mutexes without stalling other players. I also implemented the WebSocket protocol (RFC 6455) from scratch, which meant parsing and validating frames from untrusted clients myself. Getting the locking right under many simultaneous connections took the most work.

## Form notes

ApplicantPro. On-site San Diego, about 10% domestic travel. Asks about ability to obtain a DoD clearance.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
