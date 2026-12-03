# Honeywell Aerospace: Software Engineer I (Minneapolis, MN)

Apply: https://icfcjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_4001/job/129960
Resume: `resumes/2026-12-03/Justin_Resume_HoneywellAerospace.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Honeywell Aerospace?

Navigation software is where embedded work has the highest stakes, and the inertial sensing in my wearable tracker gave me a small taste of it. I'd like to learn how that work is done properly in a regulated industry, and I'm ready to be on site full time for the first 90 days.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.
