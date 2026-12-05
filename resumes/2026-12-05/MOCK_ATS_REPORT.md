# Mock ATS results: resumes for 2026-12-05

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**8/11 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_Affirm.pdf](Justin_Resume_Affirm.pdf) | Software Engineer I, Backend (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_TheHomeDepot.pdf](Justin_Resume_TheHomeDepot.pdf) | Software Engineer, Backend & Distributed Systems (REMOTE) (Remote) | Workday | B | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Site Reliability Engineer (Silicon Engineering) (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_MeadHunt.pdf](Justin_Resume_MeadHunt.pdf) | Junior Automation & AI Solutions Developer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_CACI.pdf](Justin_Resume_CACI.pdf) | Systems/Software Engineer - Interface Development (Remote) | Workday | A | ✅ |
| [Justin_Resume_RCWilley.pdf](Justin_Resume_RCWilley.pdf) | Frontend Web Developer I (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Toast.pdf](Justin_Resume_Toast.pdf) | Software Engineer, Toast Delivery Services (Remote) | Greenhouse | Partial Match | ❌ |
| [Justin_Resume_AppliedMaterials.pdf](Justin_Resume_AppliedMaterials.pdf) | Software Engineer New College Grad - BS/MS Degree (California) | Workday | D | ❌ |
| [Justin_Resume_RTX.pdf](Justin_Resume_RTX.pdf) | HWIL Software Engineer I (Other US) | Workday | C | ❌ |
| [Justin_Resume_GlobalLendingServices.pdf](Justin_Resume_GlobalLendingServices.pdf) | Data Developer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Amentum.pdf](Justin_Resume_Amentum.pdf) | Part-time C/C++ GUI Developer (Other US) | Workday | A | ✅ |

## Affirm: Software Engineer I, Backend (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.73 = skills 0.78×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, MySQL, AWS, Kubernetes, Observability / monitoring, Distributed systems, Code review
- Missing: Kotlin, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## The Home Depot: Software Engineer, Backend & Distributed Systems (REMOTE) (Remote)

