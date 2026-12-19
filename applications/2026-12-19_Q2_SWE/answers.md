# Q2: Software Engineer (Austin, TX)

Apply: https://q2ebanking.wd5.myworkdayjobs.com/Q2/job/Austin-TX/Software-Engineer_REQ-13193
Resume: `resumes/2026-12-19/Justin_Resume_Q2.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Q2?

Q2 builds digital banking for financial institutions, and this role builds custom extensions for customers on the Q2 platform, from back end to web page. I like work that ships for a specific customer.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and shared game state is guarded by mutexes, so the hard part was making sure no two threads could see a half-updated table. I also implemented the WebSocket protocol (RFC 6455) from scratch, including framing and masking, and validated every untrusted client frame before it reached game logic. A Claude API RAG service returns structured feedback after each hand.

## Form notes

Workday. Austin, TX hybrid. No salary listed. No sponsorship; occasional on-call.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
