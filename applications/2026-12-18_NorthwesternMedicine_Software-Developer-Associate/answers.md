# Northwestern Medicine: Software Developer Associate (Chicago)

Apply: https://jobs.smartrecruiters.com/NorthwesternMedicine/744000167761005-software-developer-associate-
Resume: `resumes/2026-12-18/Justin_Resume_NorthwesternMedicine.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Northwestern Medicine?

Northwestern Medicine's software supports patient care, so reliability and clear documentation matter more than speed. I want to start on a team that builds full-stack applications for clinicians, and the role's mix of development, code review and operational support fits how I like to work.

## Most technically challenging project

The multi-threaded C++ poker server. Each client gets its own thread, and all of them read and write the same game state, so I had to decide exactly which critical sections needed a mutex and keep them short enough that one slow client could not stall a table. I also implemented the WebSocket protocol (RFC 6455) myself, which meant validating every frame from an untrusted client before acting on it.

## Form notes

SmartRecruiters. Chicago. $82,451-$119,558.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