**Workday mock: B** ✅ PASS · basic 1/1 met · preferred 8/13 met · avg match 0.66
- ⚪ *basic* — No travel required. → not screenable from a resume
- ⚪ *basic* — Most of the time is spent sitting in a comfortable position and there is frequent opportunity to move about. O → not screenable from a resume
- ⚪ *basic* — Located in a comfortable indoor area. Any unpleasant conditions would be infrequent and not objectionable. → not screenable from a resume
- ⚪ *basic* — Must be eighteen years of age or older. → not screenable from a resume
- ⚪ *basic* — Must be legally permitted to work in the United States. → not screenable from a resume
- ✅ *basic* — The knowledge, skills and abilities typically acquired through the completion of a bachelor's degree program o → degree found: B.S.
- ❌ *preferred* — 1–3 years of relevant work experience → asks 1+ yrs; resume shows 0.3 yrs SWE-titled
- ✅ *preferred* — Experience in an object-oriented programming language (preferably Java) → needs Java; found Java
- ❌ *preferred* — Experience with event-driven architectures and message queuing/streaming platforms (specifically Google Cloud  → needs GCP; found none
- ❌ *preferred* — Experience with NoSQL database systems, particularly Apache Cassandra, in high-throughput environments → needs NoSQL; found none
- ✅ *preferred* — Experience querying, analyzing, and working with large datasets using BigQuery (BQ) or relational databases (S → any of SQL; found SQL
- ✅ *preferred* — Hands-on experience building, managing, and maintaining observability, metrics, and alerting systems using Pro → needs Prometheus, Grafana, Observability / monitoring; found Prometheus, Grafana, Observability / monitoring
- ✅ *preferred* — Experience or familiarity leveraging modern AI developer tools (e.g., Claude, LLM-based coding assistants) to  → any of LLMs, Claude, Code review; found LLMs, Claude, Code review
- ❌ *preferred* — Experience in microservice-based architecture and cloud computing techniques (GCP preferred) → needs GCP; found none
- ✅ *preferred* — Experience in CI/CD tools and automated deployment pipelines → needs CI/CD; found CI/CD
- ✅ *preferred* — Experience in source code version control (e.g., Git) → any of Git, Configuration management; found Git
- ❌ *preferred* — Experience with modern debugging and root cause analysis techniques → needs Debugging / failure diagnosis; found none
- ✅ *preferred* — Exposure to security frameworks for user and service authorization and authentication → needs Security; found Security
- ✅ *preferred* — Exposure to creating and executing unit, functional, destructive, and performance tests → needs Testing; found Testing
- ⚪ *preferred* — For California, Colorado, Connecticut, Rhode Island, Nevada, New York City, Ithaca (NY), Westchester County (N → not screenable from a resume
- ⚪ *preferred* — The pay range for this position is between $50,000.00 - $130,000.00 → not screenable from a resume
- ⚪ *preferred* — Software Engineer jobs in the United States 19803 Remote Software Engineer jobs 6125 Software Engineer jobs at → not screenable from a resume
- ⚪ *preferred* — This listing is tracked by dreamwork from public job postings. Want it prepared into a personalized applicatio → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## SpaceX: Site Reliability Engineer (Silicon Engineering) (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.72 = skills 0.81×0.6 + title 0.17×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Bash / shell, REST APIs, MySQL, Docker / containers, Kubernetes, CI/CD, Git, Linux, Prometheus, Grafana, Observability / monitoring, LLMs, Claude, AI-assisted development, Concurrency / multithreading, Networking (TCP/IP, UDP), Performance / real-time
- Missing: PostgreSQL, Terraform, Operating systems, Embedded / firmware, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Mead & Hunt: Junior Automation & AI Solutions Developer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.86×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, SQL, REST APIs, Testing
- Missing: C# / .NET  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## CACI: Systems/Software Engineer - Interface Development (Remote)

**Workday mock: A** ✅ PASS · basic 4/4 met · preferred 3/4 met · avg match 0.88
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ⚪ *basic* — Minimum Clearance Required to Start: None → not screenable from a resume
- ⚪ *basic* — Employee Type: Regular → not screenable from a resume
- ⚪ *basic* — Percentage of Travel Required: None → not screenable from a resume
- ⚪ *basic* — Type of Travel: None → not screenable from a resume
- ✅ *basic* — CACI is hiring a junior Systems/Software Engineer to join our growing Financial Management Business Transforma → needs C; found C
- ✅ *basic* — Required: Bachelor's degree in Systems Engineering, Software Engineering, Computer Science, Information System → degree found: B.S.
- ⚪ *basic* — Ability to obtain and maintain a Public Trust clearance. → not screenable from a resume
- ⚪ *basic* — U.S. Citizenship required. → not screenable from a resume
- ⚪ *basic* — Strong analytical, problem-solving, and communication skills. → not screenable from a resume
- ⚪ *basic* — Ability to work independently and collaboratively in a team environment. → not screenable from a resume
- ⚪ *basic* — Ability to manage multiple priorities and adapt to changing requirements in a dynamic environment. → not screenable from a resume
- ⚪ *basic* — Demonstrated initiative and willingness to learn new technologies, tools, and processes. → not screenable from a resume
- ✅ *basic* — Experience with Java, Python, SQL, or other scripting/programming languages used for systems integration and a → any of Python, Java, SQL; found Python, Java, SQL
- ✅ *basic* — Familiarity with SOAP, REST, XML, JSON, WSDL, and related data exchange technologies. → needs REST APIs; found REST APIs
- ✅ *preferred* — Knowledge of systems engineering processes, software development lifecycle (SDLC), and Agile methodologies. → needs Agile; found Agile
- ✅ *preferred* — Experience supporting enterprise application integrations, middleware platforms, web services, or API-based ar → any of REST APIs; found REST APIs
- ⚪ *preferred* — Experience with data migration, data management, data governance, or data quality initiatives. → not screenable from a resume
- ✅ *preferred* — Experience with cloud and enterprise data platforms, including Microsoft Azure services such as Azure SQL, Syn → any of SQL, Azure; found SQL
- ❌ *preferred* — Knowledge of test planning, verification and validation, requirements management, and configuration management → needs Configuration management; found none
- ⚪ *preferred* — Experience with SharePoint or other enterprise collaboration and information management platforms. → not screenable from a resume
- ⚪ *preferred* — Internship, co-op, or professional experience supporting complex IT systems, software applications, or enterpr → not screenable from a resume
- ⚪ *preferred* — A culture of integrity. → not screenable from a resume
- ⚪ *preferred* — At CACI, we place character and innovation at the center of everything we do. As a valued team member, you’ll  → not screenable from a resume
- ⚪ *preferred* — An environment of trust. → not screenable from a resume
- ⚪ *preferred* — CACI values the unique contributions that every employee brings to our company and our customers - every day.  → not screenable from a resume
- ⚪ *preferred* — A focus on continuous growth. → not screenable from a resume
- ⚪ *preferred* — Together, we will advance our nation's most critical missions, build on our lengthy track record of business s → not screenable from a resume
- ⚪ *preferred* — There are a host of factors that can influence final salary including, but not limited to, geographic location → not screenable from a resume
- ⚪ *preferred* — Since this position can be worked in more than one location, the range shown is the national average for the p → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## RC Willey: Frontend Web Developer I (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.66 = skills 0.76×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Java, TypeScript, JavaScript, HTML, CSS, React, REST APIs, Git, Testing, Code review
- Missing: Next.js, Spring, Debugging / failure diagnosis  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**; **Relocation**

## Toast: Software Engineer, Toast Delivery Services (Remote)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.62 = skills 0.62×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Java, TypeScript, JavaScript, React, REST APIs, Distributed systems, Performance / real-time
- Missing: Kotlin, GraphQL, PostgreSQL, DynamoDB  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **On-site / in-office days**

## Applied Materials: Software Engineer New College Grad - BS/MS Degree (California)

**Workday mock: D** ❌ FAIL · basic 0/1 met · preferred 0/0 met · avg match 0.50
- ❌ *basic* — - Matlab coding, scrips coding, writing test automation, creating installation kit, responsibility for debuggi → needs Testing, Debugging / failure diagnosis; found Testing
- ⚪ *preferred* — The salary offered to a selected candidate will be based on multiple factors including location, hire grade, j → not screenable from a resume
- ⚪ *preferred* — For all sales roles, the posted salary range is the Target Total Cash (TTC) range for the role, which is the s → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Relocation**

## RTX: HWIL Software Engineer I (Other US)

**Workday mock: C** ❌ FAIL · basic 3/5 met · preferred 1/1 met · avg match 0.61
- ✅ *basic* — Bachelor’s degree in Computer Science or Software Engineering → degree found: B.S.
- ✅ *basic* — Ability to obtain and maintain a U.S. government issued security clearance prior to start date. U.S. citizensh → needs Security; found Security
- ⚪ *basic* — Experience troubleshooting systems using test equipment such as oscilloscopes, logic analyzers, network analyz → not screenable from a resume
- ❌ *basic* — Experience with using telemetry data collection equipment to capture real time data and/or real time monitorin → any of Observability / monitoring, Performance / real-time; found none
- ⚪ *basic* — Experience with electrical schematics, interface control documentation, and communications protocols → not screenable from a resume
- ❌ *basic* — Experience with instrumentation and collection of large data sets, including the application of scripting or a → any of Hardware test / instrumentation; found none
- ⚪ *basic* — Our values drive our actions, behaviors, and performance with a vision for a safer, more connected world. At R → not screenable from a resume
- ⚪ *basic* — Learn More & Apply Now! → not screenable from a resume
- ⚪ *basic* — Please consider the following role type definition as you apply for this role: → not screenable from a resume
- ⚪ *basic* — Onsite : Employees who are working in Onsite roles will work primarily onsite. This includes all production an → not screenable from a resume
- ✅ *basic* — Clearance Information: This position requires a security clearance. → needs Security; found Security
- ⚪ *basic* — Location Information: This position is onsite at our campus in beautiful Tucson, AZ. Tucson has a friendly, ca → not screenable from a resume
- ⚪ *basic* — Virtual Fly Over City of Tucson & Community, YouTube Video Links → not screenable from a resume
- ⚪ *basic* — “Raytheon In Tucson”: https://careers.rtx.com/global/en/raytheon-tucson,-az-location → not screenable from a resume
- ⚪ *basic* — “Tucson is Awesome”: https://www.youtube.com/watch?v=i65wOwKcNIQ → not screenable from a resume
- ⚪ *basic* — “Winter in Tucson”: https://www.youtube.com/watch?v=yZdKKkF0QkE → not screenable from a resume
- ⚪ *basic* — As part of our commitment to maintaining a secure hiring process, candidates may be asked to attend select ste → not screenable from a resume
- ⚪ *basic* — The salary range for this role is 57,200 USD - 108,800 USD. The salary range provided is a good faith estimate → not screenable from a resume
- ⚪ *basic* — Hired applicants may be eligible for benefits, including but not limited to, medical, dental, vision, life ins → not screenable from a resume
- ⚪ *basic* — Hired applicants may be eligible for annual short-term and/or long-term incentive compensation programs depend → not screenable from a resume
- ⚪ *basic* — This role is a U.S.-based role. If the successful candidate resides in a U.S. territory, the appropriate pay s → not screenable from a resume
- ⚪ *basic* — RTX anticipates the application window closing approximately 40 days from the date the notice was posted. Howe → not screenable from a resume
- ⚪ *basic* — RTX is an Equal Opportunity Employer. All qualified applicants will receive consideration for employment witho → not screenable from a resume
- ⚪ *basic* — Click on this link to read the Policy and Terms → not screenable from a resume
- ✅ *preferred* — Experience with reading and integrating software routines with hardware/electronics; C/C++/C# preferred → needs C++, C, C# / .NET; found C++, C
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**; **Relocation**

## Global Lending Services: Data Developer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.80 = skills 1.00×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: SQL, Data structures & algorithms, Security, Performance / real-time
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Graduation window**

## Amentum: Part-time C/C++ GUI Developer (Other US)

**Workday mock: A** ✅ PASS · basic 3/3 met · preferred 0/0 met · avg match 1.00
- ⚪ *basic* — ​ This position has been posted at multiple levels. Depending on the candidate's experience, requirements, and → not screenable from a resume
- ✅ *basic* — Typically requires a bachelor’s degree or equivalent certification in a related area or experience in the fiel → any of C++, C; found C++, C
- ⚪ *basic* — Good UI/UX skills - GUI development experience → not screenable from a resume
- ✅ *basic* — Version Control using GIT or similar repository → any of Git, Configuration management; found Git
- ✅ *basic* — Proficient with AI tools such as Cursor or similar platforms. → any of AI-assisted development; found AI-assisted development
- ⚪ *basic* — Proficiency with Microsoft Office skills (Outlook, Word, Excel, Teams) → not screenable from a resume
- ⚪ *basic* — Enthusiastic, self-starter who can understand and absorb new concepts quickly → not screenable from a resume
- ⚪ *basic* — Good communication skills – verbal and written → not screenable from a resume
- ⚪ *basic* — Good collaboration and coordination skills with programming team → not screenable from a resume
- ⚪ *basic* — Experience with refactoring or restructuring very old legacy code. → not screenable from a resume
- ⚪ *basic* — Experience decoding “spaghetti code” – due to many years of continuous development without time for redesign. → not screenable from a resume
- ⚪ *basic* — Previous experience working with NASA. → not screenable from a resume
- ⚪ *basic* — Work may involve sitting or standing for extended periods (90% of time). May require lifting and carrying up t → not screenable from a resume
- ⚪ *basic* — Standard office equipment (PC, telephone, printer, etc.). → not screenable from a resume
- ⚪ *basic* — Regular attendance in accordance with established work schedule is critical. Ability to work outside normal sc → not screenable from a resume
- ⚪ *basic* — Professional behavior that enhances productivity and promotes teamwork and cooperation. Grooming and dress mus → not screenable from a resume
- ⚪ *basic* — #JETS #JETSII → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**
