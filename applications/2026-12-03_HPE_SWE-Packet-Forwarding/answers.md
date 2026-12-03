# HPE: Software Engineer, Packet Forwarding (Sunnyvale, CA)

Apply: https://hpe.wd5.myworkdayjobs.com/WFMathpe/job/Sunnyvale-California-United-States-of-America/Software-Engineer--Packet-Forwarding_1218382-3
Resume: `resumes/2026-12-03/Justin_Resume_HPE.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why HPE?

Packet forwarding is performance-critical systems code in C and C++ on Linux, the work I find most satisfying. HPE's networking products carry real traffic at scale, and I'd like to learn how forwarding paths are built and tuned there. The posting asks for 2+ years of C/C++; mine comes from projects and research rather than a job, and I'd be glad to walk through the code.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.
