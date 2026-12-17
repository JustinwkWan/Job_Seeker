# Medtronic: Software Development Engineer I in Test (SDET) (Fridley, MN (on-site))

Apply: https://medtronic.wd1.myworkdayjobs.com/MedtronicCareers/job/Fridley-Minnesota-United-States-of-America/Software-Development-Engineer-I-in-Test--SDET---Onsite_R83967-2
Resume: `resumes/2026-12-17/Justin_Resume_Medtronic.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Medtronic?

Medtronic's software runs on devices patients depend on, so testing is part of the product. I like writing the checks that catch failures before they ship, and I'd rather do that where it matters this much.

## Most technically challenging project

My multi-threaded C++ poker server. Each client gets its own thread, and the shared table state is guarded by mutexes, so the hard part was making every action safe under concurrent access without stalling the game. I also implemented the WebSocket protocol (RFC 6455) from scratch, which meant parsing and validating every untrusted client frame myself. A Claude API RAG service then gives players structured feedback after each hand.

## Form notes

Workday (Justin applies). On-site Fridley MN. $74,400-$111,600.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
