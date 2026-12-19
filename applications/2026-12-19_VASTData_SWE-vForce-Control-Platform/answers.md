# VAST Data: Software Engineer, vForce Control & Platform (Research Triangle Park, NC)

Apply: https://www.comeet.com/jobs/vastdata/43.001/software-engineer---vforce-control--platform-rtp/C1.77E
Resume: `resumes/2026-12-19/Justin_Resume_VASTData.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why VAST Data?

The Control and Platform layer is where distributed coordination, failure detection and high availability live, close to the hardware and the network. My strongest projects are in C++ concurrency and networking, so this is the part of VAST's product I most want to work on.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and shared game state is guarded by mutexes, so the hard part was making sure no two threads could see a half-updated table. I also implemented the WebSocket protocol (RFC 6455) from scratch, including framing and masking, and validated every untrusted client frame before it reached game logic. A Claude API RAG service returns structured feedback after each hand.

## Form notes

Comeet. RTP, North Carolina. No salary listed. Entry-level. Pluses: RDMA, NVMe-oF, kernel debugging (true gaps).

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
