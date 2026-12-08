# Mock ATS results: resumes for 2026-12-08

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**19/20 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_BuiltTechnologies.pdf](Justin_Resume_BuiltTechnologies.pdf) | Software Engineer I - Internal Tooling (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_DHIGroup.pdf](Justin_Resume_DHIGroup.pdf) | Associate Software Engineer (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_MassMutual.pdf](Justin_Resume_MassMutual.pdf) | AI Engineer (New York;Other US) | Workday | A | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Full Stack Software Engineer - Components - Software Tools (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_HewlettPackardEnterprise.pdf](Justin_Resume_HewlettPackardEnterprise.pdf) | Cloud Engineer Graduate (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Everfox.pdf](Justin_Resume_Everfox.pdf) | Software Engineer I (Other US) | Workday | A | ✅ |
| [Justin_Resume_Uber.pdf](Justin_Resume_Uber.pdf) | Software Engineer I - AV Labs - Platform (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_GeneralMotors.pdf](Justin_Resume_GeneralMotors.pdf) | Software Engineer, AV Data Collection - Early Career (California) | Workday | A | ✅ |
| [Justin_Resume_MachinaCognitaTechnologies.pdf](Justin_Resume_MachinaCognitaTechnologies.pdf) | Junior Software Engineer (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_MachinaCognitaTechnologies.pdf](Justin_Resume_MachinaCognitaTechnologies.pdf) | Junior Machine Learning Engineer (California) | Greenhouse | Partial Match | ❌ |
| [Justin_Resume_DellTechnologies.pdf](Justin_Resume_DellTechnologies.pdf) | ISG Software Engineer 1 (New Grad 2027) (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_GrantPUD.pdf](Justin_Resume_GrantPUD.pdf) | Software Dev Engineer I (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_PureStorage.pdf](Justin_Resume_PureStorage.pdf) | Software Engineer, Hyperscale CI and Testfleet Support (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Nebo.pdf](Justin_Resume_Nebo.pdf) | Entry-Level Full Stack Engineering (or Externship) (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Baba.pdf](Justin_Resume_Baba.pdf) | Software Engineer (New York) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Deluxe.pdf](Justin_Resume_Deluxe.pdf) | Data Engineer - Associate (Other US) | Workday | A | ✅ |
| [Justin_Resume_IONGroup.pdf](Justin_Resume_IONGroup.pdf) | Software Developer, 2027 Leadership Development Program (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Apple.pdf](Justin_Resume_Apple.pdf) | Home Energy Software Engineer (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_QuestDiagnostics.pdf](Justin_Resume_QuestDiagnostics.pdf) | LIMS/LIS Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_FordMotorCompany.pdf](Justin_Resume_FordMotorCompany.pdf) | Full Stack Software Engineer (Other US) | Greenhouse | Good Match | ✅ |

## Built Technologies: Software Engineer I - Internal Tooling (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.81 = skills 0.77×0.6 + title 0.75×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, React, REST APIs, AWS, LLMs, AI agents, MCP, Claude, Testing, Code review
- Missing: Next.js, PostgreSQL, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## DHI Group: Associate Software Engineer (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.82×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, JavaScript, SQL, React, REST APIs, MySQL, AWS, CI/CD, Git, Linux, AI-assisted development, Security, Testing, Code review
- Missing: Angular, Vue, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**

## MassMutual: AI Engineer (New York;Other US)

