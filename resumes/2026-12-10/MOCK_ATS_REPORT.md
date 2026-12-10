# Mock ATS results: resumes for 2026-12-10

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**16/17 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_Sinclair.pdf](Justin_Resume_Sinclair.pdf) | Associate Engineer, Software Development (Seattle) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_AgentDynamics.pdf](Justin_Resume_AgentDynamics.pdf) | Forward Deployed Software Engineer (Early Career) (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Emerson.pdf](Justin_Resume_Emerson.pdf) | Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_nCino.pdf](Justin_Resume_nCino.pdf) | Associate Software Engineer - AWS Platform (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | AI Software Engineer (Starship Launch Engineering) (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Toyota.pdf](Justin_Resume_Toyota.pdf) | Software Engineer (Other US) | Workday | B | ✅ |
| [Justin_Resume_BarriosTechnology.pdf](Justin_Resume_BarriosTechnology.pdf) | Ground Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_MicrochipTechnology.pdf](Justin_Resume_MicrochipTechnology.pdf) | Engineer I-Applications (Other US) | Workday | A | ✅ |
| [Justin_Resume_Caterpillar.pdf](Justin_Resume_Caterpillar.pdf) | Physical AI and Construction Autonomy: Robotics, Simulation and Software Engineering (Other US) | Workday | A | ✅ |
| [Justin_Resume_Carters.pdf](Justin_Resume_Carters.pdf) | AI Developer (Other US) | Workday | C | ❌ |
| [Justin_Resume_GlobalLendingServices.pdf](Justin_Resume_GlobalLendingServices.pdf) | Software Developer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_LockheedMartin.pdf](Justin_Resume_LockheedMartin.pdf) | Software Engineer Associate (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_NorthropGrumman.pdf](Justin_Resume_NorthropGrumman.pdf) | 2027 Associate/Software Engineer Pathways Linthicum MD (Other US) | Workday | A | ✅ |
| [Justin_Resume_CoreWeave.pdf](Justin_Resume_CoreWeave.pdf) | Software Engineer, Infrastructure Execute (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_WesternAllianceBank.pdf](Justin_Resume_WesternAllianceBank.pdf) | Engineer I (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_HoneywellAerospace.pdf](Justin_Resume_HoneywellAerospace.pdf) | Systems Engineer I (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Imprivata.pdf](Justin_Resume_Imprivata.pdf) | Software Engineer I (Other US) | Greenhouse | Strong Match | ✅ |

## Sinclair: Associate Engineer, Software Development (Seattle)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.84 = skills 0.84×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, HTML, CSS, React, Node.js, REST APIs, MySQL, AWS, GCP, Docker / containers, Kubernetes, CI/CD, Linux, LLMs, RAG, Vector DB, Prompt engineering, AI-assisted development
- Missing: MongoDB, Azure, Terraform, OpenAI API  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Visa sponsorship**

## AgentDynamics: Forward Deployed Software Engineer (Early Career) (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: AI agents, Testing
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**; **Relocation**

## Emerson: Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.94 = skills 0.89×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, C++, REST APIs, AWS, Docker / containers, Kubernetes, CI/CD, Git, AI agents, Claude, AI-assisted development, Distributed systems, Data structures & algorithms, Security, Testing, Code review, Agile, Debugging / failure diagnosis
- Missing: C# / .NET, Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **Graduation window**

## nCino: Associate Software Engineer - AWS Platform (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: AWS, Git, Testing, Code review, Agile, Debugging / failure diagnosis
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## SpaceX: AI Software Engineer (Starship Launch Engineering) (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.91 = skills 0.86×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, REST APIs, Docker / containers, Kubernetes, Git, Linux, Observability / monitoring, LLMs, AI agents, MCP, Evals, PyTorch, Security, Testing, Debugging / failure diagnosis
- Missing: Fine-tuning, System design, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## Toyota: Software Engineer (Other US)

