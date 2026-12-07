# Mock ATS results: resumes for 2026-12-07

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**11/13 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_Microsoft.pdf](Justin_Resume_Microsoft.pdf) | Software Engineering, CoreAI (Seattle) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_ValsAI.pdf](Justin_Resume_ValsAI.pdf) | Platform Engineer (Early Career) (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Merck.pdf](Justin_Resume_Merck.pdf) | Specialist, Software Engineering (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_UniversityofIllinois.pdf](Justin_Resume_UniversityofIllinois.pdf) | Associate Software Engineer/Software Engineer-Hybrid (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_HewlettPackardEnterprise.pdf](Justin_Resume_HewlettPackardEnterprise.pdf) | Cloud Software Developer (California) | Workday | C | ❌ |
| [Justin_Resume_ShieldAI.pdf](Justin_Resume_ShieldAI.pdf) | Engineer I, Software Integration - New Grad - 6214 (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_TextronSystems.pdf](Justin_Resume_TextronSystems.pdf) | Software Engineer I (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Interco.pdf](Justin_Resume_Interco.pdf) | Junior Software Developer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_NorthropGrumman.pdf](Justin_Resume_NorthropGrumman.pdf) | Associate Simulation Software Engineer / Simulation Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_GlobalFoundries.pdf](Justin_Resume_GlobalFoundries.pdf) | Systems Engineer (2027 New College Graduate) (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_ThirdWaveSystems.pdf](Justin_Resume_ThirdWaveSystems.pdf) | Software Development Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_CACI.pdf](Justin_Resume_CACI.pdf) | Early Career NASA Spacecraft Data Services Web Software Developer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_RushdownStudios.pdf](Justin_Resume_RushdownStudios.pdf) | Associate Backend Engineer (New York) | Greenhouse | Partial Match | ❌ |

## Microsoft: Software Engineering, CoreAI (Seattle)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.87×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, C++, C, REST APIs, Observability / monitoring, LLMs, AI agents, Security, Testing
- Missing: C# / .NET, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Graduation window**

## Vals AI: Platform Engineer (Early Career) (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.68×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, HTML, React, REST APIs, AWS, Git, Observability / monitoring, LLMs, Evals, Distributed systems, Code review, Agile
- Missing: Django, FastAPI, Spark, OpenAI API, System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Relocation**

## Merck: Specialist, Software Engineering (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.75×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, React, AWS, Git, AI agents, AI-assisted development, Testing, Code review, Agile
- Missing: Azure, Debugging / failure diagnosis, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## University of Illinois: Associate Software Engineer/Software Engineer-Hybrid (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 0.78×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, SQL, HTML, Security, Testing, Embedded / firmware
- Missing: C# / .NET, PostgreSQL  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## Hewlett Packard Enterprise: Cloud Software Developer (California)

**Workday mock: C** ❌ FAIL · basic 4/5 met · preferred 0/0 met · avg match 0.90
- ✅ *basic* — Collaborates with project managers and development partners to ensure effective and efficient delivery, deploy → needs Observability / monitoring; found Observability / monitoring
- ✅ *basic* — Develops and maintains cloud application modules per feature specifications, adhering to security policies. → needs Security; found Security
- ✅ *basic* — Programming skills in Python, Java, Golang, or JavaScript. → any of Python, Java, JavaScript; found Python, Java, JavaScript
- ❌ *basic* — Understanding of basic testing, coding, and debugging procedures. → needs Testing, Debugging / failure diagnosis; found Testing
- ✅ *basic* — Understanding DevOps practices like continuous integration/continuous deployment (CI/CD). → needs CI/CD; found CI/CD
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Shield AI: Engineer I, Software Integration - New Grad - 6214 (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.83 = skills 0.83×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, Docker / containers, Git, Linux, Distributed systems, Data structures & algorithms, Networking (TCP/IP, UDP), Testing, Embedded / firmware, Device communication (serial/BLE/I2C), Sensors / data acquisition
- Missing: ROS, Hardware test / instrumentation, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Graduation window**

## Textron Systems: Software Engineer I (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.77×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: C++, C, Security, Testing
- Missing: C# / .NET  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## Interco: Junior Software Developer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.69 = skills 0.66×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: JavaScript, HTML, CSS, React, REST APIs, Docker / containers, CI/CD, Git, Performance / real-time, Testing
- Missing: Angular, Vue, FastAPI, PostgreSQL, Debugging / failure diagnosis, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Northrop Grumman: Associate Simulation Software Engineer / Simulation Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 0.95×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, CI/CD, Git, Linux, Security, Performance / real-time, Agile, Jira, Embedded / firmware, Sensors / data acquisition, RTOS
- Missing: Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**; **Relocation**

## GlobalFoundries: Systems Engineer (2027 New College Graduate) (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.75 = skills 0.74×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, Docker / containers, Networking (TCP/IP, UDP), Security, Testing, Embedded / firmware, Sensors / data acquisition
- Missing: Performance / real-time, System design, ROS, Hardware test / instrumentation  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Third Wave Systems: Software Development Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.82 = skills 0.82×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, AWS, Git, AI agents, AI-assisted development, Data structures & algorithms, Security, Testing, Code review, Agile
- Missing: Azure, Debugging / failure diagnosis, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## CACI: Early Career NASA Spacecraft Data Services Web Software Developer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.66 = skills 0.66×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: SQL, REST APIs, AWS, CI/CD, Git, Security, Testing, Jira
- Missing: C# / .NET, GCP, Azure, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**

## Rushdown Studios: Associate Backend Engineer (New York)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.61 = skills 0.52×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Java, C++, REST APIs, AWS
- Missing: C# / .NET, Rust, GCP, Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**