**Workday mock: A** ✅ PASS · basic 3/3 met · preferred 4/5 met · avg match 0.91
- ✅ *basic* — Bachelor's degree in Computer Science, Statistics, Applied Mathematics, Electrical Engineering, Physics, Data  → degree found: B.S.
- ✅ *basic* — Exposure to machine learning, statistics, natural language processing, generative AI, or LLM-based approaches. → any of LLMs; found LLMs
- ✅ *basic* — Experience programming in Python, with the ability to write functional, readable code and continue developing  → needs Python; found Python
- ⚪ *basic* — Understanding of the AI/ML development workflow, including data preparation, model training, evaluation, exper → not screenable from a resume
- ❌ *preferred* — 1+ years professional experience in data science, machine learning, artificial intelligence, AI engineering, s → asks 1+ yrs; resume shows 0.3 yrs SWE-titled
- ✅ *preferred* — Hands-on exposure to LLM tooling or agentic AI frameworks, such as MCP, AWS Strands, or Bedrock AgentCore, thr → any of AWS, LLMs, AI agents, MCP; found AWS, LLMs, AI agents, MCP
- ✅ *preferred* — Experience with SQL and working with structured data; familiarity with cloud platforms or data infrastructure  → any of SQL; found SQL
- ⚪ *preferred* — Demonstrated intellectual curiosity and initiative, such as independent projects, open-source contributions, p → not screenable from a resume
- ⚪ *preferred* — Clear written and verbal communication skills, with the ability to document work thoroughly and present findin → not screenable from a resume
- ⚪ *preferred* — What to Expect as Part of MassMutual and the Team → not screenable from a resume
- ⚪ *preferred* — Regular meetings with the AI & Data Science team → not screenable from a resume
- ⚪ *preferred* — Focused one-on-one meetings with your manager → not screenable from a resume
- ✅ *preferred* — Networking opportunities including access to Asian, Hispanic/Latinx, African American, women, LGBTQIA+, vetera → needs Networking (TCP/IP, UDP); found Networking (TCP/IP, UDP)
- ✅ *preferred* — Access to learning content on Degreed and other informational platforms → degree found: B.S.
- ⚪ *preferred* — Your ethics and integrity will be valued by a company with a strong and stable ethical business with industry  → not screenable from a resume
- ⚪ *preferred* — At MassMutual, we focus on ensuring fair equitable pay, by providing competitive salaries, along with incentiv → not screenable from a resume
- ⚪ *preferred* — At MassMutual, we focus on ensuring fair, equitable pay by providing competitive salaries, along with incentiv → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## SpaceX: Full Stack Software Engineer - Components - Software Tools (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.68×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, React, REST APIs, Redis, Docker / containers, Kubernetes, Linux, Prometheus, Grafana, Observability / monitoring, LLMs, AI agents, MCP, Performance / real-time, Testing, Code review
- Missing: C# / .NET, Angular, Flask, FastAPI, PostgreSQL, Terraform, Operating systems, Hardware test / instrumentation  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Hewlett Packard Enterprise: Cloud Engineer Graduate (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.81 = skills 0.85×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, C++, C, SQL, HTML, React, Node.js, REST APIs, Git, Linux, Observability / monitoring, Networking (TCP/IP, UDP), Security, Testing
- Missing: Angular, NoSQL, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Everfox: Software Engineer I (Other US)

**Workday mock: A** ✅ PASS · basic 5/5 met · preferred 2/3 met · avg match 0.88
- ✅ *basic* — BS Computer Science, Computer Engineer, Information Security or equivalent → any of Security; found Security
- ✅ *basic* — Experience with software development in Linux environments using a variety of programming and scripting langua → any of Python, Java, C++, C, Go, Bash / shell, Linux; found Python, Java, C++, C, Bash / shell, Linux
- ✅ *basic* — Familiarity with TCP/IP networking & related protocols (such as HTTP, SSH, IPSEC, TLS/SSL, etc) → any of Networking (TCP/IP, UDP); found Networking (TCP/IP, UDP)
- ⚪ *basic* — Basic understanding of private and public keys and or certificates → not screenable from a resume
- ✅ *basic* — Experience with version control technologies such as Git → any of Git, Configuration management; found Git
- ✅ *basic* — Red Hat Enterprise, Fedora or Ubuntu Linux operating systems → any of Linux, Operating systems; found Linux
- ⚪ *basic* — If needed the applicant must have the ability to obtain the appropriate work authorizations that may be requir → not screenable from a resume
- ✅ *preferred* — Experience with security design and architecture of Cross Domain solutions (CDS) → needs Security; found Security
- ✅ *preferred* — Experience with AI coding tools such as Claude Code, Codex, Gemini or OpenCode → any of Claude, AI-assisted development; found Claude, AI-assisted development
- ⚪ *preferred* — Experience with network analysis tools such as Wireshark → not screenable from a resume
- ❌ *preferred* — Experience with virtual desktop redisplay technologies such as Azure Virtual Desktop, RDP, Citrix Receiver or  → any of Azure; found none
- ⚪ *preferred* — The actual salary offered may vary within the range based on a candidates' unique experience, locale, and busi → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## Uber: Software Engineer I - AV Labs - Platform (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.93×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, Linux, Data structures & algorithms, Security, Sensors / data acquisition
- Missing: System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## General Motors: Software Engineer, AV Data Collection - Early Career (California)

