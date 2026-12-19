# VAST Data: Software Engineer, vForce VMS (Research Triangle Park, NC)

Apply: https://www.comeet.com/jobs/vastdata/43.001/software-engineer---vforce-vms/C1.77F
Resume: `resumes/2026-12-19/Justin_Resume_VASTData.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why VAST Data?

VAST is building a single platform for storage, databases and AI pipelines, and vForce works where that product meets real customer deployments. The role is entry-level and backend-focused in Python, with Linux and networking as pluses, which matches my experience.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and shared game state is guarded by mutexes, so the hard part was making sure no two threads could see a half-updated table. I also implemented the WebSocket protocol (RFC 6455) from scratch, including framing and masking, and validated every untrusted client frame before it reached game logic. A Claude API RAG service returns structured feedback after each hand.

## Form notes

Comeet. RTP, North Carolina. No salary listed. Entry-level.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
