# Mock ATS results: resumes for 2026-12-16

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**21/25 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_Impiricus.pdf](Justin_Resume_Impiricus.pdf) | Software Engineer (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_GALT.pdf](Justin_Resume_GALT.pdf) | Entry Level Software Engineer (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_TriNet.pdf](Justin_Resume_TriNet.pdf) | Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Roblox.pdf](Justin_Resume_Roblox.pdf) | Machine Learning Engineer – Early Career (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Roblox.pdf](Justin_Resume_Roblox.pdf) | New Grad 2027: Security Software Engineer (California) | Greenhouse | Partial Match | ❌ |
| [Justin_Resume_Roblox.pdf](Justin_Resume_Roblox.pdf) | Frontend Software Engineer – Early Career (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Roblox.pdf](Justin_Resume_Roblox.pdf) | 2027 Engine Software Engineer - Early Career (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Zebra.pdf](Justin_Resume_Zebra.pdf) | Software Engineer, Professional I (New York) | Workday | A | ✅ |
| [Justin_Resume_Cisco.pdf](Justin_Resume_Cisco.pdf) | Technical Systems Engineer II (Full-Time) - United States (Other US) | Workday | C | ❌ |
| [Justin_Resume_Burson.pdf](Justin_Resume_Burson.pdf) | Data Platform Engineer (Account Executive) - Burson (New York) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_MongoDB.pdf](Justin_Resume_MongoDB.pdf) | Software Engineer 2 - Atlas Growth Partner Integrations (New York) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_TripointSolutions.pdf](Justin_Resume_TripointSolutions.pdf) | Cloud Engineer (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Full Stack Software Engineer (CI/CD) - CI/CD (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_LeanTECHniques.pdf](Justin_Resume_LeanTECHniques.pdf) | Software Engineer I  - React (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_NorthwesternMemorialHealthcare.pdf](Justin_Resume_NorthwesternMemorialHealthcare.pdf) | Quantitative Research Engineer (Griffin Esophageal Center) (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_CambridgeAssociates.pdf](Justin_Resume_CambridgeAssociates.pdf) | Jr. Developer (Other US) | Workday | Ungraded | ❌ |
| [Justin_Resume_HPE.pdf](Justin_Resume_HPE.pdf) | Storage Systems/Software Engineer (Other US) | Workday | C | ❌ |
| [Justin_Resume_Nordson.pdf](Justin_Resume_Nordson.pdf) | Software Engineer 1 (California) | Workday | A | ✅ |
| [Justin_Resume_Trinzic.pdf](Justin_Resume_Trinzic.pdf) | Junior Software Engineer (Other US) | Workday | A | ✅ |
| [Justin_Resume_AspenTech.pdf](Justin_Resume_AspenTech.pdf) | Software Quality Engineer I (Other US) | Workday | A | ✅ |
| [Justin_Resume_NewYorkLifeInsurance.pdf](Justin_Resume_NewYorkLifeInsurance.pdf) | Associate - Workforce Data & AI Engineer (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_BrownBrown.pdf](Justin_Resume_BrownBrown.pdf) | Junior HubSpot Developer (Other US) | Workday | A | ✅ |
| [Justin_Resume_StLukesCataract.pdf](Justin_Resume_StLukesCataract.pdf) | Software Developer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Boeing.pdf](Justin_Resume_Boeing.pdf) | Entry-Level Software Engineer-Test & Verification (Other US) | Workday | A | ✅ |
| [Justin_Resume_KLA.pdf](Justin_Resume_KLA.pdf) | Full Stack Software Engineer (Other US) | Workday | A | ✅ |

## Impiricus: Software Engineer (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.96 = skills 0.93×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, SQL, React, REST APIs, PostgreSQL, AWS, Git, LLMs, Performance / real-time, Code review, Agile, Debugging / failure diagnosis
- Missing: Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## GALT: Entry Level Software Engineer (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 0.90×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, JavaScript, C++, React, REST APIs, Docker / containers, CI/CD, Git, Linux, Distributed systems, Data structures & algorithms, Networking (TCP/IP, UDP), Security, Testing, Code review
- Missing: Vue, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**

## TriNet: Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.81×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, JavaScript, SQL, React, Node.js, REST APIs, PostgreSQL, Claude, AI-assisted development, Testing, Debugging / failure diagnosis
- Missing: C# / .NET, Next.js, GraphQL  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**; **Relocation**

