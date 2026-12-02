# Affirm: Software Engineer I, Fullstack (Disputes Platform) (Remote US)

Apply: https://job-boards.greenhouse.io/affirm/jobs/8221921003
Resume: `resumes/2026-12-02/Justin_Resume_Affirm.pdf` · Cover letter: `Justin_Wan_Cover_Letter_Affirm.pdf` (this folder)
Standard fields: `data/application_answers.json`.

## Why Affirm?

Affirm's promise is no hidden fees and no surprises, and the refund experience is where customers test that promise. I want my first full-time role to be on a team that owns a customer-facing product end to end, from the React front end through the backend services to on-call, and where getting the details right has a visible effect on people's trust.

## Most technically challenging project

At Digital Omni Consulting I designed the authorization model for a property platform: JWT with role-based access control that separated agent and client scopes. The hard part was making sure every API path enforced it, so I put the checks at the API layer rather than the UI and tested the routes where a client could try to reach agent-only data. It prevented privilege escalation without slowing the 10+ RESTful APIs I built on top of it.
