# Twitch: Software Engineer I, Creator Monetization (San Francisco)

Apply: https://job-boards.greenhouse.io/twitch/jobs/8986120002
Resume: `resumes/2026-12-18/Justin_Resume_Twitch.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Twitch?

Creator monetization is product engineering with real money and real people on the other end, at high traffic. I've built real-time multiplayer systems and full-stack products, and I want to learn how Twitch builds payment-adjacent features that creators rely on.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.

## Form notes

Greenhouse. San Francisco. $127,100-$185,000. Twitch is an Amazon company; benefits are Amazon's.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
