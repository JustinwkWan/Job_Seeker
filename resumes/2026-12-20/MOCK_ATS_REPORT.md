# Mock ATS results: resumes for 2026-12-20

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**4/4 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_Parambil.pdf](Justin_Resume_Parambil.pdf) | Forward Deployed Engineer (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SystImmune.pdf](Justin_Resume_SystImmune.pdf) | Data Engineer (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SSCSpace.pdf](Justin_Resume_SSCSpace.pdf) | Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_IncredibleTechnologies.pdf](Justin_Resume_IncredibleTechnologies.pdf) | Junior Systems Software Engineer (Other US) | Greenhouse | Good Match | ✅ |

## Parambil: Forward Deployed Engineer (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 1.00×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, SQL, REST APIs, AI agents, AI-assisted development, Security
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## SystImmune: Data Engineer (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.80×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, JavaScript, SQL, HTML, CSS, React, Node.js, REST APIs, MySQL, PostgreSQL, Docker / containers, CI/CD, Linux, Security, Testing, Error handling / fault recovery
- Missing: Django, MongoDB, Airflow, Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## SSC Space: Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.77×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, REST APIs, Kubernetes, CI/CD, Git, Linux, Observability / monitoring, AI agents, AI-assisted development
- Missing: Go, NoSQL, Kafka  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Incredible Technologies: Junior Systems Software Engineer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.79 = skills 0.76×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, Bash / shell, Git, Linux
- Missing: Operating systems, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**
