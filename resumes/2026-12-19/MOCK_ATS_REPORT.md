# Mock ATS results: resumes for 2026-12-19

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**24/25 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_Scotiabank.pdf](Justin_Resume_Scotiabank.pdf) | Associate AI Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_GeneralDynamicsInformationTechnology.pdf](Justin_Resume_GeneralDynamicsInformationTechnology.pdf) | AI Software Engineer Associate (Remote) | Greenhouse (no JD text; fell back to Greenhouse mode) | Strong Match | ✅ |
| [Justin_Resume_GeneralDynamicsInformationTechnology.pdf](Justin_Resume_GeneralDynamicsInformationTechnology.pdf) | AI Engineer Associate (Other US) | Greenhouse (no JD text; fell back to Greenhouse mode) | Strong Match | ✅ |
| [Justin_Resume_HedgeSpecialty.pdf](Justin_Resume_HedgeSpecialty.pdf) | Software Engineer, New Grad (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_BostonEngineeringCorporation.pdf](Justin_Resume_BostonEngineeringCorporation.pdf) | Software Engineer, Robotics and Full Stack Development  (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SteerBridge.pdf](Justin_Resume_SteerBridge.pdf) | Junior Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_VASTData.pdf](Justin_Resume_VASTData.pdf) | Software Engineer - vForce VMS (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_VASTData.pdf](Justin_Resume_VASTData.pdf) | Software Engineer - vForce, Control & Platform (RTP) (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_AssetMark.pdf](Justin_Resume_AssetMark.pdf) | Junior Calculations Software Engineer (Other US) | Greenhouse (no JD text; fell back to Greenhouse mode) | Strong Match | ✅ |
| [Justin_Resume_Nintendo.pdf](Justin_Resume_Nintendo.pdf) | Assoc Engineer (NTD) (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Twitch.pdf](Justin_Resume_Twitch.pdf) | Software Engineer I, Product Engineering - Discovery & Recommendations (California) | Greenhouse | Partial Match | ❌ |
| [Justin_Resume_ThomsonReuters.pdf](Justin_Resume_ThomsonReuters.pdf) | Software Engineer (Other US) | Greenhouse (no JD text; fell back to Greenhouse mode) | Strong Match | ✅ |
| [Justin_Resume_Nightwing.pdf](Justin_Resume_Nightwing.pdf) | AI/ML Engineer (Other US) | Greenhouse (no JD text; fell back to Greenhouse mode) | Strong Match | ✅ |
| [Justin_Resume_Q2.pdf](Justin_Resume_Q2.pdf) | Software Engineer (Other US) | Greenhouse (no JD text; fell back to Greenhouse mode) | Strong Match | ✅ |
| [Justin_Resume_BankofNewYorkMellon.pdf](Justin_Resume_BankofNewYorkMellon.pdf) | Associate, Full-Stack Engineer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Benchling.pdf](Justin_Resume_Benchling.pdf) | Software Engineer, Data Platform (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Leidos.pdf](Justin_Resume_Leidos.pdf) | Junior Software Developer (Other US) | Greenhouse (no JD text; fell back to Greenhouse mode) | Strong Match | ✅ |
| [Justin_Resume_JackHenry.pdf](Justin_Resume_JackHenry.pdf) | Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_TriNet.pdf](Justin_Resume_TriNet.pdf) | Associate Front-End Developer (Other US;Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_JCI.pdf](Justin_Resume_JCI.pdf) | NextGen Software Engineer (Other US) | Greenhouse (no JD text; fell back to Greenhouse mode) | Strong Match | ✅ |
| [Justin_Resume_Roblox.pdf](Justin_Resume_Roblox.pdf) | Software Engineer, Continuous Integration (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_CarPartscom.pdf](Justin_Resume_CarPartscom.pdf) | AI Engineer (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_GrafResearch.pdf](Justin_Resume_GrafResearch.pdf) | Desktop EDA Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_BAESystems.pdf](Justin_Resume_BAESystems.pdf) | Junior Developer — AI Harness Development (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Esri.pdf](Justin_Resume_Esri.pdf) | Spatial Data Engineer I (California) | Greenhouse | Strong Match | ✅ |

