# Esri: C++ Software Developer I - Raster Analysis (Redlands, CA)

Apply: https://www.esri.com/careers/5312170007
Resume: `resumes/2026-12-03/Justin_Resume_Esri.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Esri?

Raster analysis is performance-critical C++ on large scientific datasets, which is the kind of work I enjoyed most in my simulation pipeline. Esri's tools are used for real decisions about land, water and cities, and I'd like to build on that.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.
