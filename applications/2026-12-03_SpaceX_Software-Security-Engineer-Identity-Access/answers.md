# SpaceX: Software Security Engineer, Identity and Access (Starlink) (Redmond, WA or Hawthorne, CA)

Apply: https://job-boards.greenhouse.io/spacex/jobs/8969430002 (Redmond) · https://job-boards.greenhouse.io/spacex/jobs/8969418002 (Hawthorne)
Resume: `resumes/2026-12-03/Justin_Resume_SpaceX.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

**On hold in QUEUE.md: Justin said "no SpaceX for now" (2026-11-30).**

## Role add-on: Identity and Access

Identity is where a small mistake gives an attacker everything. Designing the JWT and RBAC model at Digital Omni showed me how easy it is to leave one route unchecked, and I'd like to work on identity systems where that discipline matters at Starlink's scale.

## Most technically challenging project

At Digital Omni Consulting I designed the authorization model for a property platform: JWT with role-based access control that separated agent and client scopes. The hard part was making sure every API path enforced it, so I put the checks at the API layer instead of the UI and tested the routes where a client could try to reach agent-only data.
