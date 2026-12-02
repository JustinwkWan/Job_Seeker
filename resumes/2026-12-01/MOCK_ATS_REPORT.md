# Mock ATS results: resumes for 2026-12-01

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**15/18 pass.**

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
| [Justin_Resume_ComcastFreeWheel.pdf](Justin_Resume_ComcastFreeWheel.pdf) | Machine Learning Engineer 1 (New York) | Workday | C | ❌ |
| [Justin_Resume_Veradigm.pdf](Justin_Resume_Veradigm.pdf) | Associate Software Engineer (Other US) | Workday | A | ✅ |
| [Justin_Resume_HP.pdf](Justin_Resume_HP.pdf) | Software Engineer, Device Experience - HP IQ (California) | Workday | A | ✅ |
| [Justin_Resume_Apple.pdf](Justin_Resume_Apple.pdf) | Systems Software Engineer (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_MeyerDistributing.pdf](Justin_Resume_MeyerDistributing.pdf) | Junior Full Stack Developer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_HomeDepot.pdf](Justin_Resume_HomeDepot.pdf) | Software Engineer II - ML & AI (Remote) | Workday | A | ✅ |
| [Justin_Resume_NorthropGrumman.pdf](Justin_Resume_NorthropGrumman.pdf) | 2027 Software Engineer Dulles VA (Other US) | Workday | C | ❌ |
| [Justin_Resume_Cloudflare.pdf](Justin_Resume_Cloudflare.pdf) | Community Engineer, AI & Developer Experience (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Raytheon.pdf](Justin_Resume_Raytheon.pdf) | Software Engineer I - Onsite (Other US) | Workday | A | ✅ |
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

## Comcast (FreeWheel): Machine Learning Engineer 1 (New York)

**Workday mock: C** ❌ FAIL · basic 10/12 met · preferred 6/7 met · avg match 0.86
- ✅ *basic* — FreeWheel, a Comcast company, provides comprehensive ad platforms for publishers, advertisers, and media buyer → needs Python; found Python
- ✅ *basic* — Design, develop, and maintain Optimization and Machine Learning applications for FreeWheel Buyer Cloud, develo → needs Python, AWS, Docker / containers, Kubernetes, Git; found Python, AWS, Docker / containers, Kubernetes, Git
- ❌ *basic* — Work with relational databases, write SQL queries, and leverage Snowflake, Databricks, and big data tools to s → needs SQL, Snowflake; found SQL
- ✅ *basic* — Design and deploy infrastructure using IaC principles and Terraform, while building and managing CI/CD pipelin → needs Terraform, CI/CD, Prometheus, Grafana, Observability / monitoring; found CI/CD, Prometheus, Grafana, Observability / monitoring
- ✅ *basic* — Python Programming : Proficiency in Python for software development, data processing, and machine learning app → needs Python; found Python
- ✅ *basic* — Algorithms & Data Structures : Strong understanding of algorithms, data structures, and computational problem- → needs Data structures & algorithms; found Data structures & algorithms
- ✅ *basic* — SQL and relational database querying. → needs SQL; found SQL
- ✅ *basic* — Big Data technologies and distributed computing. → needs Distributed systems; found Distributed systems
- ✅ *basic* — Kubernetes and container orchestration. → needs Docker / containers, Kubernetes; found Docker / containers, Kubernetes
- ✅ *basic* — Machine learning algorithms and model development. → needs Data structures & algorithms; found Data structures & algorithms
- ❌ *basic* — Apache Spark for large-scale data processing. → needs Spark; found none
- ✅ *basic* — Algorithms, Collaboration, Python (Programming Language) → needs Python, Data structures & algorithms; found Python, Data structures & algorithms
- ✅ *preferred* — SQL and relational database querying. → needs SQL; found SQL
- ✅ *preferred* — Big Data technologies and distributed computing. → needs Distributed systems; found Distributed systems
- ✅ *preferred* — Kubernetes and container orchestration. → needs Docker / containers, Kubernetes; found Docker / containers, Kubernetes
- ✅ *preferred* — Machine learning algorithms and model development. → needs Data structures & algorithms; found Data structures & algorithms
- ❌ *preferred* — Apache Spark for large-scale data processing. → needs Spark; found none
- ⚪ *preferred* — Data science, statistics, and analytical techniques. → not screenable from a resume
- ⚪ *preferred* — Understand our Operating Principles; make them the guidelines for how you do your job. → not screenable from a resume
- ⚪ *preferred* — Own the customer experience think and act in ways that put our customers first, give them seamless digital opt → not screenable from a resume
- ⚪ *preferred* — Know your stuff be enthusiastic learners, users and advocates of our game-changing technology, products and se → not screenable from a resume
- ⚪ *preferred* — Win as a team make big things happen by working together and being open to new ideas. → not screenable from a resume
- ⚪ *preferred* — Be an active part of the Net Promoter System a way of working that brings more employee and customer feedback  → not screenable from a resume
- ⚪ *preferred* — Drive results and growth. → not screenable from a resume
- ⚪ *preferred* — Support a culture of inclusion in how you work and lead. → not screenable from a resume
- ⚪ *preferred* — Do what's right for each other, our customers, investors and our communities. → not screenable from a resume
- ⚪ *preferred* — Disclaimer: This information has been designed to indicate the general nature and level of work performed by e → not screenable from a resume
- ✅ *preferred* — Algorithms, Collaboration, Python (Programming Language) → needs Python, Data structures & algorithms; found Python, Data structures & algorithms
- ⚪ *preferred* — Base pay is one part of the Total Rewards that Comcast provides to compensate and recognize employees for thei → not screenable from a resume
- ✅ *preferred* — While possessing the stated degree is preferred, Comcast also may consider applicants who hold some combinatio → degree found: B.S.
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Veradigm: Associate Software Engineer (Other US)

