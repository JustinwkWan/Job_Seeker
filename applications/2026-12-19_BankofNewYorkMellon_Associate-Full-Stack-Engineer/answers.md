# BNY: Associate, Full-Stack Engineer (Jersey City, NJ)

Apply: https://eofe.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/84367
Resume: `resumes/2026-12-19/Justin_Resume_BankofNewYorkMellon.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why BNY?

BNY sits at the center of global finance, and its engineers build and maintain the systems that run it. The associate role covers the full stack plus testing and deployment, which matches my experience.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and shared game state is guarded by mutexes, so the hard part was making sure no two threads could see a half-updated table. I also implemented the WebSocket protocol (RFC 6455) from scratch, including framing and masking, and validated every untrusted client frame before it reached game logic. A Claude API RAG service returns structured feedback after each hand.

## Form notes

Oracle Cloud. Jersey City, NJ. No salary listed.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
