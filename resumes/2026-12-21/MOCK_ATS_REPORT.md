# Mock ATS results: resumes for 2026-12-21

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**11/11 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_RTX.pdf](Justin_Resume_RTX.pdf) | Software Engineer New Grad (Onsite) (Other US) | Workday | A | ✅ |
| [Justin_Resume_VirginiaTech.pdf](Justin_Resume_VirginiaTech.pdf) | Associate Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_LumenTechnologies.pdf](Justin_Resume_LumenTechnologies.pdf) | Software Engineer II - San Jose, California (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_TexasAMUniversityCollegeStation.pdf](Justin_Resume_TexasAMUniversityCollegeStation.pdf) | Software Applications Developer I (Other US) | Workday | A | ✅ |
| [Justin_Resume_WeekdayAI.pdf](Justin_Resume_WeekdayAI.pdf) | Associate Forward Deployed Engineer (aFDE) (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_GreenwoodVillageSouth.pdf](Justin_Resume_GreenwoodVillageSouth.pdf) | Data Engineering Associate (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_StateofGeorgia.pdf](Justin_Resume_StateofGeorgia.pdf) | Data Engineer 1 (Other US) | Workday | A | ✅ |
| [Justin_Resume_ElliottDavis.pdf](Justin_Resume_ElliottDavis.pdf) | Associate Data Engineer (Remote) | Workday | A | ✅ |
| [Justin_Resume_Symbotic.pdf](Justin_Resume_Symbotic.pdf) | Software Engineer, Core Systems & Platform Services (Other US) | Workday | A | ✅ |
| [Justin_Resume_Ion.pdf](Justin_Resume_Ion.pdf) | Software Developer, 2027 Leadership Development Program (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_HarvardUniversity.pdf](Justin_Resume_HarvardUniversity.pdf) | Scientific AI Engineer (Other US) | Greenhouse | Strong Match | ✅ |

## RTX: Software Engineer New Grad (Onsite) (Other US)

**Workday mock: A** ✅ PASS · basic 3/3 met · preferred 4/5 met · avg match 0.88
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ✅ *basic* — Bachelor's or Master's degree in Computer Science, Software Engineering, Computer Engineering, or a related ST → degree found: B.S.
- ✅ *basic* — Experience developing software using Java through coursework, internships, research projects, open-source cont → any of Java; found Java
- ✅ *basic* — Understanding of object-oriented design principles, data structures, and algorithms. → needs Data structures & algorithms; found Data structures & algorithms
- ⚪ *basic* — Experience may be obtained through on-the-job experience, research, coursework, or projects. → not screenable from a resume
- ✅ *preferred* — Experience with Java 8+ and object-oriented application development. → needs Java; found Java
- ✅ *preferred* — Experience with Spring Boot, Jakarta EE, or similar enterprise Java frameworks. → any of Java, Spring; found Java
- ❌ *preferred* — Familiarity with JMS, IBM MQ, Kafka, RabbitMQ, or other message-oriented middleware technologies. → any of Kafka; found none
- ✅ *preferred* — Experience developing RESTful APIs and backend services. → needs REST APIs; found REST APIs
- ✅ *preferred* — Familiarity with Linux, Git, Maven, Gradle, Jenkins, or CI/CD pipelines. → any of CI/CD, Git, Linux; found CI/CD, Git, Linux
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**; **Relocation**

## Virginia Tech: Associate Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 1.00 = skills 1.00×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, React, Node.js, REST APIs, AWS, Docker / containers, CI/CD, Performance / real-time, Testing, Agile
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Visa sponsorship**; **On-site / in-office days**

## Lumen Technologies: Software Engineer II - San Jose, California (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.84 = skills 0.93×0.6 + title 0.40×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, JavaScript, REST APIs, AWS, GCP, LLMs, RAG, AI agents, Prompt engineering, Claude, AI-assisted development, Data structures & algorithms, Security, Testing, Agile
- Missing: Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Texas A&M University - College Station: Software Applications Developer I (Other US)