**Workday mock: A** ✅ PASS · basic 5/5 met · preferred 4/5 met · avg match 0.95
- ✅ *basic* — Education: Bachelor’s Degree or equivalent Technical / Business experience → degree found: B.S.
- ⚪ *basic* — Work Experience: 0-2 years → not screenable from a resume
- ✅ *basic* — Working knowledge of at least one programming or scripting language (for example C#/.NET, Python, TypeScript/N → any of Python, Java, TypeScript, C# / .NET, Node.js; found Python, Java, TypeScript, Node.js
- ✅ *basic* — Understanding of core computer science concepts: data structures, algorithms, object-oriented design and basic → needs Data structures & algorithms; found Data structures & algorithms
- ✅ *basic* — Familiarity with source control (Git) and pull-request-based code review → needs Git, Code review; found Git, Code review
- ✅ *basic* — Ability to write clear unit tests and read existing code to find and fix defects → needs Testing; found Testing
- ⚪ *basic* — Clear written and verbal communication, and willingness to ask questions and take feedback → not screenable from a resume
- ✅ *preferred* — Exposure to AWS or another cloud platform, especially serverless and managed services such as Lambda, ECS, SQS → any of DynamoDB, AWS; found AWS
- ✅ *preferred* — Familiarity with REST APIs, JSON, and common authentication methods such as OAuth 2.0 → any of REST APIs; found REST APIs
- ❌ *preferred* — Exposure to Infrastructure as Code (Terraform) and CI/CD pipelines → needs Terraform, CI/CD; found CI/CD
- ✅ *preferred* — Basic SQL; exposure to a data warehouse is a plus → needs SQL; found SQL
- ⚪ *preferred* — Awareness of event-driven and messaging patterns such as queues, retries and idempotency → not screenable from a resume
- ⚪ *preferred* — Interest in or exposure to healthcare data and standards (HIPAA, PHI, HL7/FHIR, clinical documents) → not screenable from a resume
- ✅ *preferred* — Basic security awareness: encryption in transit and at rest, least-privilege IAM, and secrets management → needs Security; found Security
- ⚪ *preferred* — Compensation for this job is subject to market conditions, geographic considerations, the candidate’s unique s → not screenable from a resume
- ⚪ *preferred* — Veradigm believes in empowering our associates with the tools and flexibility to bring the best version of the → not screenable from a resume
- ⚪ *preferred* — Take a look at our Culture , Benefits , Early Talent Program , and Additional Openings . → not screenable from a resume
- ⚪ *preferred* — Visa Sponsorship is not offered for this position. → not screenable from a resume
- ⚪ *preferred* — At Veradigm, our greatest strength comes from bringing together talented people with diverse perspectives to s → not screenable from a resume
- ⚪ *preferred* — Veradigm’s policy is to provide equal employment opportunity and affirmative action in all of its employment p → not screenable from a resume
- ⚪ *preferred* — From a "VEVRAA Federal Contractor" We request Priority Referral of Protected Veterans → not screenable from a resume
- ⚪ *preferred* — This is an official Veradigm Job posting. To avoid identity theft, please only consider applying to jobs poste → not screenable from a resume
- ⚪ *preferred* — Thank you for reviewing this Veradigm opportunity. Does this look like a great match for your skill set? If so → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **Visa sponsorship**; **On-site / in-office days**

## HP: Software Engineer, Device Experience - HP IQ (California)

**Workday mock: A** ✅ PASS · basic 2/2 met · preferred 0/0 met · avg match 1.00
- ✅ *basic* — Bachelors or Masters Degree in Computer Science or related technical field → degree found: B.S.
- ✅ *basic* — Strong programming skills in one more languages such as Java or C++ → any of Java, C++; found Java, C++
- ⚪ *preferred* — Strong communication skills and highly collaborative → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Relocation**

## Apple: Systems Software Engineer (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.72 = skills 0.64×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, Bash / shell, Linux, Embedded / firmware, Device communication (serial/BLE/I2C)
- Missing: Swift, Operating systems, System design, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Meyer Distributing: Junior Full Stack Developer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.70 = skills 0.84×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Java, JavaScript, C++, SQL, HTML, CSS, React, REST APIs, Git, Testing, Code review
- Missing: C# / .NET, Angular  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Home Depot: Software Engineer II - ML & AI (Remote)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 10/15 met · avg match 0.75
- ⚪ *basic* — No travel required. → not screenable from a resume
- ⚪ *basic* — Most of the time is spent sitting in a comfortable position and there is frequent opportunity to move about. O → not screenable from a resume
- ⚪ *basic* — Located in a comfortable indoor area. Any unpleasant conditions would be infrequent and not objectionable. → not screenable from a resume
- ⚪ *basic* — Must be eighteen years of age or older. → not screenable from a resume
- ⚪ *basic* — Must be legally permitted to work in the United States. → not screenable from a resume
- ✅ *basic* — The knowledge, skills and abilities typically acquired through the completion of a bachelor's degree program o → degree found: B.S.
- ⚪ *preferred* — 1–3 years of relevant software development or engineering experience. → not screenable from a resume
- ✅ *preferred* — Experience programming in Python and at least one object-oriented programming language (Java preferred). → any of Python, Java; found Python, Java
- ✅ *preferred* — Experience developing, integrating, or supporting AI/ML solutions , including machine learning models, generat → any of LLMs; found LLMs
- ❌ *preferred* — Experience using AI development frameworks and tools such as PyTorch, TensorFlow, Scikit-learn, LangChain, Ope → any of Azure, LangChain, PyTorch, TensorFlow, OpenAI API; found none
- ✅ *preferred* — Experience writing and optimizing SQL queries against relational databases. → needs SQL; found SQL
- ❌ *preferred* — Experience with relational and NoSQL database technologies . → needs NoSQL; found none
- ❌ *preferred* — Experience with source code management and version control systems (Git preferred). → needs Git, Configuration management; found Git
- ✅ *preferred* — Experience with front-end technologies such as HTML, CSS, JavaScript, and TypeScript frameworks . → any of TypeScript, JavaScript, HTML, CSS; found TypeScript, JavaScript, HTML, CSS
- ✅ *preferred* — Experience with cloud computing platforms and cloud-native application development (Azure, AWS, or GCP). → any of AWS, GCP, Azure; found AWS
- ✅ *preferred* — Experience with CI/CD pipelines , DevOps practices, and automated deployment tools. → needs CI/CD; found CI/CD
- ✅ *preferred* — Experience building and supporting microservice-based architectures and APIs. → needs REST APIs; found REST APIs
- ❌ *preferred* — Experience with modern debugging, monitoring, and root cause analysis techniques. → needs Observability / monitoring, Debugging / failure diagnosis; found Observability / monitoring
- ❌ *preferred* — Exposure to AI model evaluation, prompt engineering, model tuning, or MLOps practices . → any of Prompt engineering; found none
- ✅ *preferred* — Exposure to security frameworks for user and service authentication and authorization. → needs Security; found Security
- ✅ *preferred* — Experience creating and executing unit, functional, integration, performance, and automated tests . → needs Testing; found Testing
- ✅ *preferred* — Understanding of software engineering best practices, including code reviews, testing, documentation, and agil → needs Testing, Code review, Agile; found Testing, Code review, Agile
- ⚪ *preferred* — For California, Colorado, Connecticut, Rhode Island, Nevada, New York City, Ithaca (NY), Westchester County (N → not screenable from a resume
- ⚪ *preferred* — The pay range for this position is between $90,000.00 - $170,000.00 → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Northrop Grumman: 2027 Software Engineer Dulles VA (Other US)

**Workday mock: C** ❌ FAIL · basic 5/6 met · preferred 0/0 met · avg match 0.92
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ✅ *basic* — This requisition may be filled at either a level 1 or a level 2.  Basic qualifications for a Software Engineer → degree found: B.S.
- ⚪ *basic* — A candidate must meet ALL of the below criteria. The candidate must: → not screenable from a resume
- ✅ *basic* — Be completing or has completed their degree (Bachelor’s and/or Master’s) from an accredited institution → degree found: B.S.
- ✅ *basic* — Be majoring in or having majored in a STEM (Science, Technology, Engineering or Math) degree → degree found: B.S.
- ✅ *basic* — Be able to obtain a U.S. Government security clearance (U.S. citizenship is a pre-requisite) → needs Security; found Security
- ✅ *basic* — Some experience with at least one of the following programming languages: Python, C/C++ → any of Python, C++, C; found Python, C++, C
- ⚪ *basic* — Some experience with Object-Oriented Analysis and Design (OOAD) and Object-oriented Programming (OOP) → not screenable from a resume
- ❌ *basic* — Experience with Microsoft Windows and Unix/Linux operating systems → needs Linux, Operating systems; found Linux
- ⚪ *preferred* — Interested in this role? → not screenable from a resume
- ⚪ *preferred* — Dreamwork can write a resume and cover letter tailored to this 2027 Software Engineer Dulles VA role at Northr → not screenable from a resume
- ⚪ *preferred* — Department 0909 SP - Orbital Space Systems → not screenable from a resume
- ⚪ *preferred* — RELOCATION ASSISTANCE: Relocation assistance may be available → not screenable from a resume
- ⚪ *preferred* — CLEARANCE REQUIRED FOR START: No → not screenable from a resume
- ⚪ *preferred* — CLEARANCE TYPE: None → not screenable from a resume
- ⚪ *preferred* — TRAVEL: No Description → not screenable from a resume
- ⚪ *preferred* — At Northrop Grumman, our employees have incredible opportunities to work on revolutionary systems that impact  → not screenable from a resume
- ⚪ *preferred* — At Northrop Grumman, our employees have incredible opportunities to work on revolutionary systems that impact  → not screenable from a resume
- ⚪ *preferred* — Northrop Grumman is seeking Associate Software Engineers and Software Engineers . This position will be locate → not screenable from a resume
- ⚪ *preferred* — The qualified candidate will become part of Northrop Grumman’s Ground Software Engineering. → not screenable from a resume
- ⚪ *preferred* — Have an overall cumulative GPA of 3.0/4.0 or higher → not screenable from a resume
- ⚪ *preferred* — Depending on the position, employees may be eligible for overtime, shift differential, and a discretionary bon → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Relocation**

## Cloudflare: Community Engineer, AI & Developer Experience (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.85 = skills 1.00×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: REST APIs, AI agents, AI-assisted development
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Visa sponsorship**

## Raytheon: Software Engineer I - Onsite (Other US)

**Workday mock: A** ✅ PASS · basic 5/5 met · preferred 0/0 met · avg match 1.00
- ✅ *basic* — Bachelor’s degree in Science, Technology, Engineering, or Mathematics (STEM). → degree found: B.S.
- ✅ *basic* — C/C++ and Python → needs Python, C++, C; found Python, C++, C
- ✅ *basic* — GitLab, C#, Java, Simulink, OpenGL and/or Perl development → any of Java, C# / .NET; found Java
- ⚪ *basic* — Demonstrated ability to work effectively in a collaborative team environment. → not screenable from a resume
- ✅ *basic* — Coursework or project experience related to software engineering, embedded systems, software development, aero → any of Embedded / firmware; found Embedded / firmware
- ✅ *basic* — Exposure to requirements development, verification, or testing → any of Testing; found Testing
- ⚪ *basic* — Experience working on team-based technical projects, including design reviews, troubleshooting, or test execut → not screenable from a resume
- ⚪ *basic* — Strong problem-solving skills and willingness to learn complex technical systems. → not screenable from a resume
- ⚪ *basic* — Strong written and verbal communication skills, with the ability to clearly explain technical ideas, assumptio → not screenable from a resume
- ⚪ *basic* — Ability to take ownership of assigned work, follow through on commitments, and deliver quality results. → not screenable from a resume
- ⚪ *basic* — Our values drive our actions, behaviors, and performance with a vision for a safer, more connected world. At R → not screenable from a resume
- ⚪ *basic* — Learn More & Apply Now! → not screenable from a resume
- ⚪ *basic* — Please consider the following role type definition as you apply for this role. → not screenable from a resume
- ⚪ *basic* — Employees who are working in Onsite roles will work primarily onsite. This includes all production and mainten → not screenable from a resume
- ⚪ *basic* — As part of our commitment to maintaining a secure hiring process, candidates may be asked to attend select ste → not screenable from a resume
- ⚪ *basic* — The salary range for this role is 57,200 USD - 108,800 USD. The salary range provided is a good faith estimate → not screenable from a resume
- ⚪ *basic* — Hired applicants may be eligible for benefits, including but not limited to, medical, dental, vision, life ins → not screenable from a resume
- ⚪ *basic* — Hired applicants may be eligible for annual short-term and/or long-term incentive compensation programs depend → not screenable from a resume
- ⚪ *basic* — This role is a U.S.-based role. If the successful candidate resides in a U.S. territory, the appropriate pay s → not screenable from a resume
- ⚪ *basic* — RTX anticipates the application window closing approximately 40 days from the date the notice was posted. Howe → not screenable from a resume
- ⚪ *basic* — RTX is an Equal Opportunity Employer. All qualified applicants will receive consideration for employment witho → not screenable from a resume
- ⚪ *basic* — Click on this link to read the Policy and Terms → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Visa sponsorship**; **On-site / in-office days**; **Relocation**

## Coco Robotics: System Software Engineer (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.74×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: C++, Docker / containers, Linux, Embedded / firmware, Sensors / data acquisition
- Missing: Rust, Operating systems, ROS  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
