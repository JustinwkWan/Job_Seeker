# SpaceX: Software Engineer (Starlink Aviation) (Redmond, WA)

Apply: https://job-boards.greenhouse.io/spacex/jobs/8968043002
Resume: `resumes/2026-12-03/Justin_Resume_SpaceX.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

**On hold in QUEUE.md: Justin said "no SpaceX for now" (2026-11-30).**

## Role add-on: Starlink Aviation

Aviation connectivity has to survive handoffs and dropped links. In my wearable tracker I streamed sensor data over BLE with handling for dropped connections, and in the poker server I dealt with clients disconnecting mid-hand. I'd like to work on the same problem for aircraft.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.