**Workday mock: A** ✅ PASS · basic 13/13 met · preferred 8/8 met · avg match 1.00
- ✅ *basic* — Job Title Software Applications Developer I Agency Texas A&M University Department Technology Services - Strat → needs Testing; found Testing
- ✅ *basic* — Recommends technical and procedural design for new or revised applications, including flow charts, system spec → any of Code review; found Code review
- ✅ *basic* — Testing, Support, and Problem Resolution Assists with testing of complex programs, program modifications, or a → any of Testing; found Testing
- ✅ *basic* — Participates in code reviews, knowledge-sharing activities, and team discussions. → needs Code review; found Code review
- ✅ *basic* — Follows established development practices to ensure library applications meet applicable digital accessibility → needs Security; found Security
- ✅ *basic* — : Experience developing web applications using Java, Spring Boot, React, PHP, or JavaScript. → any of Java, JavaScript, React, Spring; found Java, JavaScript, React
- ✅ *basic* — Familiarity with REST APIs and web application development practices. → needs REST APIs; found REST APIs
- ✅ *basic* — Familiarity with relational databases such as PostgreSQL, MySQL, or Microsoft SQL Server. → any of SQL, MySQL, PostgreSQL; found SQL, MySQL, PostgreSQL
- ✅ *basic* — Experience using Git or other version control systems. → any of Git, Configuration management; found Git
- ✅ *basic* — Familiarity with software testing, debugging, and troubleshooting. → needs Testing, Debugging / failure diagnosis; found Testing, Debugging / failure diagnosis
- ✅ *basic* — Other Requirements and Factors: Ability to maintain the security and integrity of critical infrastructure, whi → any of Security; found Security
- ✅ *basic* — This position is security sensitive. → needs Security; found Security
- ✅ *basic* — All positions are security-sensitive. → needs Security; found Security
- ✅ *preferred* — : Experience developing web applications using Java, Spring Boot, React, PHP, or JavaScript. → any of Java, JavaScript, React, Spring; found Java, JavaScript, React
- ✅ *preferred* — Familiarity with REST APIs and web application development practices. → needs REST APIs; found REST APIs
- ✅ *preferred* — Familiarity with relational databases such as PostgreSQL, MySQL, or Microsoft SQL Server. → any of SQL, MySQL, PostgreSQL; found SQL, MySQL, PostgreSQL
- ✅ *preferred* — Experience using Git or other version control systems. → any of Git, Configuration management; found Git
- ✅ *preferred* — Familiarity with software testing, debugging, and troubleshooting. → needs Testing, Debugging / failure diagnosis; found Testing, Debugging / failure diagnosis
- ⚪ *preferred* — Familiarity with digital accessibility standards and secure software development practices. → not screenable from a resume
- ⚪ *preferred* — Experience working in higher education, academic libraries, or research-focused environments → not screenable from a resume
- ⚪ *preferred* — Knowledge of software development principles and application development practices. → not screenable from a resume
- ⚪ *preferred* — Strong analytical, problem-solving, and troubleshooting skills. → not screenable from a resume
- ⚪ *preferred* — Ability to interpret application requirements and translate them into functional software solutions. → not screenable from a resume
- ⚪ *preferred* — Ability to communicate technical information effectively to technical and nontechnical audiences. → not screenable from a resume
- ⚪ *preferred* — Ability to organize and prioritize assigned tasks and meet established deadlines. → not screenable from a resume
- ⚪ *preferred* — Ability to work independently on assigned tasks while seeking guidance when appropriate. → not screenable from a resume
- ✅ *preferred* — Other Requirements and Factors: Ability to maintain the security and integrity of critical infrastructure, whi → any of Security; found Security
- ⚪ *preferred* — Required to be on call, work weekends, and times outside regular business hours as warranted by business neces → not screenable from a resume
- ⚪ *preferred* — This role may require working outside of standard office hours, including evenings, weekends, and holidays, to → not screenable from a resume
- ✅ *preferred* — This position is security sensitive. → needs Security; found Security
- ⚪ *preferred* — This position requires compliance with state and federal laws/codes and Texas A&M University System/TAMU polic → not screenable from a resume
- ⚪ *preferred* — All tasks and job responsibilities must be performed safely without injury to self or others in compliance wit → not screenable from a resume
- ⚪ *preferred* — This position allows alternate work location per TAMU guidelines. → not screenable from a resume
- ⚪ *preferred* — Instructions to Applicants: Applications received by Texas A&M University must either have all job application → not screenable from a resume
- ⚪ *preferred* — Failure to provide all job application data or a complete resume could result in an invalid submission and a r → not screenable from a resume
- ⚪ *preferred* — We encourage all applicants to upload a resume or use a LinkedIn profile to pre-populate the online applicatio → not screenable from a resume
- ✅ *preferred* — All positions are security-sensitive. → needs Security; found Security
- ⚪ *preferred* — Applicants are subject to a criminal history investigation, and employment is contingent upon the institution' → not screenable from a resume
- ⚪ *preferred* — Equal Opportunity/Veterans/Disability Employer. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Weekday AI: Associate Forward Deployed Engineer (aFDE) (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.74 = skills 0.79×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, REST APIs, Git, Linux, AI-assisted development, Debugging / failure diagnosis
- Missing: Parquet, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Greenwood Village South: Data Engineering Associate (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.81 = skills 0.85×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, SQL, React, REST APIs, Docker / containers, Git, RAG, AI agents, Claude, AI-assisted development, Data structures & algorithms, Security, Testing, Code review, Jira
- Missing: FastAPI, Snowflake, Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## State of Georgia: Data Engineer 1 (Other US)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 0/0 met · avg match 1.00
- ✅ *basic* — Bachelor's degree in information science/technology, computer science, data science or a related field. → degree found: B.S.
- ⚪ *basic* — Directly relevant experience may substitute for education year for year. → not screenable from a resume
- ⚪ *basic* — Equal Employment Opportunity Employer The State of Georgia does not discriminate based on race, color, nationa → not screenable from a resume
- ⚪ *basic* — Qualified applicants may request reasonable accommodation when needed during the application and/or screening  → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Elliott Davis: Associate Data Engineer (Remote)

**Workday mock: A** ✅ PASS · basic 5/5 met · preferred 4/5 met · avg match 0.90
- ✅ *basic* — 0 to 2 years of experience in data engineering, analytics, or software development. → 0 years accepted
- ⚪ *basic* — Internships, co-ops, and substantial academic or personal projects count. → not screenable from a resume
- ✅ *basic* — A bachelor's degree in computer science, information systems, data science, engineering, mathematics, or a rel → degree found: B.S.
- ✅ *basic* — Solid SQL: joins, aggregations, window functions, and queries you can explain line by line. → needs SQL; found SQL
- ✅ *basic* — Working knowledge of Python for data work. → needs Python; found Python
- ⚪ *basic* — A grasp of relational databases and basic data modeling. → not screenable from a resume
- ✅ *basic* — Familiarity with Git or another version control tool. → any of Git, Configuration management; found Git
- ⚪ *basic* — Clear written and verbal communication, and comfort asking questions. → not screenable from a resume
- ⚪ *basic* — Eagerness to learn new tools and work across different clients and industries. → not screenable from a resume
- ✅ *preferred* — Exposure to a cloud data platform, such as Snowflake, Databricks, Microsoft Fabric, Azure, AWS, or Oracle Clou → any of Snowflake, AWS, Azure; found AWS
- ❌ *preferred* — Experience with an ETL or orchestration tool, such as dbt, Azure Data Factory, or Airflow. → any of Airflow, Azure; found none
- ⚪ *preferred* — Exposure to ERP or business system data, such as NetSuite, Microsoft Dynamics, or SAP. → not screenable from a resume
- ⚪ *preferred* — Experience with a BI tool, such as Power BI, Oracle Analytics Cloud, or Tableau. → not screenable from a resume
- ✅ *preferred* — An entry-level data or cloud certification, such as Snowflake SnowPro Core, Databricks Data Engineer Associate → any of Snowflake, AWS; found AWS
- ✅ *preferred* — Experience with AI coding tools, such as GitHub Copilot or Claude Code. → any of Claude, AI-assisted development; found Claude, AI-assisted development
- ⚪ *preferred* — A GitHub repository, portfolio, or project you can walk us through. → not screenable from a resume
- ✅ *preferred* — Within your first year, you'll own well-defined pieces of client pipelines from build through testing, and you → needs Testing; found Testing
- ⚪ *preferred* — You'll know at least one of our core platforms well, have a certification done or underway, and be ready to ta → not screenable from a resume
- ⚪ *preferred* — That's right – all aspects of life, not just your life as an employee, because we understand that there's life → not screenable from a resume
- ⚪ *preferred* — Here are some of the ways our work works for your life, your growth, and your well-being: → not screenable from a resume
- ⚪ *preferred* — generous time away and paid firm holidays, including the week between Christmas and New Year's → not screenable from a resume
- ⚪ *preferred* — 16 weeks of paid maternity and adoption leave, 8 weeks of paid parental leave, 4 weeks of paid and caregiver l → not screenable from a resume
- ⚪ *preferred* — first-class health and wellness benefits, including wellness coaching and mental health counseling → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Symbotic: Software Engineer, Core Systems & Platform Services (Other US)

**Workday mock: A** ✅ PASS · basic 4/4 met · preferred 0/0 met · avg match 1.00
- ✅ *basic* — Bachelor's degree in Computer Science or related. 0–3 years of professional software engineering experience. → 0 years accepted
- ⚪ *basic* — Experience with hardware-adjacent systems (robotics, automation, etc.). → not screenable from a resume
- ⚪ *basic* — Initiative to identify problems and create solutions. → not screenable from a resume
- ✅ *basic* — Strong fundamentals in algorithms, data structures, and problem-solving. → needs Data structures & algorithms; found Data structures & algorithms
- ✅ *basic* — Experience in one or more programming languages (C#, Java, Python, etc.). → any of Python, Java, C# / .NET; found Python, Java
- ✅ *basic* — Interest in systems programming, distributed systems, or real-world applications. → any of Distributed systems; found Distributed systems
- ⚪ *basic* — Willingness to learn and grow in a fast-paced, collaborative environment. → not screenable from a resume
- ⚪ *basic* — Up to 10% of travel may be required . → not screenable from a resume
- ⚪ *basic* — Employees must have a valid driver's license and the ability to drive and/or fly to client and other customer  → not screenable from a resume
- ⚪ *basic* — The employee is responsible for owning a credit card and managing expenses personally to be reimbursed on a bi → not screenable from a resume
- ⚪ *basic* — Symbotic reinvents the warehouse as a strategic asset for the world's largest retail, wholesale, and food & be → not screenable from a resume
- ⚪ *basic* — Applying next-gen technology, high-density storage and machine learning to solve today's complex distribution  → not screenable from a resume
- ⚪ *basic* — As the backbone of commerce the Symbotic platform transforms the flow of goods and the economics of supply cha → not screenable from a resume
- ⚪ *basic* — For more information, visit www.symbotic.com . → not screenable from a resume
- ⚪ *basic* — We are a community of innovators, collaborators and pioneers who embrace our differences, because we know uniq → not screenable from a resume
- ⚪ *basic* — Every perspective matters. → not screenable from a resume
- ⚪ *basic* — We depend on the collective voices of our employees, customers and community to help guide us as we build a be → not screenable from a resume
- ⚪ *basic* — That's why we're proud to be an equal opportunity employer. → not screenable from a resume
- ⚪ *basic* — We do not discriminate based on race, color, ethnicity, ancestry, religion, sex, national origin, sexual orien → not screenable from a resume
- ⚪ *basic* — The base range for this position in the posted location is $93,000.00 - $136,400.00 however, base pay offered  → not screenable from a resume
- ⚪ *basic* — The compensation package includes medical, dental, vision, disability, 401K, PTO and/or other benefits. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Ion: Software Developer, 2027 Leadership Development Program (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.84 = skills 1.00×0.6 + title 0.20×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: CI/CD, Performance / real-time, Testing, Agile
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **Graduation window**

## Harvard University: Scientific AI Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.84 = skills 0.91×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, REST APIs, Git, Observability / monitoring, LLMs, RAG, AI agents, MCP, Testing
- Missing: Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**