## Scotiabank: Associate AI Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 0.88×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Data structures & algorithms, LLMs, RAG, AI agents, MCP, LangGraph, SQL, REST APIs, Git, Vector DB, Evals, Observability / monitoring, Prompt engineering
- Missing: LangChain, Embeddings  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## General Dynamics Information Technology: AI Software Engineer Associate (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 1.00 = skills 1.00×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, JavaScript, TypeScript, Node.js, SQL, REST APIs, Concurrency / multithreading, Distributed systems, Security
- Missing: -  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## General Dynamics Information Technology: AI Engineer Associate (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.83 = skills 0.71×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, PyTorch, AWS, GCP, Code review
- Missing: TensorFlow, Azure  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Hedge Specialty: Software Engineer, New Grad (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 1.00 = skills 1.00×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: AI agents, Testing
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Boston Engineering Corporation: Software Engineer, Robotics and Full Stack Development  (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.86×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: C, C++, Python, JavaScript, TypeScript, React, REST APIs, AWS, Docker / containers, Linux, CI/CD, Embedded / firmware
- Missing: Angular, Azure  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## SteerBridge: Junior Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 0.83×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, JavaScript, React, Node.js, REST APIs, Docker / containers, CI/CD, Git, Security, Code review, Agile
- Missing: PostgreSQL, MongoDB, Testing  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## VAST Data: Software Engineer - vForce VMS (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.75 = skills 0.75×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, REST APIs, Data structures & algorithms, Linux, Networking (TCP/IP, UDP), Docker / containers, Concurrency / multithreading, Performance / real-time, AI-assisted development
- Missing: Django, FastAPI, Flask  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## VAST Data: Software Engineer - vForce, Control & Platform (RTP) (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.79 = skills 0.86×0.6 + title 0.40×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: C, C++, Networking (TCP/IP, UDP), Distributed systems, Linux, Performance / real-time
- Missing: Operating systems  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## AssetMark: Junior Calculations Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 1.00×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Java, SQL, REST APIs, Testing, Code review
- Missing: -  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Nintendo: Assoc Engineer (NTD) (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.80×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: C, C++, Testing, Debugging / failure diagnosis
- Missing: C# / .NET  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Twitch: Software Engineer I, Product Engineering - Discovery & Recommendations (California)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.59 = skills 0.48×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, React, AWS, Observability / monitoring, Distributed systems, Data structures & algorithms, Performance / real-time, Testing, Code review
- Missing: Go, GraphQL, DynamoDB, Kafka, Spark, Flink, Airflow, Elasticsearch, Terraform, Embeddings, Inference / serving, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Thomson Reuters: Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.91 = skills 0.85×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, PostgreSQL, TypeScript, React, AWS, GCP, LLMs, RAG, AI agents, CI/CD, SQL
- Missing: FastAPI, Azure  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Nightwing: AI/ML Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 1.00 = skills 1.00×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, AWS, LLMs, AI agents, Git, CI/CD, Docker / containers, Kubernetes, REST APIs
- Missing: -  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Q2: Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 0.88×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, JavaScript, CSS, React, Linux, Agile
- Missing: Angular  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Bank of New York Mellon: Associate, Full-Stack Engineer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.75 = skills 0.80×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Java, HTML, Node.js, CSS, JavaScript, Docker / containers, Testing, Code review
- Missing: C# / .NET, Angular  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Benchling: Software Engineer, Data Platform (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Observability / monitoring, AI agents, Performance / real-time, Testing
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Leidos: Junior Software Developer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.81 = skills 0.86×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Java, Python, JavaScript, HTML, CSS, React, Node.js, REST APIs, Linux, PostgreSQL, MySQL, CI/CD
- Missing: Spring, NoSQL  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Jack Henry: Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 1.00 = skills 1.00×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Testing, Code review
- Missing: -  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## TriNet: Associate Front-End Developer (Other US;Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.80 = skills 1.00×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, JavaScript, HTML, CSS
- Missing: -  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## JCI: NextGen Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 1.00×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: AI-assisted development
- Missing: -  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Roblox: Software Engineer, Continuous Integration (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.72 = skills 0.70×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Distributed systems, Kubernetes, Grafana, Prometheus, GitHub Actions, CI/CD
- Missing: Go, Rust, Terraform  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## CarParts.com: AI Engineer (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.73 = skills 0.56×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, PyTorch, SQL, AWS, GCP
- Missing: TensorFlow, NoSQL, Spark, Azure  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Graf Research: Desktop EDA Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.80 = skills 0.83×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: C, C++, Linux, Testing, Data structures & algorithms
- Missing: Rust  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## BAE Systems: Junior Developer — AI Harness Development (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.85×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, JavaScript, TypeScript, Java, C++, Docker / containers, Kubernetes, CI/CD, LLMs, AI agents, Distributed systems
- Missing: Rust, Terraform  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Esri: Spatial Data Engineer I (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 1.00×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, Agile
- Missing: -  (keyword list only)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
