# Mock ATS results: resumes for 2026-12-12

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**11/11 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | New Graduate Engineer, Software (Starshield) (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_WorldViewOndasSentinel.pdf](Justin_Resume_WorldViewOndasSentinel.pdf) | Software Engineer I (Entry Level) (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_DMCEngineering.pdf](Justin_Resume_DMCEngineering.pdf) | Entry Level Software Engineer (UIUC Spring 2027) (Seattle) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_TURBOCAMInternational.pdf](Justin_Resume_TURBOCAMInternational.pdf) | Software Development Engineer (CORP) – 1st Shift (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Roblox.pdf](Justin_Resume_Roblox.pdf) | Software Engineer - Identity and Access Management (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Clera.pdf](Justin_Resume_Clera.pdf) | AI Engineer, Core Product (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_AccruentFortive.pdf](Justin_Resume_AccruentFortive.pdf) | Associate Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Experian.pdf](Justin_Resume_Experian.pdf) | Software Engineer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_DynaRobotics.pdf](Justin_Resume_DynaRobotics.pdf) | Forward Deployed Engineer, Robotics Software (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Alarmcom.pdf](Justin_Resume_Alarmcom.pdf) | Software Engineer I - Android (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Bandwidth.pdf](Justin_Resume_Bandwidth.pdf) | Software Engineer (Developer Relations, SI Integrations) (Other US) | Greenhouse | Strong Match | ✅ |

## SpaceX: New Graduate Engineer, Software (Starshield) (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.81×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, CI/CD, Linux, Networking (TCP/IP, UDP), Security, Performance / real-time, Testing, Sensors / data acquisition, Debugging / failure diagnosis
- Missing: C# / .NET, Operating systems, Hardware test / instrumentation  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Graduation window**

## World View (Ondas Sentinel): Software Engineer I (Entry Level) (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.95 = skills 0.91×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, SQL, HTML, CSS, React, Node.js, REST APIs, PostgreSQL, Docker / containers, CI/CD, Git, Testing, Agile
- Missing: NoSQL, MongoDB  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## DMC Engineering: Entry Level Software Engineer (UIUC Spring 2027) (Seattle)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.92×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: SQL, React, AI-assisted development, Testing, Code review, Debugging / failure diagnosis
- Missing: C# / .NET  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## TURBOCAM International: Software Development Engineer (CORP) – 1st Shift (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.81 = skills 0.86×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, C++, SQL, Data structures & algorithms
- Missing: C# / .NET  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Roblox: Software Engineer - Identity and Access Management (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.84×0.6 + title 0.40×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, REST APIs, Docker / containers, LLMs, AI agents, Data structures & algorithms, Networking (TCP/IP, UDP), Security, Code review
- Missing: C# / .NET, Go  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Clera: AI Engineer, Core Product (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 1.00×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, LLMs, RAG, AI agents
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Accruent (Fortive): Associate Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.85 = skills 0.76×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, REST APIs, CI/CD, Git, Observability / monitoring, AI agents, Claude, AI-assisted development, Security, Testing, Code review, Agile
- Missing: C# / .NET, Go, Rust, Kotlin  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Experian: Software Engineer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.70 = skills 0.50×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Testing
- Missing: System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Dyna Robotics: Forward Deployed Engineer, Robotics Software (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.84 = skills 0.94×0.6 + title 0.40×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Docker / containers, CI/CD, Observability / monitoring, AI agents, AI-assisted development, Distributed systems, Networking (TCP/IP, UDP), Performance / real-time, Testing, Embedded / firmware, Sensors / data acquisition, Debugging / failure diagnosis
- Missing: Inference / serving  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Alarm.com: Software Engineer I - Android (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.77 = skills 0.73×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Java, REST APIs, Git, AI-assisted development, Security, Performance / real-time, Testing, Code review
- Missing: Kotlin, Swift, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Bandwidth: Software Engineer (Developer Relations, SI Integrations) (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 0.88×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, JavaScript, REST APIs, CI/CD, GitHub Actions, LLMs, AI agents, MCP, Security, Testing, Code review, Debugging / failure diagnosis
- Missing: Terraform, OpenAI API  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
