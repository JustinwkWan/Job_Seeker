# SpaceX: Wireless Software Engineer (Starlink) (Redmond 8966313002 / Palo Alto 8962922002)

Resume: `resumes/2026-12-01/Justin_Resume_SpaceX.pdf` · Cover letter: `Justin_Wan_Cover_Letter_SpaceX.pdf` (this folder)

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

## Role add-on: Wireless Software Engineer

On Starlink Wireless specifically: my research captured and analyzed 802.11 traffic (500,000+ MAC addresses) and detected spoofed GPS signals with LSTM models, and I've written embedded C++ on an ESP32 with I2C, UART and BLE. Physical and MAC layer software for a satellite network is where that interest leads, and Starlink is in Redmond, close to where I live.

## Describe your most technically challenging project (if asked)

My Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the locking right (mutex-guarded critical sections that do not deadlock when a player disconnects mid-hand) took several rewrites. I implemented the WebSocket protocol (RFC 6455) from scratch, with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
