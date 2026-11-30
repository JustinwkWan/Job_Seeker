# Mock ATS results: resumes for 2026-11-30

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**4/6 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | GTM Applications Engineer (New York) | Greenhouse | Partial Match | ❌ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | GTM Applications Engineer (California) | Greenhouse | Partial Match | ❌ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Site Reliability Engineer, Observability (Starlink) (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Site Reliability Engineer, Observability (Starlink) (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Site Reliability Engineer, Observability (Starlink) (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_MSCI.pdf](Justin_Resume_MSCI.pdf) | Software Engineer (New York) | Greenhouse | Strong Match | ✅ |

## SpaceX: GTM Applications Engineer (New York)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.62 = skills 0.58×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, JavaScript, SQL, React, REST APIs, Docker / containers, Kubernetes, CI/CD, Git, Linux, Observability / monitoring, Testing
- Missing: C# / .NET, Go, Scala, Angular, Next.js, PostgreSQL, Kafka, Terraform, Operating systems, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## SpaceX: GTM Applications Engineer (California)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.62 = skills 0.58×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, JavaScript, SQL, React, REST APIs, Docker / containers, Kubernetes, CI/CD, Git, Linux, Observability / monitoring, Testing
- Missing: C# / .NET, Go, Scala, Angular, Next.js, PostgreSQL, Kafka, Terraform, Operating systems, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## SpaceX: Site Reliability Engineer, Observability (Starlink) (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.77×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, Docker / containers, Kubernetes, CI/CD, Linux, Prometheus, Grafana, Observability / monitoring, Networking (TCP/IP, UDP), Testing
- Missing: Go, Terraform, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Site Reliability Engineer, Observability (Starlink) (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.77×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, Docker / containers, Kubernetes, CI/CD, Linux, Prometheus, Grafana, Observability / monitoring, Networking (TCP/IP, UDP), Testing
- Missing: Go, Terraform, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Site Reliability Engineer, Observability (Starlink) (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.77×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, Docker / containers, Kubernetes, CI/CD, Linux, Prometheus, Grafana, Observability / monitoring, Networking (TCP/IP, UDP), Testing
- Missing: Go, Terraform, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## MSCI: Software Engineer (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 1.00 = skills 1.00×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Java, C++, TypeScript, Testing, CI/CD
- Missing: -  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
