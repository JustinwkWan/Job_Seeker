# Mock ATS results: resumes for 2026-12-04

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**9/10 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_RelativitySpace.pdf](Justin_Resume_RelativitySpace.pdf) | Software Engineer I (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Pinwheel.pdf](Justin_Resume_Pinwheel.pdf) | Engineer, Integrations (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_AuroraInnovation.pdf](Justin_Resume_AuroraInnovation.pdf) | Software Engineer - Customer Experience (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SimVentions.pdf](Justin_Resume_SimVentions.pdf) | Software Developer I (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_KeysightTechnologies.pdf](Justin_Resume_KeysightTechnologies.pdf) | R&D Software Engineer (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_AbbVie.pdf](Justin_Resume_AbbVie.pdf) | Associate Data Engineer I (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_OshkoshJLG.pdf](Justin_Resume_OshkoshJLG.pdf) | Engineer - Data Science (Other US) | Workday | A | ✅ |
| [Justin_Resume_AeroVironmentAV.pdf](Justin_Resume_AeroVironmentAV.pdf) | Junior Software Quality Engineer (California) | Workday | A | ✅ |
| [Justin_Resume_PayPal.pdf](Justin_Resume_PayPal.pdf) | Machine Learning Engineer (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_MotorolaSolutions.pdf](Justin_Resume_MotorolaSolutions.pdf) | Business Applications Developer (Other US) | Workday | D | ❌ |

## Relativity Space: Software Engineer I (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.94 = skills 0.89×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, C++, C, CI/CD, Git, Linux, Data structures & algorithms, Performance / real-time, Testing, Embedded / firmware
- Missing: Rust, Hardware test / instrumentation  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Pinwheel: Engineer, Integrations (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Node.js, REST APIs, Observability / monitoring, Agile, Jira
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Aurora Innovation: Software Engineer - Customer Experience (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.85 = skills 0.91×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, JavaScript, SQL, React, REST APIs, Git, Observability / monitoring, Claude, AI-assisted development, Testing, Code review
- Missing: PostgreSQL  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## SimVentions: Software Developer I (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.80 = skills 0.83×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, SQL, HTML, CSS, React, Node.js, MySQL, CI/CD, Security, Testing, Agile, Jira
- Missing: Angular, Spring, MongoDB  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**

## Keysight Technologies: R&D Software Engineer (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 0.78×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, REST APIs, CI/CD, Git, Concurrency / multithreading, Data structures & algorithms, Performance / real-time, Testing, Code review
- Missing: Rust, Debugging / failure diagnosis, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## AbbVie: Associate Data Engineer I (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, SQL, HTML, REST APIs, Observability / monitoring, LLMs, Data structures & algorithms, Security
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Oshkosh (JLG): Engineer - Data Science (Other US)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 0/0 met · avg match 1.00
- ✅ *basic* — About JLG, an Oshkosh company JLG began in 1969, when our founder, John L. Grove set out to resolve growing sa → any of Python, Java, C++, Scala, SQL, Bash / shell, Data structures & algorithms; found Python, Java, C++, SQL, Bash / shell, Data structures & algorithms
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## AeroVironment (AV): Junior Software Quality Engineer (California)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 1/1 met · avg match 1.00
- ✅ *basic* — Worker Type Regular Job Description AV's Titan Division is seeking a T1 Software Quality Assurance Engineer to → any of Python, REST APIs, Git, Linux, Evals, Testing, Agile, Jira, Debugging / failure diagnosis, Configuration management; found Python, REST APIs, Git, Linux, Evals, Testing, Agile, Jira
- ✅ *preferred* — Worker Type Regular Job Description AV's Titan Division is seeking a T1 Software Quality Assurance Engineer to → any of Python, REST APIs, Git, Linux, Evals, Testing, Agile, Jira, Debugging / failure diagnosis, Configuration management; found Python, REST APIs, Git, Linux, Evals, Testing, Agile, Jira
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## PayPal: Machine Learning Engineer (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.69 = skills 0.71×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: SQL, REST APIs, AWS, Docker / containers, LLMs, RAG, AI agents, Claude, AI-assisted development, Data structures & algorithms, Security, Testing
- Missing: Spark, Fine-tuning, PyTorch, TensorFlow, Inference / serving  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**; **Graduation window**

## Motorola Solutions: Business Applications Developer (Other US)

**Workday mock: D** ❌ FAIL · basic 0/1 met · preferred 0/1 met · avg match 0.30
- ❌ *basic* — Company Overview At Motorola Solutions, we believe that everything starts with our people. We’re a global clos → asks 1+ yrs; resume shows 0.3 yrs SWE-titled
- ❌ *preferred* — Company Overview At Motorola Solutions, we believe that everything starts with our people. We’re a global clos → asks 1+ yrs; resume shows 0.3 yrs SWE-titled
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**; **Relocation**
