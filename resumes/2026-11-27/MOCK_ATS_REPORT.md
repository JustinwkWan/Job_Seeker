# Mock ATS results: resumes for 2026-11-27

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**2/2 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_ShieldAI.pdf](Justin_Resume_ShieldAI.pdf) | Software Engineer I, Hardware Test - 6647 (body says Software Engineer II) (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SynecticSolutions.pdf](Justin_Resume_SynecticSolutions.pdf) | Software Engineer 1 (California) | Greenhouse | Strong Match | ✅ |

## Shield AI: Software Engineer I, Hardware Test - 6647 (body says Software Engineer II) (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.75 = skills 0.76×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, Bash / shell, Git, Linux, Networking (TCP/IP, UDP), Testing, Code review, Embedded / firmware, Device communication (serial/BLE/I2C), Sensors / data acquisition, Error handling / fault recovery
- Missing: CI/CD, Hardware test / instrumentation, Debugging / failure diagnosis, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Synectic Solutions: Software Engineer 1 (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 0.88×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, C++, C, JavaScript, Linux, Security
- Missing: C# / .NET  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
