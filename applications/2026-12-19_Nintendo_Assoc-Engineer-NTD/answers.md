# Nintendo: Associate Engineer (NTD) (Redmond, WA)

Apply: https://careers.nintendo.com/?gh_jid=4557423009
Resume: `resumes/2026-12-19/Justin_Resume_Nintendo.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Nintendo?

Nintendo makes hardware and software together, and NTD's entry-level role covers both. Most of my strongest work is in C++, from a multi-threaded server to ESP32 firmware, and I'd like to learn Nintendo's tools and practices from senior engineers.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and shared game state is guarded by mutexes, so the hard part was making sure no two threads could see a half-updated table. I also implemented the WebSocket protocol (RFC 6455) from scratch, including framing and masking, and validated every untrusted client frame before it reached game logic. A Claude API RAG service returns structured feedback after each hand.

## Form notes

Greenhouse (careers.nintendo.com). Redmond on-site. $108,450-$173,550. No sponsorship; valid passport may be required; up to 10% travel.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
