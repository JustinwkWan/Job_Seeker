# Mock ATS results: resumes for 2026-12-02

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**8/9 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_ScoutAI.pdf](Justin_Resume_ScoutAI.pdf) | Software Engineer, Agent Harnessing (New Grad, 2027) (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_OctantBio.pdf](Justin_Resume_OctantBio.pdf) | Software Engineer, Agentic Discovery (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_KairosPower.pdf](Justin_Resume_KairosPower.pdf) | Platform Automation and Infrastructure Engineer (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_KairosPower.pdf](Justin_Resume_KairosPower.pdf) | Software Engineer, Modeling and Simulation (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Affirm.pdf](Justin_Resume_Affirm.pdf) | Software Engineer I, Fullstack (Disputes Platform) (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Talkdesk.pdf](Justin_Resume_Talkdesk.pdf) | Applied AI Engineer (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Flight Software Engineer (Starlink Mobile) (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Ads Serving (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_FullStory.pdf](Justin_Resume_FullStory.pdf) | Data Engineer (Other US) | Greenhouse | Partial Match | ❌ |

## Scout AI: Software Engineer, Agent Harnessing (New Grad, 2027) (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.75 = skills 0.74×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, REST APIs, LLMs, AI agents, Evals, AI-assisted development, Security, Performance / real-time
- Missing: Prompt engineering, Fine-tuning, PyTorch  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Relocation**; **Graduation window**

## Octant Bio: Software Engineer, Agentic Discovery (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.79 = skills 0.82×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, AWS, Git, Observability / monitoring, LLMs, AI agents, MCP, Claude, AI-assisted development, Testing, Code review
- Missing: Hardware test / instrumentation, Sensors / data acquisition, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Kairos Power: Platform Automation and Infrastructure Engineer (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.73 = skills 0.81×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Bash / shell, AWS, Docker / containers, CI/CD, GitHub Actions, Git, Linux, Grafana, Observability / monitoring, AI agents, Networking (TCP/IP, UDP), Security, Performance / real-time, Testing, Code review
- Missing: GCP, Terraform, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**

## Kairos Power: Software Engineer, Modeling and Simulation (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 0.95×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, Bash / shell, REST APIs, AWS, Docker / containers, CI/CD, Git, Linux, Data structures & algorithms, Security, Performance / real-time, Testing, Code review
- Missing: GCP  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## Affirm: Software Engineer I, Fullstack (Disputes Platform) (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.68 = skills 0.57×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, React, REST APIs, Code review
- Missing: Kotlin, Vue, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Talkdesk: Applied AI Engineer (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.80×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, REST APIs, AWS, Observability / monitoring, LLMs, RAG, AI agents, MCP, AI-assisted development
- Missing: GCP, Azure, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## SpaceX: Flight Software Engineer (Starlink Mobile) (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.76 = skills 0.71×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: C++, C, Linux, Performance / real-time, Testing, Embedded / firmware
- Missing: Rust, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## SpaceX: Software Engineer, Ads Serving (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.68×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, Observability / monitoring, Distributed systems, Performance / real-time
- Missing: Rust, Scala, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## FullStory: Data Engineer (Other US)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.64 = skills 0.57×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, SQL, REST APIs, MCP, Code review
- Missing: Go, Spark, Airflow, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**
