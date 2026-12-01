# SpaceX: Software Engineer, Network (C++) (Seattle 8955825002 / Palo Alto 8946079002)

Resume: `resumes/2026-12-01/Justin_Resume_SpaceX.pdf` · Cover letter: `Justin_Wan_Cover_Letter_SpaceX.pdf` (this folder)

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

## Role add-on: Software Engineer, Network (C++)

On Network specifically: I've written multi-threaded C++ that keeps shared state consistent across connections and implemented a network protocol (RFC 6455) from scratch, and my research processed 802.11 traffic at the packet level. Writing real-time routing software for the Colossus fabric, where every microsecond shows up in training time, is the hardest version of that work I can imagine.

## Describe your most technically challenging project (if asked)

My Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the locking right (mutex-guarded critical sections that do not deadlock when a player disconnects mid-hand) took several rewrites. I implemented the WebSocket protocol (RFC 6455) from scratch, with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
