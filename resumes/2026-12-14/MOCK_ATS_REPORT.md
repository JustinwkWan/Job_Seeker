# Mock ATS results: resumes for 2026-12-14

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**4/4 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_Microsoft.pdf](Justin_Resume_Microsoft.pdf) | Software Engineer - Red Team (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_eClerx.pdf](Justin_Resume_eClerx.pdf) | AI Engineer (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_LazarusAI.pdf](Justin_Resume_LazarusAI.pdf) | Forward Deployed Software Engineer (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_PersonaAI.pdf](Justin_Resume_PersonaAI.pdf) | Engineer I, Perception (Other US) | Greenhouse | Good Match | ✅ |

## Microsoft: Software Engineer - Red Team (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.72 = skills 0.70×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, C++, C, AWS, GCP, LLMs, AI agents, Security, Testing, Code review
- Missing: C# / .NET, Go, Rust, Azure, System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## eClerx: AI Engineer (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.91 = skills 0.85×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, REST APIs, AWS, GCP, Docker / containers, CI/CD, Git, Observability / monitoring, LLMs, AI agents, Security, Testing, Debugging / failure diagnosis
- Missing: Snowflake, Azure, Fine-tuning  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Lazarus AI: Forward Deployed Software Engineer (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, REST APIs, GCP, Git, LLMs, Prompt engineering
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Persona AI: Engineer I, Perception (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.76 = skills 0.77×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, PyTorch, Performance / real-time, Embedded / firmware, Sensors / data acquisition
- Missing: CUDA, ROS  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**
