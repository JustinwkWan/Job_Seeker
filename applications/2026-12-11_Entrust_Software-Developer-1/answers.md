# Entrust: Software Developer 1 (Shakopee, MN)

Apply: https://entrust.wd1.myworkdayjobs.com/entrustcareers/job/United-States---Shakopee-MN-GHQ/Software-Developer-I_R004517
Resume: `resumes/2026-12-11/Justin_Resume_Entrust.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Entrust?

Entrust's printers produce the cards and passports people rely on to prove who they are. I'd like to start on a hardware-connected product where reliability matters and experienced developers mentor new ones.

This role mixes C++/Java device software with ML integration, which matches my embedded firmware, concurrency and LSTM work.

## Most technically challenging project

The Poker Server. I wrote a multi-threaded C++ game server with a thread-per-client model, where every connection reads and changes shared game state. Getting the mutex-guarded critical sections right without deadlocks or races took careful design and a lot of debugging. I also implemented the WebSocket protocol (RFC 6455) from scratch, validating every frame from untrusted clients, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.

## Form notes

Workday form (Justin applies). Hybrid, 3 days a week in Shakopee. Windows OS hardening and C# are gaps.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
