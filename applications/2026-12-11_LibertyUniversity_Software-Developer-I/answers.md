# Liberty University: Software Developer I (Remote)

Apply: https://liberty.wd5.myworkdayjobs.com/lu_job_board_staff/job/Remote-Location/Software-Developer-I-for-Information-Services_R0013531
Resume: `resumes/2026-12-11/Justin_Resume_LibertyUniversity.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Liberty University?

Liberty's Information Services team builds software used by a large university community. I've spent two years as a TA supporting students, and I'd like to build the systems that support them.

The role grows scope over time on varied projects, which suits an early-career developer.

## Most technically challenging project

The Poker Server. I wrote a multi-threaded C++ game server with a thread-per-client model, where every connection reads and changes shared game state. Getting the mutex-guarded critical sections right without deadlocks or races took careful design and a lot of debugging. I also implemented the WebSocket protocol (RFC 6455) from scratch, validating every frame from untrusted clients, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.

## Form notes

Workday form (Justin applies). Remote. C#, Vue/Angular are gaps.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
