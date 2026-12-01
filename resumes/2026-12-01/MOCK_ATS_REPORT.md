# Mock ATS results: resumes for 2026-12-01

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**9/10 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Safety (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Ads Product (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Network (C++) (Seattle) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Network (C++) (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Evaluation Infrastructure (California) | Greenhouse | Partial Match | ❌ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Wireless Software Engineer (Starlink) (Seattle) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Wireless Software Engineer (Starlink) (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Sparksoft.pdf](Justin_Resume_Sparksoft.pdf) | Junior Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Cloudflare.pdf](Justin_Resume_Cloudflare.pdf) | Community Engineer, AI & Developer Experience (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_CocoRobotics.pdf](Justin_Resume_CocoRobotics.pdf) | System Software Engineer (California) | Greenhouse | Good Match | ✅ |

## SpaceX: Software Engineer, Safety (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.72 = skills 0.64×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Java, TypeScript, JavaScript, SQL, React, REST APIs, MySQL, AWS, Docker / containers, Kubernetes, Security, Performance / real-time
- Missing: Scala, Angular, Vue, GraphQL, PostgreSQL, GCP, Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Software Engineer, Ads Product (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.68 = skills 0.62×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, React, LLMs, Distributed systems
- Missing: Rust, Scala, gRPC  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Software Engineer, Network (C++) (Seattle)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.88×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: C++, C, CI/CD, Observability / monitoring, Distributed systems, Data structures & algorithms, Networking (TCP/IP, UDP), Security, Performance / real-time, Testing, Code review
- Missing: Hardware test / instrumentation, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Software Engineer, Network (C++) (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.88×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: C++, C, CI/CD, Observability / monitoring, Distributed systems, Data structures & algorithms, Networking (TCP/IP, UDP), Security, Performance / real-time, Testing, Code review
- Missing: Hardware test / instrumentation, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Software Engineer, Evaluation Infrastructure (California)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.63 = skills 0.56×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, LLMs, Evals, Distributed systems
- Missing: Rust, PyTorch, Inference / serving, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Wireless Software Engineer (Starlink) (Seattle)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.87×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: C++, C, Data structures & algorithms, Networking (TCP/IP, UDP), Performance / real-time, Testing, Embedded / firmware
- Missing: Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Wireless Software Engineer (Starlink) (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.87×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: C++, C, Data structures & algorithms, Networking (TCP/IP, UDP), Performance / real-time, Testing, Embedded / firmware
- Missing: Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Sparksoft: Junior Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.77×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, SQL, REST APIs, AWS, Docker / containers, Kubernetes, CI/CD, GitHub Actions, Git, Linux, Observability / monitoring, Concurrency / multithreading, Data structures & algorithms, Security, Testing, Agile, Error handling / fault recovery
- Missing: Azure, Terraform, Operating systems, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**

## Cloudflare: Community Engineer, AI & Developer Experience (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.85 = skills 1.00×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: REST APIs, AI agents, AI-assisted development
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Visa sponsorship**

## Coco Robotics: System Software Engineer (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.74×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: C++, Docker / containers, Linux, Embedded / firmware, Sensors / data acquisition
- Missing: Rust, Operating systems, ROS  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
