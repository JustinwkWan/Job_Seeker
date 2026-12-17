# MiniMed: Software Engineer I, Mobile Apps (San Diego, CA)

Apply: https://mdtkangaroo.wd108.myworkdayjobs.com/minimedcareers/job/san-diego-california-united-states-of-america/software-engineer-i---mobile-apps_r-802737
Resume: `resumes/2026-12-17/Justin_Resume_MiniMed.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why MiniMed?

MiniMed's apps connect people to their insulin pumps, so reliability and security in the app matter for their health. My BLE and device work is a direct start on that.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and the shared table state is guarded by mutexes, so the hard part was making every action safe under concurrent access without stalling the game. I also implemented the WebSocket protocol (RFC 6455) from scratch, which meant parsing and validating every untrusted client frame myself. A Claude API RAG service then gives players structured feedback after each hand.

## Form notes

Workday (MiniMed tenant, readable). San Diego CA. $71,000-$121,000.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