**Workday mock: A** ✅ PASS · basic 6/6 met · preferred 7/7 met · avg match 1.00
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ✅ *basic* — Recently completed, or currently pursuing, a Bachelor’s, Master’s, or Ph.D. degree in Computer Science, Comput → degree found: B.S.
- ✅ *basic* — Degree must be completed prior to joining GM. → degree found: B.S.
- ✅ *basic* — Strong software fundamentals, including data structures, algorithms, operating systems, computer architecture, → any of Distributed systems, Data structures & algorithms, Operating systems; found Distributed systems, Data structures & algorithms
- ✅ *basic* — Solid coding ability in C++, Python, or both, demonstrated through coursework, internships, research, or subst → any of Python, C++; found Python, C++
- ✅ *basic* — Experience developing in a Linux environment through class projects, labs, internships, research, or personal  → any of Linux; found Linux
- ⚪ *basic* — Ability to debug complex software problems, reason about system behavior, and communicate clearly in a collabo → not screenable from a resume
- ✅ *basic* — Interest in autonomous vehicles, robotics, embedded systems, real-time operating systems, data platforms, arti → any of Operating systems, Performance / real-time, Embedded / firmware, RTOS; found Performance / real-time, Embedded / firmware, RTOS
- ✅ *preferred* — Experience with embedded Linux, QNX, automotive systems, robotics platforms, or edge compute devices. → any of Linux, Embedded / firmware; found Linux, Embedded / firmware
- ✅ *preferred* — Exposure to C++ systems programming, IPC, messaging, networking, serialization, or data pipelines. → any of C++, Networking (TCP/IP, UDP); found C++, Networking (TCP/IP, UDP)
- ✅ *preferred* — Experience with performance-sensitive, real-time, or resource-constrained software. → any of Performance / real-time; found Performance / real-time
- ✅ *preferred* — Familiarity with logging, telemetry, observability, data quality, or data recording systems. → any of Observability / monitoring; found Observability / monitoring
- ✅ *preferred* — Experience with build and test systems such as Bazel, CMake, GitHub Actions, or similar tooling. → any of GitHub Actions; found GitHub Actions
- ✅ *preferred* — Exposure to SQL, cloud storage, backend services, or data processing workflows. → any of SQL; found SQL
- ✅ *preferred* — Prior internship, research, or project experience in autonomous driving, robotics, embedded systems, distribut → any of Distributed systems, Embedded / firmware; found Distributed systems, Embedded / firmware
- ⚪ *preferred* — Sunnyvale, CA → not screenable from a resume
- ⚪ *preferred* — This role is categorized as hybrid. This means the selected candidate is expected to report to a specific loca → not screenable from a resume
- ⚪ *preferred* — Bonus Potential: An incentive pay program offers payouts based on company performance, job level, and individu → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**; **Relocation**

