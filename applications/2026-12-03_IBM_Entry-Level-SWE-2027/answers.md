# IBM: Entry Level Software Engineer 2027 (Austin, TX)

Apply: https://www.ibm.com/careers/search?q=Entry%20Level%20Software%20Engineer%202027
Resume: `resumes/2026-12-03/Justin_Resume_IBM.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why IBM?

IBM's configurator work is backend engineering where correctness matters: a wrong rule means a wrong order or a wrong build. I like problems where clean data models and careful troubleshooting decide the outcome, and I'd like to start on a team that maintains systems the business depends on.

## Most technically challenging project

At Digital Omni Consulting I designed the authorization model for a property platform: JWT with role-based access control that separated agent and client scopes. The hard part was making sure every API path enforced it, so I put the checks at the API layer instead of the UI and tested the routes where a client could try to reach agent-only data.