**Workday mock: B** ✅ PASS · basic 2/2 met · preferred 1/2 met · avg match 0.75
- ✅ *basic* — Currently pursuing or achieved a bachelor’s degree or higher in a technical or quantitative discipline, includ → degree found: B.S.
- ⚪ *basic* — Strong analytical, quantitative, problem solving and conceptual skills. → not screenable from a resume
- ⚪ *basic* — Strong interpersonal, leadership and communication skills. → not screenable from a resume
- ✅ *basic* — Intermediate to advanced programming skills or experience in one or more of the following areas: Go, Kotlin, P → any of Python, Java, JavaScript, C++, C, Go, Kotlin, Swift; found Python, Java, JavaScript, C++, C
- ❌ *preferred* — Masters or Advanced degree highly considered. → asks for MS/PhD
- ⚪ *preferred* — 1+ year working with cloud-based software and services. → not screenable from a resume
- ✅ *preferred* — 1+ year with structured Software development experience using Spring / Spring boot. → asks 1+ yrs; resume shows 2.5 yrs total
- ⚪ *preferred* — What we’ll bring → not screenable from a resume
- ⚪ *preferred* — During your interview process, our team can fill you in on all the details of our industry-leading benefits an → not screenable from a resume
- ⚪ *preferred* — A work environment built on teamwork, flexibility, and respect → not screenable from a resume
- ⚪ *preferred* — Professional growth and development programs to help advance your career, as well as tuition reimbursement → not screenable from a resume
- ⚪ *preferred* — Toyota Team Member Lease Vehicle Program (if applicable) → not screenable from a resume
- ⚪ *preferred* — Comprehensive health care and wellness plans for your entire family → not screenable from a resume
- ⚪ *preferred* — Toyota 401(k) Savings Plan featuring a company match, as well as an annual retirement contribution from Toyota → not screenable from a resume
- ⚪ *preferred* — Referral services related to prenatal services, adoption, childcare, schools and more → not screenable from a resume
- ⚪ *preferred* — Tax Advantaged Accounts (Health Savings Account, Health Care FSA, Dependent Care FSA) → not screenable from a resume
- ⚪ *preferred* — Relocation assistance (if applicable) → not screenable from a resume
- ⚪ *preferred* — Our success begins and ends with our people. We embrace all perspectives and value unique human experiences. R → not screenable from a resume
- ⚪ *preferred* — Applicants for our positions are considered without regard to race, ethnicity, national origin, sex, sexual or → not screenable from a resume
- ⚪ *preferred* — Have a question, need assistance with your application or do you require any special accommodations? Please se → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Visa sponsorship**; **Relocation**

## Barrios Technology: Ground Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.82 = skills 0.81×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: C++, C, Bash / shell, AWS, Docker / containers, Git, Linux, Grafana, Observability / monitoring, Security, Performance / real-time, Testing, Agile, Jira
- Missing: C# / .NET, Flask, System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Microchip Technology: Engineer I-Applications (Other US)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 1/1 met · avg match 1.00
- ✅ *basic* — Are you looking for a unique opportunity to be a part of something great? Want to join a 17,000-member team th → 0 years accepted
- ✅ *preferred* — Are you looking for a unique opportunity to be a part of something great? Want to join a 17,000-member team th → 0 years accepted
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Caterpillar: Physical AI and Construction Autonomy: Robotics, Simulation and Software Engineering (Other US)

**Workday mock: A** ✅ PASS · basic 3/3 met · preferred 0/0 met · avg match 1.00
- ⚪ *basic* — Minimum cumulative GPA requirement 3.0/ 4.0 (no rounding) → not screenable from a resume
- ✅ *basic* — Experience with robotics, autonomy, mechatronics, or embedded systems through a capstone, internship, research → any of Embedded / firmware; found Embedded / firmware
- ✅ *basic* — Building, programming, testing, or integrating autonomous robots, machines, vehicles, or sensor-based systems → any of Testing, Sensors / data acquisition; found Testing, Sensors / data acquisition
- ⚪ *basic* — Experience using simulation, modeling, or digital twin tools to validate machine behavior, controls, or system → not screenable from a resume
- ⚪ *basic* — Applying AI/ML, computer vision, data analytics, or cloud-based tools to solve engineering problems → not screenable from a resume
- ✅ *basic* — Debugging complex hardware/software systems and move prototypes toward reliable, production-ready solutions → needs Debugging / failure diagnosis; found Debugging / failure diagnosis
- ⚪ *basic* — Locations for this position are typically Dallas TX, Peoria IL → not screenable from a resume
- ⚪ *basic* — Basic relocation may be available, depending on relocation qualifications → not screenable from a resume
- ⚪ *basic* — Sponsorship now or in the future is NOT available for this position → not screenable from a resume
- ⚪ *basic* — $89,210.00 - $144,960.00 → not screenable from a resume
- ⚪ *basic* — Compensation and benefits offered may vary depending on multiple individualized factors, job level, market loc → not screenable from a resume
- ⚪ *preferred* — Incentive bonus* → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**; **Relocation**

## Carter's: AI Developer (Other US)

