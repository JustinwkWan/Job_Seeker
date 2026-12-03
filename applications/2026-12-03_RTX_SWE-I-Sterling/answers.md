# RTX: Software Engineer I (Onsite), Sterling VA (Sterling, VA)

Apply: https://globalhr.wd5.myworkdayjobs.com/REC_RTX_Ext_Gateway/job/US-VA-STERLING-291--22640-Davis-Dr--DAVIS/Software-Engineer-I--Onsite-_01892376
Resume: `resumes/2026-12-03/Justin_Resume_RTX.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

Why RTX: use the company-wide answer in `applications/2026-12-02_RTX_Associate-SWE-I-CDS/answers.md`, plus the role add-on below.

## Role add-on: Software Engineer I, Sterling

This role asks for network programming and packet-level diagnostics, which is the part of my background I enjoy most: the PyShark capture pipeline in my research and the WebSocket implementation in my C++ server. I'm a U.S. citizen and ready to go through the Secret clearance process after starting.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.
