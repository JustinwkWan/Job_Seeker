# Roblox: Engine Software Engineer, Early Career (San Mateo, CA (Tue-Thu on-site))

Apply: https://careers.roblox.com/jobs/8435831
Resume: see `resumes/2026-12-16/` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Roblox?

The engine is the foundation every Roblox experience runs on, so its performance and correctness reach every player. Most of my favorite work has been low-level C++, and I'd like to grow into engine work there.

## Most technically challenging project

My poker server. It is a multi-threaded C++ server with a thread per client, so every change to shared game state had to be guarded with mutexes without stalling other players. I also implemented the WebSocket protocol (RFC 6455) from scratch, which meant parsing and validating frames from untrusted clients myself. Getting the locking right under many simultaneous connections took the most work.

## Form notes

Greenhouse (careers.roblox.com). Onsite Tue-Thu San Mateo. Class-of-2027 posting. Rendering-team roles want graphics and GPU API experience (a gap).

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