**Workday mock: C** ❌ FAIL · basic 6/7 met · preferred 0/0 met · avg match 0.90
- ❌ *basic* — Software Development — 1-3 years of experience (internships and co-ops count) with working proficiency in Pyth → asks 1+ yrs; resume shows 0.3 yrs SWE-titled
- ✅ *basic* — Experience with vector databases, embeddings, or LLM evaluation frameworks. → any of LLMs, Vector DB, Embeddings; found LLMs, Vector DB
- ✅ *basic* — Cloud platform experience (Azure, AWS, or GCP). → any of AWS, GCP, Azure; found AWS, GCP
- ✅ *basic* — LLM Application Development — Hands-on experience with LLM APIs prompting, function/tool calling, retrieval-au → any of REST APIs, LLMs, RAG, AI agents, Prompt engineering; found REST APIs, LLMs, RAG, AI agents, Prompt engineering
- ✅ *basic* — APIs & Integration — REST, webhooks, auth, and the ability to read and apply other systems’ documentation → needs REST APIs; found REST APIs
- ✅ *basic* — SQL & Data Fluency — Working SQL and enough data fluency to wrangle the inputs an AI solution needs → needs SQL; found SQL
- ✅ *basic* — Engineering Fundamentals — Git, code review, CI/CD, and writing code someone else can maintain → needs CI/CD, Git, Code review; found CI/CD, Git, Code review
- ⚪ *basic* — Communication — Ability to work beside non-technical business partners every day and earn their trust → not screenable from a resume
- ⚪ *preferred* — Retail, supply chain, or consumer-products domain exposure. → not screenable from a resume
- ⚪ *preferred* — Contributions to internal tools, hackathons, or an AI champions/super-user community. → not screenable from a resume
- ⚪ *preferred* — Carters is committed to creating a diverse environment and is proud to be an equal opportunity employer. All q → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Global Lending Services: Software Developer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.85 = skills 0.92×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, SQL, HTML, CSS, Observability / monitoring, Performance / real-time, Testing, Code review, Debugging / failure diagnosis
- Missing: C# / .NET  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Graduation window**

## Lockheed Martin: Software Engineer Associate (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.82×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, Bash / shell, CI/CD, Git, Linux, Networking (TCP/IP, UDP), Security, Testing, Agile, Debugging / failure diagnosis
- Missing: C# / .NET, JUnit / TestNG, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## Northrop Grumman: 2027 Associate/Software Engineer Pathways Linthicum MD (Other US)

**Workday mock: A** ✅ PASS · basic 4/4 met · preferred 0/0 met · avg match 1.00
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ✅ *basic* — Be completing or has completed their Bachelor’s degree from an accredited institution → degree found: B.S.
- ⚪ *basic* — Be majoring in or having majored in Computer Science, Computer Engineering, or Software Engineering or related → not screenable from a resume
- ✅ *basic* — Be able to obtain a U.S. Government security clearance (U.S. citizenship is a pre-requisite) → needs Security; found Security
- ⚪ *basic* — The ability to obtain Special Access Program within a reasonable period of time, as determined by the company  → not screenable from a resume
- ✅ *basic* — Be completing or has completed their Master’s degree from an accredited institution → degree found: B.S.
- ⚪ *basic* — Be majoring in or having majored in Computer Science, Computer Engineering, Software Engineering, or related f → not screenable from a resume
- ✅ *basic* — Be able to obtain a U.S. Government security clearance (U.S. citizenship is a pre-requisite) → needs Security; found Security
- ⚪ *basic* — The ability to obtain Special Access Program within a reasonable period of time, as determined by the company  → not screenable from a resume
- ⚪ *preferred* — Have an overall cumulative GPA of 3.00/4.0 or higher → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Relocation**

## CoreWeave: Software Engineer, Infrastructure Execute (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.74 = skills 0.73×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Bash / shell, PostgreSQL, AWS, GCP, Docker / containers, Kubernetes, CI/CD, GitHub Actions, Linux, Observability / monitoring, RAG, AI agents, Security, Performance / real-time, Agile, Jira
- Missing: Go, Spring, Snowflake, Azure, Terraform, Inference / serving, OpenAI API  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Western Alliance Bank: Engineer I (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 0.83×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, JavaScript, SQL, HTML, CSS, React, REST APIs, CI/CD, Git, Observability / monitoring, AI agents, AI-assisted development, Security, Testing, Agile, Debugging / failure diagnosis
- Missing: C# / .NET, Angular, Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Honeywell Aerospace: Systems Engineer I (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Performance / real-time, Testing, Embedded / firmware, Sensors / data acquisition, Debugging / failure diagnosis
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## Imprivata: Software Engineer I (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.81×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Java, JavaScript, HTML, CSS, React, REST APIs, AWS, Git, Linux, AI agents, Concurrency / multithreading, Security, Testing, Code review, Agile, Debugging / failure diagnosis
- Missing: Spring, GraphQL, gRPC, Kafka  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**
