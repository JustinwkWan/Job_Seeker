# Rushdown Studios: Associate Backend Engineer (Saratoga Springs, NY)

Apply: https://job-boards.greenhouse.io/rushdownstudios/jobs/4537483009
Resume: `resumes/2026-12-07/Justin_Resume_RushdownStudios.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Rushdown Studios?

Rushdown works on the multiplayer problems that are hardest to get right, and says it gives engineers clear ownership. I built a multiplayer server on my own because I wanted to understand those problems. I'd like to keep working on them with people who have shipped games at a much larger scale.

## Most technically challenging project

My Poker Server, a multi-threaded C++ game server with a thread-per-client model. Several clients read and change the same game state, so I guarded the critical sections with mutexes. I also implemented RFC 6455 from scratch, with strict validation of every frame from an untrusted client before it could touch shared state.

## Notes for this form

Form question, "Which of the following most accurately reflects the length of your professional experience in the software or games industries?": **0-1 Years**.

### What makes you interested in working (or continuing to work) in the games industry?

I like building the part of a game players never see. My biggest personal project is a multiplayer poker server in C++, and the problems that kept me going were backend ones: several players acting on the same state at once, clients that can't be trusted, and connections that all have to stay in step. I also worked on a 2D platformer in Unity with a team, which showed me how much a game depends on engineers and designers trading feedback. I want to work on those problems in games that people play every day.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
