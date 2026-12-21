# Symbotic: Software Engineer, Core Systems & Platform Services (Wilmington, MA)

Apply: https://symbotic.wd504.myworkdayjobs.com/Symbotic/job/USA-Wilmington--MA---HQ/Software-Engineer--Core-Systems---Platform-Services_R8392
Resume: `resumes/2026-12-21/Justin_Resume_Symbotic.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Symbotic?

Symbotic's warehouse robots only work when software and mechanics behave together, and Platform Services is where lift orchestration decides throughput in real time. I like concurrent systems whose behavior you can measure, and here the measurement is packages moving.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and the shared table state is guarded by mutexes, so the hard part was making every action safe under concurrent access without stalling the game. I also implemented the WebSocket protocol (RFC 6455) from scratch, which meant parsing and validating every untrusted client frame myself. A Claude API RAG service then gives players structured feedback after each hand.

## Form notes

Workday (Justin applies himself). Wilmington MA, hybrid. $93,000-$136,400. Up to 10% travel; valid driver's license and a personal credit card for expenses. Earlier Symbotic application folder: 2026-12-17 (Integrated Testing).

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