## Machina Cognita Technologies: Junior Software Engineer (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.91 = skills 0.86×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, REST APIs, Docker / containers, Kubernetes, Git, LLMs, Testing
- Missing: Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Machina Cognita Technologies: Junior Machine Learning Engineer (California)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.53 = skills 0.44×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Git, LLMs, Testing
- Missing: PyTorch, TensorFlow, System design, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Dell Technologies: ISG Software Engineer 1 (New Grad 2027) (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 1.00×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: AI agents, Evals, AI-assisted development, Security, Embedded / firmware
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Graduation window**

## Grant PUD: Software Dev Engineer I (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 0.94×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, SQL, MySQL, Security, Testing, Code review
- Missing: Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Pure Storage: Software Engineer, Hyperscale CI and Testfleet Support (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.82 = skills 0.90×0.6 + title 0.40×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, REST APIs, Docker / containers, Kubernetes, CI/CD, AI agents, AI-assisted development, Performance / real-time, Testing, Code review, Embedded / firmware
- Missing: Go, Rust  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Nebo: Entry-Level Full Stack Engineering (or Externship) (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.72 = skills 0.78×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, JavaScript, HTML, CSS, React, Node.js, MySQL, Git, Testing, Code review
- Missing: Ruby, PostgreSQL, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Baba: Software Engineer (New York)

**Greenhouse mock: Good Match** ✅ PASS · match 0.79 = skills 0.66×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, AI agents, Evals, Testing
- Missing: Go, Rust  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**; **Relocation**

## Deluxe: Data Engineer - Associate (Other US)

**Workday mock: A** ✅ PASS · basic 2/2 met · preferred 4/6 met · avg match 0.79
- ✅ *basic* — Bachelor's degree in computer science, engineering, or a related field or HS/GED and 2 years of experience → asks 2+ yrs; resume shows 2.5 yrs total
- ✅ *basic* — 0-2 years of experience in data engineering or a related role. ​ → 0 years accepted
- ✅ *preferred* — Proficiency in at least one programming language (Python, Java, etc.). → any of Python, Java; found Python, Java
- ✅ *preferred* — Experience with SQL and relational databases → needs SQL; found SQL
- ❌ *preferred* — Experience with big data technologies (Hadoop, Spark, Kafka, etc.). → needs Kafka, Spark; found none
- ✅ *preferred* — Experience with data streaming and real-time data processing. → needs Performance / real-time; found Performance / real-time
- ❌ *preferred* — Certification in cloud platforms (AWS, Azure, GCP). Other Qualifications: → needs AWS, GCP, Azure; found AWS
- ⚪ *preferred* — Must be 18 years of age or older Benefits In line with our commitment to employee wellbeing, our total rewards → not screenable from a resume
- ⚪ *preferred* — Healthcare (Medical, Dental, Vision) → not screenable from a resume
- ⚪ *preferred* — Paid Time Off, Volunteer Time Off, and Holidays → not screenable from a resume
- ⚪ *preferred* — Employer-Matched Retirement Plan → not screenable from a resume
- ⚪ *preferred* — Employee Stock Purchase Plan → not screenable from a resume
- ⚪ *preferred* — Short-Term and Long-Term Disability → not screenable from a resume
- ⚪ *preferred* — Infertility Treatment, Adoption and Surrogacy Assistance → not screenable from a resume
- ✅ *preferred* — Tuition Reimbursement These benefits are designed to enhance the health, protect the financial security, and p → any of Security, Testing; found Security, Testing
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## ION Group: Software Developer, 2027 Leadership Development Program (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.83 = skills 1.00×0.6 + title 0.17×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Performance / real-time, Agile
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **Graduation window**

## Apple: Home Energy Software Engineer (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.80×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: C, REST APIs, CI/CD, Data structures & algorithms, Testing
- Missing: Swift  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Quest Diagnostics: LIMS/LIS Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.84 = skills 0.90×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, JavaScript, REST APIs, AWS, CI/CD, Git, Testing, Code review, Agile
- Missing: Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Ford Motor Company: Full Stack Software Engineer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.77 = skills 0.78×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, SQL, React, REST APIs, Docker / containers, Kubernetes, CI/CD, GitHub Actions, Git, Grafana, Observability / monitoring, LLMs, RAG, AI agents, AI-assisted development, Security, Testing, Code review, Agile
- Missing: Angular, Spring, Kafka, GCP, Terraform, JUnit / TestNG  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **Visa sponsorship**; **On-site / in-office days**
