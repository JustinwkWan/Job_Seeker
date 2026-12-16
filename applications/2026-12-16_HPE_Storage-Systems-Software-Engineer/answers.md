# Hewlett Packard Enterprise: Storage Systems/Software Engineer (Andover, MA (hybrid))

Apply: https://hpe.wd5.myworkdayjobs.com/WFMathpe/job/Andover-Massachusetts-United-States-of-America/Storage-Systems-Software-Engineer_1220196-1
Resume: see `resumes/2026-12-16/` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Hewlett Packard Enterprise?

Use the HPE answer in `applications/2026-12-07_HPE_Cloud-Software-Developer/answers.md`, then add: Storage systems software has to be correct under concurrency and failure, which is the part of systems work I enjoy most, from mutex-guarded state in my C++ server to validating untrusted input.

## Most technically challenging project

My poker server. It is a multi-threaded C++ server with a thread per client, so every change to shared game state had to be guarded with mutexes without stalling other players. I also implemented the WebSocket protocol (RFC 6455) from scratch, which meant parsing and validating frames from untrusted clients myself. Getting the locking right under many simultaneous connections took the most work.

## Form notes

Workday (Justin applies). Hybrid 2 days Andover MA.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