## Roblox: Machine Learning Engineer – Early Career (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.77 = skills 0.83×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, LLMs, Concurrency / multithreading
- Missing: Go  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Roblox: New Grad 2027: Security Software Engineer (California)

**Greenhouse mock: Partial Match** ❌ FAIL · match 0.65 = skills 0.52×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Security
- Missing: Go, Rust  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Roblox: Frontend Software Engineer – Early Career (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.75×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: React, Node.js
- Missing: Hardware test / instrumentation  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Roblox: 2027 Engine Software Engineer - Early Career (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.82 = skills 0.70×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, C++, REST APIs, Data structures & algorithms, Networking (TCP/IP, UDP), Performance / real-time
- Missing: C# / .NET, Rust, System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Zebra: Software Engineer, Professional I (New York)

**Workday mock: A** ✅ PASS · basic 9/9 met · preferred 1/1 met · avg match 1.00
- ✅ *basic* — As a WLAN Testing and Solutions Engineer in Holtsville, NY, you will join the Connectivity team within the Zeb → needs Testing; found Testing
- ✅ *basic* — You will play a vital role in validating, designing, and testing complex customer use cases for our next-gener → needs Evals, Testing, Device communication (serial/BLE/I2C); found Evals, Testing, Device communication (serial/BLE/I2C)
- ⚪ *basic* — Location: Role is based in Holtsville, NY - Hybrid/3 days onsite Responsibilities: → not screenable from a resume
- ✅ *basic* — Establishes requirements for less complex Android networking software components and network protocol stack de → needs Networking (TCP/IP, UDP); found Networking (TCP/IP, UDP)
- ✅ *basic* — Works on Completing all phases of software engineering design and WLAN testing projects. → needs Testing; found Testing
- ⚪ *basic* — Works on analysis of test processes and delivers results to necessary stakeholders. → not screenable from a resume
- ⚪ *basic* — Analyzes test results and recommends solutions for wireless performance. → not screenable from a resume
- ⚪ *basic* — Works on developing expected results on a variety of Zebra mobile products. → not screenable from a resume
- ⚪ *basic* — Develops documentation for new projects (including functional test plans and requirements) and reviews previou → not screenable from a resume
- ✅ *basic* — Works with latest technologies and new approaches in automated and manual WLAN testing. → needs Testing; found Testing
- ✅ *basic* — Reviews changes or upgrades to existing designs or tests. → any of Testing; found Testing
- ⚪ *basic* — Exercises judgment in selecting methods and techniques for obtaining solutions on assignments. → not screenable from a resume
- ✅ *basic* — Bachelor’s degree in engineering - Computer Science/ Electrical Engineering/ Electronics Engineering. → degree found: B.S.
- ✅ *basic* — Solid understanding of WiFi 802.11 principles and functionality. Must be able to speak to topics including Wi- → needs Networking (TCP/IP, UDP), Security; found Networking (TCP/IP, UDP), Security
- ✅ *basic* — Experience with embedded systems and Android Automation using Python, Perl etc → needs Python, Embedded / firmware; found Python, Embedded / firmware
- ⚪ *preferred* — Basic understanding of machine learning concepts (training, validation, overfitting, evaluation metrics) → not screenable from a resume
- ⚪ *preferred* — Proficient in defining the Wi-Fi solution test setup, installing, and configuring to meet multiple enterprise  → not screenable from a resume
- ✅ *preferred* — Familiar with Android debugging capability and able to pull logs, read logs and narrow down the area of proble → needs Debugging / failure diagnosis; found Debugging / failure diagnosis
- ⚪ *preferred* — Capable in handling Wireshark and omni peek wireless sniffer tools to capture wireless packets and analyze the → not screenable from a resume
- ⚪ *preferred* — Proficient in installing and configuring different Wi-Fi infrastructure access point and wireless controller f → not screenable from a resume
- ⚪ *preferred* — Quantitative and problem-solving skills. → not screenable from a resume
- ⚪ *preferred* — Location: Role is based in Holtsville, NY - Hybrid/3 days onsite → not screenable from a resume
- ⚪ *preferred* — Zebra is an equal opportunity employer. All qualified applicants will receive consideration for employment wit → not screenable from a resume
- ⚪ *preferred* — https://www.eeoc.gov/sites/default/files/2022-10/EEOC_KnowYourRights_screen_reader_10_20.pdf → not screenable from a resume
- ⚪ *preferred* — https://www.eeoc.gov/sites/default/files/2022-10/22-088_EEOC_KnowYourRightsSp_10_20.pdf → not screenable from a resume
- ⚪ *preferred* — We will ensure that individuals with disabilities are provided reasonable accommodation to participate in the  → not screenable from a resume
- ⚪ *preferred* — $68,400.00 - $102,600.00 Annual → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Cisco: Technical Systems Engineer II (Full-Time) - United States (Other US)

**Workday mock: C** ❌ FAIL · basic 5/6 met · preferred 3/3 met · avg match 0.92
- ⚪ *basic* — Meet one of the following (completed within the past 3 years or expected to be completed within the next 12 mo → not screenable from a resume
- ✅ *basic* — A Bachelor's degree with 0 years of work experience ; or → 0 years accepted
- ❌ *basic* — An educational or workforce development program (e.g., Associate’s, Apprenticeship, Boot camp, or Certificatio → asks 1+ yrs; resume shows 0.3 yrs SWE-titled
- ✅ *basic* — High school diploma (or equivalent) with 2 years of work experience. → asks 2+ yrs; resume shows 0.3 yrs SWE-titled (new grad accepted)
- ⚪ *basic* — Qualifying education and work experience should be in Computer Science , IT, Computer Engineering, or related  → not screenable from a resume
- ✅ *basic* — Hands-on experience configuring and maintaining CI/CD pipelines using tools such as Jenkins, GitLab CI, or Git → any of CI/CD, GitHub Actions; found CI/CD, GitHub Actions
- ✅ *basic* — Working knowledge of container platforms such as Docker or Podman and cloud environments like AWS, Azure, GCP, → any of AWS, GCP, Azure, Docker / containers; found AWS, GCP, Docker / containers
- ✅ *basic* — Experience navigating Linux environments and writing automation scripts using Python, Bash, or shell utilities → any of Python, Bash / shell, Linux; found Python, Bash / shell, Linux
- ⚪ *preferred* — Experience with IT service management workflows and incident tracking tools such as ServiceNow. → not screenable from a resume
- ✅ *preferred* — Familiarity with system observability and monitoring platforms like ThousandEyes , Prometheus, Grafana, or Spl → any of Prometheus, Grafana, Observability / monitoring; found Prometheus, Grafana, Observability / monitoring
- ✅ *preferred* — Experience working within Agile frameworks such as Scrum or Kanban using Jira and Confluence. → any of Agile, Jira; found Agile, Jira
- ⚪ *preferred* — Effective written and verbal communication skills with a passion for knowledge sharing and peer collaboration. → not screenable from a resume
- ⚪ *preferred* — Demonstrated curiosity and eagerness to learn new engineering methodologies and cloud technologies. → not screenable from a resume
- ✅ *preferred* — At Cisco, we’re revolutionizing how data and infrastructure connect and protect organizations in the AI era –  → needs Security; found Security
- ⚪ *preferred* — Fueled by the depth and breadth of our technology, we experiment and create meaningful solutions. Add to that  → not screenable from a resume
- ⚪ *preferred* — We are Cisco, and our power starts with you. → not screenable from a resume
- ⚪ *preferred* — Message to applicants applying to work in the U.S. and/or Canada: → not screenable from a resume
- ⚪ *preferred* — Individual pay is determined by the candidate's hiring location, market conditions, job-related skillset, expe → not screenable from a resume
- ⚪ *preferred* — U.S. employees are offered benefits, subject to Cisco’s plan eligibility rules, which include medical, dental  → not screenable from a resume
- ⚪ *preferred* — U.S. employees are eligible for paid time away as described below, subject to Cisco’s policies: → not screenable from a resume
- ⚪ *preferred* — 10 paid holidays per full calendar year, plus 1 floating holiday for non-exempt employees → not screenable from a resume
- ⚪ *preferred* — 1 paid day off for employee’s birthday, paid year-end holiday shutdown, and 4 paid days off for personal welln → not screenable from a resume
- ⚪ *preferred* — Non-exempt employees** receive 16 days of paid vacation time per full calendar year, accrued at rate of 4.92 h → not screenable from a resume
- ⚪ *preferred* — Exempt employees participate in Cisco’s flexible vacation time off program, which has no defined limit on how  → not screenable from a resume
- ⚪ *preferred* — 80 hours of sick time off provided on hire date and each January 1st thereafter, and up to 80 hours of unused  → not screenable from a resume
- ⚪ *preferred* — Additional paid time away may be requested to deal with critical or emergency issues for family members → not screenable from a resume
- ⚪ *preferred* — Optional 10 paid days per full calendar year to volunteer → not screenable from a resume
- ⚪ *preferred* — For non-sales roles, employees are also eligible to earn annual bonuses subject to Cisco’s policies. → not screenable from a resume
- ⚪ *preferred* — Employees on sales plans earn performance-based incentive pay on top of their base salary, which is split betw → not screenable from a resume
- ⚪ *preferred* — .75% of incentive target for each 1% of revenue attainment up to 50% of quota; → not screenable from a resume
- ⚪ *preferred* — 1.5% of incentive target for each 1% of attainment between 50% and 75%; → not screenable from a resume
- ⚪ *preferred* — 1% of incentive target for each 1% of attainment between 75% and 100%; and → not screenable from a resume
- ⚪ *preferred* — Once performance exceeds 100% attainment, incentive rates are at or above 1% for each 1% of attainment with no → not screenable from a resume
- ⚪ *preferred* — For non-quota-based sales performance elements such as strategic sales objectives, Cisco may pay 0% up to 125% → not screenable from a resume
- ⚪ *preferred* — The applicable full salary ranges for this position, by specific state, are listed below: → not screenable from a resume
- ⚪ *preferred* — $104,600.00 - $152,600.00 Non-Metro New York state & Washington state: → not screenable from a resume
- ⚪ *preferred* — $91,500.00 - $134,900.00 * For quota-based sales roles on Cisco’s sales plan, the ranges provided in this post → not screenable from a resume
- ⚪ *preferred* — Employees in Illinois, whether exempt or non-exempt, will participate in a unique time off program to meet loc → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Burson: Data Platform Engineer (Account Executive) - Burson (New York)

**Greenhouse mock: Good Match** ✅ PASS · match 0.75 = skills 0.83×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, AWS, GCP, Docker / containers, Kubernetes, CI/CD, GitHub Actions, Git, AI agents, Security
- Missing: Azure, Terraform, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **On-site / in-office days**

## MongoDB: Software Engineer 2 - Atlas Growth Partner Integrations (New York)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.74×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Java, JavaScript, REST APIs, AWS, GCP, Kubernetes, Observability / monitoring, Distributed systems, Security, Code review
- Missing: C# / .NET, MongoDB, Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Tripoint Solutions: Cloud Engineer (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.82 = skills 0.87×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, REST APIs, AWS, CI/CD, GitHub Actions, Git, Linux, Observability / monitoring, AI agents, MCP, AI-assisted development, Networking (TCP/IP, UDP), Security, Agile
- Missing: Terraform, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Visa sponsorship**; **Relocation**

## SpaceX: Full Stack Software Engineer (CI/CD) - CI/CD (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.81 = skills 0.84×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, SQL, React, PostgreSQL, Docker / containers, Kubernetes, CI/CD, Linux, Observability / monitoring, AI agents, Testing
- Missing: Angular, Operating systems, Hardware test / instrumentation  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **On-site / in-office days**

## Lean TECHniques: Software Engineer I  - React (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 1.00×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: CI/CD
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Northwestern Memorial Healthcare: Quantitative Research Engineer (Griffin Esophageal Center) (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.72 = skills 0.76×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, SQL, REST APIs, Docker / containers, Kubernetes, Git, PyTorch, Security, Performance / real-time, Testing
- Missing: Rust, NoSQL, TensorFlow, Inference / serving  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**; **Graduation window**

## Cambridge Associates: Jr. Developer (Other US)

**Workday mock: Ungraded** ❌ FAIL · basic 0/0 met · preferred 1/1 met · avg match 1.00
- ⚪ *basic* — The firm is committed to the concept and practice of equal employment opportunity and will not discriminate ag → not screenable from a resume
- ✅ *preferred* — Create unit and end-to-end tests based on desired behavior that has business value → needs Testing; found Testing
- ⚪ *preferred* — Preferred candidates will possess most of the following qualifications: → not screenable from a resume
- ⚪ *preferred* — In addition to the listed salary range, this position is eligible for an annual performance-based bonus and a  → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## HPE: Storage Systems/Software Engineer (Other US)

**Workday mock: C** ❌ FAIL · basic 5/7 met · preferred 4/4 met · avg match 0.86
- ❌ *basic* — Designs, develops, troubleshoots and debugs software programs for software enhancements and new products. Deve → any of Operating systems; found none
- ❌ *basic* — Designs enhancements, updates, and programming changes for portions and subsystems of systems software, includ → needs Operating systems, Networking (TCP/IP, UDP); found Networking (TCP/IP, UDP)
- ✅ *basic* — Writes and executes complete testing plans, protocols, and documentation for assigned portion of application;  → needs Testing; found Testing
- ✅ *basic* — Recent degree or up to 2 years of related experience preferred. → asks 2+ yrs; resume shows 2.5 yrs total
- ✅ *basic* — Software systems testing methodology, including writing and execution of test plans, debugging, and testing sc → needs Testing, Debugging / failure diagnosis; found Testing, Debugging / failure diagnosis
- ✅ *basic* — Information about employee benefits offered in the US can be found at https://myhperewards.com/main/new-hire-e → needs HTML; found HTML
- ✅ *basic* — We have become aware of an increase in fraudulent recruitment activities in which individuals impersonate our  → any of Security; found Security
- ✅ *preferred* — Recent degree or up to 2 years of related experience preferred. → asks 2+ yrs; resume shows 2.5 yrs total
- ⚪ *preferred* — Expertise in multiple software systems design tools and languages. → not screenable from a resume
- ⚪ *preferred* — Strong analytical and problem solving skills. → not screenable from a resume
- ⚪ *preferred* — Designing software systems running on multiple platform types. → not screenable from a resume
- ✅ *preferred* — Software systems testing methodology, including writing and execution of test plans, debugging, and testing sc → needs Testing, Debugging / failure diagnosis; found Testing, Debugging / failure diagnosis
- ⚪ *preferred* — Excellent written and verbal communication skills. Ability to effectively communicate product architectures, d → not screenable from a resume
- ⚪ *preferred* — HPE is committed to creating an inclusive and accessible workplace and encourages applications from all qualif → not screenable from a resume
- ⚪ *preferred* — Note: This option is reserved for applicants needing assistance/reasonable accommodation related to a disabili → not screenable from a resume
- ⚪ *preferred* — We strive to provide our team members and their loved ones with a comprehensive suite of benefits that support → not screenable from a resume
- ⚪ *preferred* — We also invest in your career because the better you are, the better we all are. We have specific programs cat → not screenable from a resume
- ⚪ *preferred* — We are unconditionally inclusive in the way we work and celebrate individual uniqueness. We know varied backgr → not screenable from a resume
- ⚪ *preferred* — Follow @HPECareers on Instagram to see the latest on people, culture and tech at HPE. → not screenable from a resume
- ⚪ *preferred* — "The expected salary/wage range for this position is provided below. Actual offer may vary from this range bas → not screenable from a resume
- ⚪ *preferred* — – United States of America: Annual Salary USD 108,500 - 205,500 in Massachusetts → not screenable from a resume
- ⚪ *preferred* — The listed salary range reflects base salary. Variable incentives may also be offered." → not screenable from a resume
- ✅ *preferred* — Information about employee benefits offered in the US can be found at https://myhperewards.com/main/new-hire-e → needs HTML; found HTML
- ⚪ *preferred* — HPE is an Equal Employment Opportunity/ Veterans/Disabled/LGBT employer. We do not discriminate on the basis o → not screenable from a resume
- ⚪ *preferred* — Hewlett Packard Enterprise is EEO Protected Veteran/ Individual with Disabilities. → not screenable from a resume
- ⚪ *preferred* — HPE will comply with all applicable laws related to employer use of arrest and conviction records, including l → not screenable from a resume
- ✅ *preferred* — We have become aware of an increase in fraudulent recruitment activities in which individuals impersonate our  → any of Security; found Security
- ⚪ *preferred* — All legitimate job opportunities will come through official company channels, and candidates are responsible f → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Nordson: Software Engineer 1 (California)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 1/1 met · avg match 0.83
- ✅ *basic* — BS degree in Computer Science, or in a BS Computer Science program. → degree found: B.S.
- ✅ *preferred* — Knowledge of C# and Python. Experience using GitHub CoPilot and other AI tools. Sound computer science backgro → needs Python, C# / .NET, AI-assisted development; found Python, AI-assisted development
- ⚪ *preferred* — Office environment. To perform this job successfully, an individual must be able to perform each essential dut → not screenable from a resume
- ⚪ *preferred* — The employee is regularly required to sit; use hands to finger, handle, or feel; and talk or hear, occasionall → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Trinzic: Junior Software Engineer (Other US)

**Workday mock: A** ✅ PASS · basic 6/6 met · preferred 2/2 met · avg match 1.00
- ✅ *basic* — Bachelor’s degree in Computer Engineering, Electrical Engineering or Aerospace Engineering → degree found: B.S.
- ✅ *basic* — 0–2 years of professional experience developing software for technical systems (experience can include interns → 0 years accepted
- ✅ *basic* — Programming experience in C#/C++ or Python → any of Python, C++, C# / .NET; found Python, C++
- ✅ *basic* — Experience developing software on Linux and Windows based systems → needs Linux; found Linux
- ✅ *basic* — Familiarity with PNT concepts (e.g., Global Navigation Satellite Systems (GNSSs), inertial navigation, timing, → any of Sensors / data acquisition; found Sensors / data acquisition
- ⚪ *basic* — Experience integrating software with complex systems, simulations, or external hardware components → not screenable from a resume
- ✅ *basic* — Ability to obtain and maintain a U.S. DoD security clearance → needs Security; found Security
- ⚪ *basic* — Participate in team technical interchange meetings to describe technical activities, progress, issues, improve → not screenable from a resume
- ✅ *preferred* — Academic or project experience with GPS/GNSS signal processing, navigation algorithms, or timing systems → any of Data structures & algorithms; found Data structures & algorithms
- ⚪ *preferred* — Strong verbal and written communications skills → not screenable from a resume
- ⚪ *preferred* — Experience with modeling, simulation, or digital twin environments → not screenable from a resume
- ✅ *preferred* — Familiarity with real-time or embedded systems → any of Performance / real-time, Embedded / firmware; found Embedded / firmware
- ⚪ *preferred* — Experience with HITL/SITL test architectures or laboratory integration → not screenable from a resume
- ⚪ *preferred* — Experience supporting DoD programs, laboratory R&D, or operational prototyping efforts → not screenable from a resume
- ⚪ *preferred* — KBR may offer bonuses, commissions, or other forms of compensation to certain job titles or levels, per intern → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **Relocation**

## AspenTech: Software Quality Engineer I (Other US)

**Workday mock: A** ✅ PASS · basic 5/5 met · preferred 4/6 met · avg match 0.86
- ✅ *basic* — Bachelor's degree in Computer Science, Software Engineering, Electrical Engineering, or related technical fiel → degree found: B.S.
- ✅ *basic* — 0-3 years’ work experience. → 0 years accepted
- ✅ *basic* — High level scripting skills (Python, Perl, Shell scripting). → needs Python, Bash / shell; found Python, Bash / shell
- ✅ *basic* — Proficient with Linux and Windows environments. → needs Linux; found Linux
- ⚪ *basic* — System Administration experience (small system or personal networks is great). → not screenable from a resume
- ✅ *basic* — Understanding of manual and/or automated testing best practices. → any of Testing; found Testing
- ⚪ *basic* — Innate desires to automate, monitor and continually improve everything in sight. → not screenable from a resume
- ❌ *preferred* — Experience with different database technologies (SQL, Cassandra, MongoDB). → needs SQL, MongoDB; found SQL
- ❌ *preferred* — Understanding of Configuration Management. → needs Configuration management; found none
- ✅ *preferred* — Knowledge of automation tool building and test automation frameworks. → needs Testing; found Testing
- ✅ *preferred* — Capability to maintain Windows/Linux/UNIX Servers. → needs Linux; found Linux
- ⚪ *preferred* — Experience in server virtualization, especially VMWare and VSphere. → not screenable from a resume
- ✅ *preferred* — General networking skills (Layer 2 & 3 switches, TCP/IP, SNMP, etc.). → needs Networking (TCP/IP, UDP); found Networking (TCP/IP, UDP)
- ✅ *preferred* — Experience with a source control system (CVS, Subversion, Git, etc.). → needs Git; found Git
- ⚪ *preferred* — AspenTech will only employ those who are legally authorized to work in the United States. This is not a positi → not screenable from a resume
- ⚪ *preferred* — This role is a valuable part of our Digital Grid Management team at AspenTech. Learn more about the team here: → not screenable from a resume
- ⚪ *preferred* — Together We Build the Utility of the Future | Digital Grid Management | AspenTech → not screenable from a resume
- ⚪ *preferred* — The salary range for this role is $79,500.00 - $99,400.00. This range represents what we in good faith believe → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## New York Life Insurance: Associate - Workforce Data & AI Engineer (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.87 = skills 1.00×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, REST APIs, LLMs, AI agents, Security, Testing, Code review, Debugging / failure diagnosis
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Brown & Brown: Junior HubSpot Developer (Other US)

**Workday mock: A** ✅ PASS · basic 8/8 met · preferred 2/2 met · avg match 1.00
- ✅ *basic* — Participate in testing, troubleshooting, defect resolution, and deployment support activities. → needs Testing; found Testing
- ✅ *basic* — Participate in Agile ceremonies, development planning, technical documentation and team knowledge-sharing acti → needs Agile; found Agile
- ✅ *basic* — Follow established coding standards, security requirements, development processes, and best practices when bui → needs Security; found Security
- ✅ *basic* — Foundational knowledge of JavaScript, HTML, CSS, and modern web development concepts and practices. → needs JavaScript, HTML, CSS; found JavaScript, HTML, CSS
- ✅ *basic* — Familiarity with source control tools such as Git. → any of Git; found Git
- ✅ *basic* — Basic understanding of APIs, web services, and client/server application concepts. → needs REST APIs; found REST APIs
- ✅ *basic* — Familiarity with TypeScript, React, C#/.NET, or other modern web technologies. (preferred) → any of TypeScript, C# / .NET, React; found TypeScript, React
- ✅ *basic* — Exposure to Agile development methodologies and modern software delivery practices. (preferred) → needs Agile; found Agile
- ⚪ *preferred* — Internship, academic, or professional experience with HubSpot CMS, WordPress, or other CMS platforms. (preferr → not screenable from a resume
- ✅ *preferred* — Familiarity with TypeScript, React, C#/.NET, or other modern web technologies. (preferred) → any of TypeScript, C# / .NET, React; found TypeScript, React
- ✅ *preferred* — Exposure to Agile development methodologies and modern software delivery practices. (preferred) → needs Agile; found Agile
- ⚪ *preferred* — HubSpot Academy certifications or related technical certifications. (preferred) → not screenable from a resume
- ⚪ *preferred* — Understanding of insurance business processes and industry-specific challenges (preferred) → not screenable from a resume
- ⚪ *preferred* — Beyond Benefits : Paid Time Off, Holidays, Preferred Partner Discounts and more. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## St Lukes Cataract: Software Developer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.69×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: TypeScript, SQL, React, REST APIs, CI/CD, Git, Testing, Code review
- Missing: C# / .NET, Azure, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Boeing: Entry-Level Software Engineer-Test & Verification (Other US)

**Workday mock: A** ✅ PASS · basic 3/3 met · preferred 4/4 met · avg match 1.00
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ✅ *basic* — Bachelor’s Degree → degree found: B.S.
- ✅ *basic* — Ability to obtain a U.S. Secret Security Clearance for which the U.S. Government requires U.S. Citizenship. Ab → needs Security; found Security
- ⚪ *basic* — Knowledge of tasking performed throughout engineering development lifecycle (requirements, design, software, t → not screenable from a resume
- ⚪ *basic* — Relocation assistance is not a negotiable benefit for this position. → not screenable from a resume
- ⚪ *basic* — This position must meet U.S. export control compliance requirements. To meet U.S. export control compliance re → not screenable from a resume
- ⚪ *basic* — This is not a Safety Sensitive Position. → not screenable from a resume
- ✅ *basic* — This position requires the ability to obtain a U.S. Security Clearance for which the U.S. Government requires  → any of Security; found Security
- ⚪ *basic* — Employer will not sponsor applicants for employment visa status. → not screenable from a resume
- ⚪ *basic* — This position is not contingent upon program award → not screenable from a resume
- ⚪ *basic* — Shift 1 (United States Of America) → not screenable from a resume
- ⚪ *basic* — Stay safe from recruitment fraud! The only way to apply for a position at Boeing is via our Careers website. L → not screenable from a resume
- ⚪ *basic* — Boeing Participates in E – Verify → not screenable from a resume
- ⚪ *basic* — E-Verify (Spanish and English) → not screenable from a resume
- ⚪ *basic* — Right to Work (Spanish and English) → not screenable from a resume
- ✅ *preferred* — Bachelor of Science degree from an accredited course of study in engineering, engineering technology (includes → 0 years accepted
- ✅ *preferred* — Ability to design and develop automation of software tests, execute automated tests, track results, manage tes → needs Testing; found Testing
- ⚪ *preferred* — Knowledge of implementation of software test frameworks, tools and simulations. Knowledge of internal and exte → not screenable from a resume
- ✅ *preferred* — Knowledge of software practices (e.g., configuration control, change management, problem reporting, software d → any of Observability / monitoring, Operating systems, Performance / real-time, Testing, Configuration management; found Observability / monitoring, Performance / real-time, Testing
- ⚪ *preferred* — Knowledge of test program design (e.g., design of experiments, test plan development, validation) → not screenable from a resume
- ⚪ *preferred* — Successful candidates for this job must satisfy the Company's Conflict of Interest (COI) assessment process. → not screenable from a resume
- ✅ *preferred* — Boeing is a Drug Free Workplace where post offer applicants and employees are subject to testing for marijuana → needs Testing; found Testing
- ⚪ *preferred* — To be considered for this position you will be required to complete a technical assessment as part of the sele → not screenable from a resume
- ⚪ *preferred* — At Boeing, we strive to deliver a Total Rewards package that will attract, engage and retain the top talent. E → not screenable from a resume
- ⚪ *preferred* — The Boeing Company also provides eligible employees with an opportunity to enroll in a variety of benefit prog → not screenable from a resume
- ⚪ *preferred* — The specific programs and options available to any given employee may vary depending on eligibility factors su → not screenable from a resume
- ⚪ *preferred* — Pay is based upon candidate experience and qualifications, as well as market and business considerations. → not screenable from a resume
- ⚪ *preferred* — Summary Pay Range: USD $ 66,300- $ 89,700 → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Visa sponsorship**; **On-site / in-office days**; **Relocation**

## KLA: Full Stack Software Engineer (Other US)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 4/4 met · avg match 0.96
- ✅ *basic* — Master's Level Degree and 0 years related work experience; Bachelor's Level Degree and related work experience → 0 years accepted
- ⚪ *basic* — We provide advanced inspection tools, metrology systems, process solutions, and computational analytics that m → not screenable from a resume
- ⚪ *basic* — Base Pay Range: $83,000.00 - $141,100.00 Annually&#xa;Primary Location: USA-MI-Ann Arbor-KLA → not screenable from a resume
- ⚪ *basic* — KLA’s total rewards package for employees may also include participation in performance incentive programs and → not screenable from a resume
- ⚪ *basic* — At KLA, our interviews seek to understand your individual skills, problem-solving approach and authentic think → not screenable from a resume
- ⚪ *basic* — KLA is proud to be an Equal Opportunity Employer. We will ensure that qualified individuals with disabilities  → not screenable from a resume
- ⚪ *basic* — For additional information, view the US Know Your Rights poster on the U.S. Equal Employment Opportunity Commi → not screenable from a resume
- ⚪ *preferred* — Strong communication skills, with the ability to work effectively with cross-functional teams. → not screenable from a resume
- ⚪ *preferred* — Problem solver with ability to distill requirements and design solutions for business problems. → not screenable from a resume
- ⚪ *preferred* — Motivated to learn new skills independently and do experiments → not screenable from a resume
- ✅ *preferred* — Experience developing cloud native applications using Docker, Kubernetes. → needs Docker / containers, Kubernetes; found Docker / containers, Kubernetes
- ✅ *preferred* — Experience developing UI using web technologies HTML, CSS, JavaScript, Angular, React, etc. → needs JavaScript, HTML, CSS, React, Angular; found JavaScript, HTML, CSS, React
- ✅ *preferred* — Understanding of remote access protocols, VPNs, and security best practices → needs Security; found Security
- ✅ *preferred* — Experience with Agile, Clean Code and XP software development practices → needs Agile; found Agile
- ⚪ *preferred* — Experience using artificial intelligence to accelerate software engineering delivery → not screenable from a resume
- ⚪ *preferred* — Interns are eligible for some of the benefits listed. Our pay ranges are determined by role, level, and locati → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**
