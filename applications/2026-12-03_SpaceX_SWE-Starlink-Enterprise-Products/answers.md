# SpaceX: Software Engineer (Starlink Enterprise Products) (Redmond, WA)

Apply: https://job-boards.greenhouse.io/spacex/jobs/8968037002
Resume: `resumes/2026-12-03/Justin_Resume_SpaceX.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

**On hold in QUEUE.md: Justin said "no SpaceX for now" (2026-11-30).**

## Role add-on: Starlink Enterprise Products

Enterprise customers need reliable service and clear controls over who can do what. At Digital Omni I built the API layer and the JWT and RBAC model for a business platform, and I'd like to bring that product sense to Starlink's enterprise offerings.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.
