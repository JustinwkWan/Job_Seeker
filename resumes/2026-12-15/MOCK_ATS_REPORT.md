# Mock ATS results: resumes for 2026-12-15

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**18/20 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_GitHub.pdf](Justin_Resume_GitHub.pdf) | Software Engineer I, Managed Identity (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_GitHub.pdf](Justin_Resume_GitHub.pdf) | Software Engineer II, Copilot Models Inference (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Provectus.pdf](Justin_Resume_Provectus.pdf) | Junior AI Engineer (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Capgemini.pdf](Justin_Resume_Capgemini.pdf) | Junior AI-Native Software Engineer (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Ground Network Systems (Starlink) (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_NorthropGrumman.pdf](Justin_Resume_NorthropGrumman.pdf) | 2027 Associate Software Systems Engineer - Engineering Knowledge Systems (Other US) | Workday | A | ✅ |
| [Justin_Resume_LaunchDarkly.pdf](Justin_Resume_LaunchDarkly.pdf) | Demo Engineer (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Sparksoft.pdf](Justin_Resume_Sparksoft.pdf) | Forward Deployed Engineer, Applied AI (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Google.pdf](Justin_Resume_Google.pdf) | Research Engineer - Polaris (Google DeepMind) (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Ryan.pdf](Justin_Resume_Ryan.pdf) | Full Stack AI Engineer - May 2027 Grads (Other US) | Workday | C | ❌ |
| [Justin_Resume_SchweitzerEngineeringLaboratoriesSEL.pdf](Justin_Resume_SchweitzerEngineeringLaboratoriesSEL.pdf) | Associate Software Engineer - AI/ML (Other US) | Workday | A | ✅ |
| [Justin_Resume_RadicalHealth.pdf](Justin_Resume_RadicalHealth.pdf) | Member of Technical Staff - SWE (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Commure.pdf](Justin_Resume_Commure.pdf) | Forward Deployed Engineer (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Leidos.pdf](Justin_Resume_Leidos.pdf) | Software Developer (Other US) | Workday | A | ✅ |
| [Justin_Resume_Procore.pdf](Justin_Resume_Procore.pdf) | Software Engineer - UIAM Permissions (Other US) | Workday | C | ❌ |
| [Justin_Resume_Supermicro.pdf](Justin_Resume_Supermicro.pdf) | Software Engineer (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Salesforce.pdf](Justin_Resume_Salesforce.pdf) | Software Engineering, (MTS) Identity Access Management (Mulesoft) (Seattle) | Workday | A | ✅ |
| [Justin_Resume_WolverineTrading.pdf](Justin_Resume_WolverineTrading.pdf) | Entry Level C++ Software Engineer (December 2026 Graduates) (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_ElevenLabs.pdf](Justin_Resume_ElevenLabs.pdf) | Engineering - Internal AI Transformation (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Ramp.pdf](Justin_Resume_Ramp.pdf) | Software Engineer, Backend, Billing (New York) | Greenhouse | Good Match | ✅ |

## GitHub: Software Engineer I, Managed Identity (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.75 = skills 0.75×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, C++, C, REST APIs, CI/CD, AI agents, AI-assisted development, Security, Testing, Code review
- Missing: C# / .NET, Go, Rust, Ruby  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## GitHub: Software Engineer II, Copilot Models Inference (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.70 = skills 0.71×0.6 + title 0.40×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, C++, C, REST APIs, Docker / containers, Kubernetes, Observability / monitoring, LLMs, AI agents, AI-assisted development, Testing, Code review
- Missing: C# / .NET, Go, Rust, Ruby, NoSQL, Inference / serving  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Provectus: Junior AI Engineer (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 1.00 = skills 1.00×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, SQL, REST APIs, AWS, Git, LLMs, AI agents, MCP, Evals, Claude, AI-assisted development, Testing
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Capgemini: Junior AI-Native Software Engineer (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.88×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, JavaScript, HTML, CSS, React, REST APIs, Docker / containers, CI/CD, Git, LLMs, RAG, AI agents, Vector DB, Claude, AI-assisted development, Security, Testing, Agile, Debugging / failure diagnosis
- Missing: Angular, Spring, Embeddings  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **Relocation**

## SpaceX: Software Engineer, Ground Network Systems (Starlink) (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.73 = skills 0.75×0.6 + title 0.40×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, Docker / containers, CI/CD, Linux, Observability / monitoring, Distributed systems, Concurrency / multithreading, Networking (TCP/IP, UDP), Performance / real-time, Testing, Code review
- Missing: C# / .NET, Go, Fine-tuning, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Northrop Grumman: 2027 Associate Software Systems Engineer - Engineering Knowledge Systems (Other US)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 1/1 met · avg match 1.00
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ✅ *basic* — RELOCATION ASSISTANCE: Relocation assistance may be available CLEARANCE REQUIRED FOR START: No CLEARANCE TYPE: → any of Python, C++, SQL, Flask, FastAPI, REST APIs, PostgreSQL, AWS, GCP, Azure, Docker / containers, Git, LLMs, RAG, AI agents, LangGraph, MCP, Vector DB, Embeddings, Evals, OpenAI API, Testing; found Python, C++, SQL, REST APIs, PostgreSQL, AWS, GCP, Docker / containers, Git, LLMs, RAG, AI agents, LangGraph, MCP, Vector DB, Evals, Testing
- ✅ *preferred* — RELOCATION ASSISTANCE: Relocation assistance may be available CLEARANCE REQUIRED FOR START: No CLEARANCE TYPE: → any of Python, C++, SQL, Flask, FastAPI, REST APIs, PostgreSQL, AWS, GCP, Azure, Docker / containers, Git, LLMs, RAG, AI agents, LangGraph, MCP, Vector DB, Embeddings, Evals, OpenAI API, Testing; found Python, C++, SQL, REST APIs, PostgreSQL, AWS, GCP, Docker / containers, Git, LLMs, RAG, AI agents, LangGraph, MCP, Vector DB, Evals, Testing
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**; **Relocation**

## LaunchDarkly: Demo Engineer (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, React, Node.js, REST APIs, AWS, CI/CD, Git, Observability / monitoring, LLMs, AI agents, Claude, AI-assisted development, Testing
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Sparksoft: Forward Deployed Engineer, Applied AI (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.88×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, SQL, React, REST APIs, PostgreSQL, AWS, CI/CD, Observability / monitoring, RAG, AI agents, MCP, Claude, AI-assisted development, Security, Testing, Debugging / failure diagnosis
- Missing: Terraform, Embedded / firmware  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Google: Research Engineer - Polaris (Google DeepMind) (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 1.00×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: GCP, LLMs, AI agents, Evals, AI-assisted development, Networking (TCP/IP, UDP), Testing, Embedded / firmware
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Ryan: Full Stack AI Engineer - May 2027 Grads (Other US)

**Workday mock: C** ❌ FAIL · basic 11/13 met · preferred 0/0 met · avg match 0.83
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ❌ *basic* — The Full Stack AI Engineer is an entry-level role designed for recent graduates with a strong foundation in so → no graduation date on resume -> can't be verified
- ❌ *basic* — Contributes to the end-to-end delivery of AI-powered, full-stack software solutions, including discovery, scop → needs System design; found none
- ✅ *basic* — Builds and deploys full-stack applications with generative AI engineered into the software, such as LLM-based  → any of LLMs, AI agents; found LLMs, AI agents
- ✅ *basic* — Makes extensive use of AI-assisted coding and engineering workflows to deliver scalable, performant software. → needs AI-assisted development; found AI-assisted development
- ✅ *basic* — Exposure to, or strong interest in, integrating generative AI including large language models and agent framew → any of LLMs, AI agents; found LLMs, AI agents
- ✅ *basic* — Familiarity with, or demonstrated interest in, building agent-based solutions using frontier language models. → any of AI agents; found AI agents
- ✅ *basic* — Proficiency in at least one general-purpose programming language, such as Python or TypeScript/JavaScript. → any of Python, TypeScript, JavaScript; found Python, TypeScript, JavaScript
- ✅ *basic* — Demonstrated experience building a full-stack application end to end—for example, a component-based front end  → any of Python, TypeScript, React, Node.js, FastAPI, REST APIs; found Python, TypeScript, React, Node.js, REST APIs
- ✅ *basic* — A solid grasp of engineering fundamentals: HTTP/REST APIs, data modeling and databases, version control (Git), → needs REST APIs, Git, Testing, Debugging / failure diagnosis, Configuration management; found REST APIs, Git, Testing, Debugging / failure diagnosis
- ✅ *basic* — Conceptual familiarity with system architecture and cloud platforms (e.g., AWS, Azure, or GCP), and a general  → any of AWS, GCP, Azure, System design; found AWS, GCP
- ✅ *basic* — Experience integrating, or a strong interest in integrating, generative AI into applications, including large  → any of LLMs, AI agents, LangChain, LangGraph, Vector DB; found LLMs, AI agents, LangGraph, Vector DB
- ✅ *basic* — Familiarity with AI-assisted (“agentic”) coding tools such as Claude Code or Codex. → any of AI agents, Claude, AI-assisted development; found AI agents, Claude, AI-assisted development
- ✅ *basic* — Our high-performance, people-first culture is supported by the acclaimed myRyan work environment. You’ll have  → needs Performance / real-time; found Performance / real-time
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**; **Graduation window**

## Schweitzer Engineering Laboratories (SEL): Associate Software Engineer - AI/ML (Other US)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 1/1 met · avg match 1.00
- ✅ *basic* — Schweitzer Engineering Laboratories (SEL) seeks a professional, innovative and detailed individual for our Ass → any of Python, Java, C++, C# / .NET, SQL, REST APIs, PostgreSQL, MongoDB, Docker / containers, Git, Linux, Fine-tuning, Operating systems, Testing; found Python, Java, C++, SQL, REST APIs, PostgreSQL, Docker / containers, Git, Linux, Testing
- ✅ *preferred* — Schweitzer Engineering Laboratories (SEL) seeks a professional, innovative and detailed individual for our Ass → any of Python, Java, C++, C# / .NET, SQL, REST APIs, PostgreSQL, MongoDB, Docker / containers, Git, Linux, Fine-tuning, Operating systems, Testing; found Python, Java, C++, SQL, REST APIs, PostgreSQL, Docker / containers, Git, Linux, Testing
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Radical Health: Member of Technical Staff - SWE (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.80 = skills 1.00×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, React
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Relocation**

## Commure: Forward Deployed Engineer (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.75 = skills 0.80×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, JavaScript, SQL, React, AI agents, Security
- Missing: Operating systems, System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Leidos: Software Developer (Other US)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 6/8 met · avg match 0.83
- ✅ *basic* — Bachelor’s degree in computer science or a related field with 0+ years of experience. → 0 years accepted
- ⚪ *basic* — Experience with common development tools and IDEs (Eclipse, VS Code, etc) → not screenable from a resume
- ❌ *preferred* — Knowledge of version control systems (Git/Gitlab is preferred) → needs Git, Configuration management; found Git
- ✅ *preferred* — Knowledge of AI-assisted software development tools and workflows (i.e. Claude Code, Codex, etc.) → needs Claude, AI-assisted development; found Claude, AI-assisted development
- ✅ *preferred* — Knowledge of unit testing tools such as Junit and Mockito → any of Testing, JUnit / TestNG; found Testing
- ⚪ *preferred* — Ability to obtain SF-85 → not screenable from a resume
- ✅ *preferred* — Knowledge of or experience working within the Agile/SAFe framework → any of Agile; found Agile
- ✅ *preferred* — Knowledge of or experience with Python programming language → any of Python; found Python
- ✅ *preferred* — Knowledge of or experience with RESTful API, JSON, XML, XSD → any of REST APIs; found REST APIs
- ❌ *preferred* — Knowledge of or experience with Spring Framework → any of Spring; found none
- ✅ *preferred* — Experience with Web development and commonly used front-end tools and languages (HTML, CSS, JavaScript, React, → needs JavaScript, HTML, CSS, React; found JavaScript, HTML, CSS, React
- ⚪ *preferred* — If you're looking for comfort, keep scrolling. At Leidos, we outthink, outbuild, and outpace the status quo —  → not screenable from a resume
- ⚪ *preferred* — December 14, 2026 → not screenable from a resume
- ⚪ *preferred* — For U.S. Positions: While subject to change based on business needs, Leidos reasonably anticipates that this j → not screenable from a resume
- ⚪ *preferred* — Pay Range $59,600.00 - $108,100.00 → not screenable from a resume
- ⚪ *preferred* — The Leidos pay range for this job level is a general guideline only and not a guarantee of compensation or sal → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Procore: Software Engineer - UIAM Permissions (Other US)

**Workday mock: C** ❌ FAIL · basic 8/10 met · preferred 0/0 met · avg match 0.82
- ✅ *basic* — 0–2 years of professional software engineering experience, including internships, co-ops, or substantial softw → 0 years accepted
- ✅ *basic* — Working knowledge of at least one backend programming language (such as Ruby, Java, TypeScript, Go, or Python) → any of Python, Java, TypeScript, Go, Ruby; found Python, Java, TypeScript
- ✅ *basic* — Familiarity with relational databases and SQL, including an understanding of how data modeling and query desig → needs SQL; found SQL
- ✅ *basic* — Solid grasp of core software engineering fundamentals, including version control (Git), automated testing, and → needs REST APIs, Git, Testing, Configuration management; found REST APIs, Git, Testing
- ❌ *basic* — Demonstrated analytical troubleshooting skills and an interest in understanding distributed system behavior, f → needs Observability / monitoring, Distributed systems; found Observability / monitoring
- ⚪ *basic* — Clear written and verbal communication skills, with a collaborative approach to working with teammates and cro → not screenable from a resume
- ✅ *basic* — Bachelor’s degree in Computer Science, a related technical field, or equivalent practical experience. → degree found: B.S.
- ✅ *basic* — Entry-level Backend Software Engineer or Full-Stack Developer with API and relational database experience → any of REST APIs; found REST APIs
- ❌ *basic* — Software Engineering New Grad or Coding Bootcamp Graduate with substantial production or open-source backend p → no graduation date on resume -> can't be verified
- ✅ *basic* — Software Developer Intern or Co-op with experience in microservices, automated testing, or CI/CD workflows → any of CI/CD, Testing; found CI/CD, Testing
- ✅ *basic* — Junior Systems or Security Engineer with an interest in Identity and Access Management (IAM) and authorization → any of Security; found Security
- ⚪ *basic* — Discover our recruiting process and interview tips from our talent acquisition team on our #LifeAtProcore blog → not screenable from a resume
- ⚪ *basic* — 96,000.00 - 132,000.00 USD Annual → not screenable from a resume
- ⚪ *basic* — Procore will consider for employment all qualified applicants, including those with arrest or conviction recor → not screenable from a resume
- ⚪ *basic* — A criminal history may have a direct, adverse, and negative relationship on the following job duties, potentia → not screenable from a resume
- ⚪ *preferred* — This role may also be eligible for Equity Compensation and/or Bonus Incentive Compensation. Procore is committ → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **On-site / in-office days**

## Supermicro: Software Engineer (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.94 = skills 0.90×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, JavaScript, Docker / containers, CI/CD, GitHub Actions, LLMs, Data structures & algorithms, Networking (TCP/IP, UDP), Testing, Embedded / firmware
- Missing: Fine-tuning  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Salesforce: Software Engineering, (MTS) Identity Access Management (Mulesoft) (Seattle)

**Workday mock: A** ✅ PASS · basic 6/6 met · preferred 3/3 met · avg match 1.00
- ✅ *basic* — 2+ years of software engineering experience building production backend or web services (internships and co-op → asks 2+ yrs; resume shows 2.5 yrs total
- ⚪ *basic* — Proficiency in at least one modern programming language, with the ability to ramp up quickly in new ones. → not screenable from a resume
- ✅ *basic* — Solid computer science fundamentals: data structures, algorithms and concurrency basics. → needs Concurrency / multithreading, Data structures & algorithms; found Concurrency / multithreading, Data structures & algorithms
- ⚪ *basic* — Working knowledge of OAuth 2.x, OpenID Connect and JWT, including the ability to read the specs, wire up a cli → not screenable from a resume
- ✅ *basic* — Experience building and consuming REST APIs, with attention to backward compatibility. → needs REST APIs; found REST APIs
- ✅ *basic* — Familiarity with the testing pyramid: unit, integration and functional tests. → needs Testing; found Testing
- ⚪ *basic* — Comfort operating a production service, reading logs, dashboards and metrics, and responding to alerts with gu → not screenable from a resume
- ⚪ *basic* — Experience with relational databases and caching. → not screenable from a resume
- ✅ *basic* — Clear communication in writing and in conversation, and comfort asking questions and giving and receiving code → needs Code review; found Code review
- ⚪ *basic* — Ability to collaborate effectively across time zones and functions. → not screenable from a resume
- ⚪ *basic* — Commitment to championing diversity and inclusion. → not screenable from a resume
- ✅ *basic* — A related technical degree or equivalent experience. → degree found: B.S.
- ⚪ *preferred* — Experience with identity protocols and concepts such as SAML 2.0, SCIM, MFA, PKCE, token exchange, federation, → not screenable from a resume
- ⚪ *preferred* — Experience with authorization models: RBAC, permission systems or multi-tenant isolation. → not screenable from a resume
- ✅ *preferred* — Working-level understanding of distributed systems: caching, rate limiting, replication and consistency trade- → needs Distributed systems; found Distributed systems
- ✅ *preferred* — Experience with cloud and infrastructure tools such as AWS, Docker, Kubernetes, Helm, CI/CD pipelines and feat → any of AWS, Docker / containers, Kubernetes, CI/CD; found AWS, Docker / containers, Kubernetes, CI/CD
- ⚪ *preferred* — Experience in regulated environments (FedRAMP or GovCloud) or with compliance frameworks such as NIST or ISO 2 → not screenable from a resume
- ✅ *preferred* — When you join Salesforce, you’ll be limitless in all areas of your life. Our benefits and resources support yo → needs AI agents; found AI agents
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Wolverine Trading: Entry Level C++ Software Engineer (December 2026 Graduates) (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 1.00×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: C++, Observability / monitoring, Concurrency / multithreading, Data structures & algorithms, Performance / real-time, Testing
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**; **Graduation window**

## ElevenLabs: Engineering - Internal AI Transformation (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.92×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, REST APIs, GCP, Docker / containers, Kubernetes, Observability / monitoring, LLMs, RAG, AI agents, Prompt engineering, Claude, Security, Testing, Embedded / firmware
- Missing: System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Ramp: Software Engineer, Backend, Billing (New York)

**Greenhouse mock: Good Match** ✅ PASS · match 0.70 = skills 0.67×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: REST APIs, Embedded / firmware
- Missing: System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**; **Relocation**
