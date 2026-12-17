# Mock ATS results: resumes for 2026-12-17

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**27/31 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_RedHawkTechnologies.pdf](Justin_Resume_RedHawkTechnologies.pdf) | AI Engineer Entry Level (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Microsoft.pdf](Justin_Resume_Microsoft.pdf) | Software Engineer Security (Seattle) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Disco.pdf](Justin_Resume_Disco.pdf) | Junior AI Product Engineer (New York) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Gauntlet.pdf](Justin_Resume_Gauntlet.pdf) | Software Engineer – Early Career (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_MatchPointSolutions.pdf](Justin_Resume_MatchPointSolutions.pdf) | Platform Software Engineer (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_BoozAllenHamilton.pdf](Justin_Resume_BoozAllenHamilton.pdf) | AI/ML Engineer (Other US) | Workday | C | ❌ |
| [Justin_Resume_BoozAllenHamilton.pdf](Justin_Resume_BoozAllenHamilton.pdf) | Full Stack Developer (Other US) | Workday | A | ✅ |
| [Justin_Resume_CGI.pdf](Justin_Resume_CGI.pdf) | Software Developer – AI Forward Team - Entry Level (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_BlueOps.pdf](Justin_Resume_BlueOps.pdf) | Jr Autonomy and Applied AI Software Engineer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Medtronic.pdf](Justin_Resume_Medtronic.pdf) | Software Development Engineer I in Test - SDET- Onsite (Other US) | Workday | A | ✅ |
| [Justin_Resume_Wiley.pdf](Justin_Resume_Wiley.pdf) | Associate Software Engineer - Build & Release Engineer (Remote) | Workday | A | ✅ |
| [Justin_Resume_SherwinWilliams.pdf](Justin_Resume_SherwinWilliams.pdf) | Associate Full Stack Application Developer - Industrial Automation (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_RepublicServices.pdf](Justin_Resume_RepublicServices.pdf) | Full Stack Engineer 1 (Remote) | Workday | A | ✅ |
| [Justin_Resume_Trimble.pdf](Justin_Resume_Trimble.pdf) | AI Agentic Software Engineer (Other US) | Workday | Ungraded | ❌ |
| [Justin_Resume_CLEAR.pdf](Justin_Resume_CLEAR.pdf) | Data Engineer 1 (New York) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Infosys.pdf](Justin_Resume_Infosys.pdf) | GenAI Engineer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_JeffreyMConsulting.pdf](Justin_Resume_JeffreyMConsulting.pdf) | Applied AI Engineer - Forward Deployed (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_MultiplyLabs.pdf](Justin_Resume_MultiplyLabs.pdf) | Software Engineer - Planning (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_TransPerfect.pdf](Justin_Resume_TransPerfect.pdf) | Junior Frontend Engineer (Only Open in Myrtle Beach) (Other US) | Workday | C | ❌ |
| [Justin_Resume_CoorsTek.pdf](Justin_Resume_CoorsTek.pdf) | Data Engineer 1 (Other US) | Workday | A | ✅ |
| [Justin_Resume_PekinInsurance.pdf](Justin_Resume_PekinInsurance.pdf) | Data Engineer I (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_NorthropGrumman.pdf](Justin_Resume_NorthropGrumman.pdf) | AI Software Engineer (Remote) | Workday | A | ✅ |
| [Justin_Resume_Symbotic.pdf](Justin_Resume_Symbotic.pdf) | New Grad: Software Engineer, Integrated Testing (Other US) | Workday | A | ✅ |
| [Justin_Resume_SparksoftCorporation.pdf](Justin_Resume_SparksoftCorporation.pdf) | Machine Learning (ML) Engineer (Remote) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Security Engineer, Access Control and Secrets… (Seattle) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Security Engineer, Access Control and Secrets (Starlink)  (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_MiniMed.pdf](Justin_Resume_MiniMed.pdf) | Software Engineer I - Mobile Apps (California) | Workday | Ungraded | ❌ |
| [Justin_Resume_Wellmark.pdf](Justin_Resume_Wellmark.pdf) | Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Oddball.pdf](Justin_Resume_Oddball.pdf) | Front End Accessibility Engineer (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_SDIPresence.pdf](Justin_Resume_SDIPresence.pdf) | Junior Data Engineer (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Stuller.pdf](Justin_Resume_Stuller.pdf) | Digital Systems Engineer (Other US) | Greenhouse | Good Match | ✅ |

## Red Hawk Technologies: AI Engineer Entry Level (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.82 = skills 0.88×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, SQL, REST APIs, Git, Observability / monitoring, LLMs, RAG, AI agents, LangGraph, MCP, Vector DB, Claude, AI-assisted development, Code review, Debugging / failure diagnosis
- Missing: Ruby, OpenAI API  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## Microsoft: Software Engineer Security (Seattle)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.83 = skills 0.82×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, C++, C, Observability / monitoring, Security, Testing, Debugging / failure diagnosis
- Missing: C# / .NET, Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Disco: Junior AI Product Engineer (New York)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, SQL, REST APIs, AI agents, MCP, Evals, Claude, AI-assisted development, Testing
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## Gauntlet: Software Engineer – Early Career (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.82×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, C++, SQL, React, REST APIs, AWS, GCP, Docker / containers, Kubernetes, CI/CD, Observability / monitoring, LLMs, AI agents, AI-assisted development, Distributed systems, Data structures & algorithms, Security, Testing
- Missing: Go, Rust, Terraform, System design  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Match Point Solutions: Platform Software Engineer (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.77 = skills 0.73×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, Bash / shell, AWS, GCP, Docker / containers, Kubernetes, CI/CD, GitHub Actions, Git, Linux, Observability / monitoring, Networking (TCP/IP, UDP), Security
- Missing: Go, Azure, Terraform, Operating systems, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Booz Allen Hamilton: AI/ML Engineer (Other US)

**Workday mock: C** ❌ FAIL · basic 8/9 met · preferred 0/0 met · avg match 0.89
- ⚪ *basic* — Experience developing software, academic projects, internships, or research involving data analysis, machine l → not screenable from a resume
- ⚪ *basic* — Experience using common data science libraries, including Pandas, NumPy, or Scikit-learn → not screenable from a resume
- ⚪ *basic* — Knowledge of machine learning fundamentals, including supervised and unsupervised learning, model evaluation,  → not screenable from a resume
- ✅ *basic* — Knowledge of programming languages such as Python → any of Python; found Python
- ⚪ *basic* — Ability to analyze datasets, identify patterns, and translate business or technical requirements into AI/ML so → not screenable from a resume
- ⚪ *basic* — Ability to develop, test, debug, and document code in a collaborative team environment → not screenable from a resume
- ⚪ *basic* — Ability to communicate technical concepts and findings to both technical and non-technical stakeholders → not screenable from a resume
- ✅ *basic* — Bachelor's degree in Computer Science, Data Science, Artificial Intelligence, Software Engineering, Mathematic → degree found: B.S.
- ⚪ *basic* — Experience building, training, tuning, or deploying machine learning models in academic, personal, open-source → not screenable from a resume
- ✅ *basic* — Experience working with cloud platforms such as Microsoft Azure, AWS, or Databricks → any of AWS, Azure; found AWS
- ✅ *basic* — Experience with MLOps practices, including model deployment, monitoring, version control, CI/CD pipelines, or  → any of Docker / containers, CI/CD, Git, Observability / monitoring, Configuration management; found Docker / containers, CI/CD, Git, Observability / monitoring
- ✅ *basic* — Knowledge of deep learning frameworks such as TensorFlow, PyTorch, or Keras → any of PyTorch, TensorFlow; found PyTorch
- ✅ *basic* — Knowledge of generative AI, large language models (LLMs), prompt engineering, retrieval-augmented generation ( → any of LLMs, RAG, AI agents, Prompt engineering; found LLMs, RAG, AI agents
- ⚪ *basic* — Ability to develop data pipelines and work with structured and unstructured data sources → not screenable from a resume
- ❌ *basic* — Master's degree in Computer Science, Artificial Intelligence, Data Science, Machine Learning, or a related fie → asks for MS/PhD
- ✅ *basic* — AI, machine learning, cloud computing, or data science certification, such as Microsoft Azure AI Engineer Asso → any of AWS, Azure; found AWS
- ✅ *basic* — Applicants selected will be subject to a security investigation and may need to meet eligibility requirements  → needs Security; found Security
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **On-site / in-office days**

## Booz Allen Hamilton: Full Stack Developer (Other US)

**Workday mock: A** ✅ PASS · basic 7/7 met · preferred 0/0 met · avg match 1.00
- ⚪ *basic* — Experience designing, modifying, developing, writing, and implementing software programming applications → not screenable from a resume
- ✅ *basic* — Experience with Agile methodology, extreme programming, software engineering, product management, or software  → any of Agile; found Agile
- ⚪ *basic* — Experience creating solutions to complex problems using object-oriented programming → not screenable from a resume
- ✅ *basic* — Experience using Git, GitHub, and Docker → needs Docker / containers, Git; found Docker / containers, Git
- ✅ *basic* — Knowledge of Data Structures and Database Design, including SQL → needs SQL, Data structures & algorithms; found SQL, Data structures & algorithms
- ⚪ *basic* — Ability to use back-end and front-end languages to develop complete solutions → not screenable from a resume
- ✅ *basic* — 1+ years of experience in software engineering → asks 1+ yrs; resume shows 2.5 yrs total
- ✅ *basic* — Experience with Java, Python, C#, C, C++, .NET, JavaScript, React, NodeJS, PHP, or Drupal → any of Python, Java, JavaScript, C++, C, C# / .NET, React, Node.js; found Python, Java, JavaScript, C++, C, React, Node.js
- ⚪ *basic* — Experience using back-end and front-end languages to develop complete solutions → not screenable from a resume
- ⚪ *basic* — Ability to write source code for new applications or generate and enhance code samples for existing applicatio → not screenable from a resume
- ⚪ *basic* — Ability to acquire client requirements and resolve workflow problems through automation optimization → not screenable from a resume
- ✅ *basic* — Ability to work with automated testing tools to perform testing and maintenance → needs Testing; found Testing
- ✅ *basic* — Applicants selected will be subject to a security investigation and may need to meet eligibility requirements  → needs Security; found Security
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **On-site / in-office days**

## CGI: Software Developer – AI Forward Team - Entry Level (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.70 = skills 0.76×0.6 + title 0.20×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, JavaScript, C++, SQL, REST APIs, Git, AI-assisted development, Security, Testing, Code review
- Missing: C# / .NET, CUDA, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Visa sponsorship**

## Blue Ops: Jr Autonomy and Applied AI Software Engineer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.77 = skills 0.78×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, REST APIs, Docker / containers, CI/CD, Git, Linux, Observability / monitoring, Evals, PyTorch, Data structures & algorithms, Networking (TCP/IP, UDP), Testing, Code review, Embedded / firmware, Sensors / data acquisition, Debugging / failure diagnosis
- Missing: Fine-tuning, TensorFlow, CUDA, ROS, Hardware test / instrumentation, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Visa sponsorship**

## Medtronic: Software Development Engineer I in Test - SDET- Onsite (Other US)

**Workday mock: A** ✅ PASS · basic 2/2 met · preferred 4/5 met · avg match 0.86
- ✅ *basic* — Bachelor's degree and 0+ years of experience required → 0 years accepted
- ⚪ *basic* — The above statements are intended to describe the general nature and level of work being performed by employee → not screenable from a resume
- ⚪ *basic* — The physical demands described within the Responsibilities section of this job description are representative  → not screenable from a resume
- ⚪ *basic* — U.S. Work Authorization & Sponsorship → not screenable from a resume
- ⚪ *basic* — At Medtronic, we are committed to fostering an environment where employees can thrive and make a meaningful im → not screenable from a resume
- ⚪ *basic* — We are aware of phishing scams targeting job seekers. Please keep the following in mind: → not screenable from a resume
- ⚪ *basic* — Apply only through official Medtronic channels. All legitimate Medtronic recruiting communications come from a → not screenable from a resume
- ✅ *basic* — Medtronic will never ask for payment or sensitive personal information (such as bank account or Social Securit → any of Security; found Security
- ⚪ *basic* — If you receive a suspicious message claiming to be from Medtronic, do not respond, click links, or open attach → not screenable from a resume
- ⚪ *basic* — If you have any questions, concerns regarding the authenticity of a communication alleged to have been made by → not screenable from a resume
- ❌ *preferred* — JUnit development experience. → needs JUnit / TestNG; found none
- ⚪ *preferred* — Appium development experience. → not screenable from a resume
- ✅ *preferred* — Experience developing and executing automated software tests. → needs Testing; found Testing
- ⚪ *preferred* — Experience authoring and reviewing software test documentation. → not screenable from a resume
- ✅ *preferred* — Experience with Continuous Integration and Continuous Deployment (CI/CD) tools and practices. → needs CI/CD; found CI/CD
- ✅ *preferred* — Experience using Agile software development methodologies. → needs Agile; found Agile
- ⚪ *preferred* — Experience in regulated software development environments, including medical device development. → not screenable from a resume
- ✅ *preferred* — For Baccalaureate degrees earned outside of the United States, a degree that satisfies the requirements of 8 C → degree found: B.S.
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## Wiley: Associate Software Engineer - Build & Release Engineer (Remote)

**Workday mock: A** ✅ PASS · basic 4/4 met · preferred 2/2 met · avg match 1.00
- ✅ *basic* — Bachelor’s degree in computer science, Software Engineering, Computer Engineering, or a related field, or equi → degree found: B.S.
- ✅ *basic* — Foundational programming skills, preferably in C++ . → needs C++; found C++
- ✅ *basic* — Understanding software development and debugging concepts. → needs Debugging / failure diagnosis; found Debugging / failure diagnosis
- ✅ *basic* — Familiarity with source control such as SVN and Git/GitHub . → any of Git; found Git
- ⚪ *basic* — Strong analytical, troubleshooting, and problem-solving skills. → not screenable from a resume
- ⚪ *basic* — Attention to detail and an interest in understanding how complex software products are built and delivered. → not screenable from a resume
- ⚪ *basic* — Ability to collaborate effectively and clearly communicate technical issues. → not screenable from a resume
- ⚪ *basic* — Strong desire to learn and progressively take ownership of technical processes. → not screenable from a resume
- ⚪ *preferred* — Exposure to one or more of the following is beneficial, but not required : → not screenable from a resume
- ⚪ *preferred* — Microsoft Visual Studio and Windows development → not screenable from a resume
- ✅ *preferred* — C++ development and debugging → needs C++, Debugging / failure diagnosis; found C++, Debugging / failure diagnosis
- ⚪ *preferred* — Windows installers, DLLs, and application deployment → not screenable from a resume
- ✅ *preferred* — PowerShell, Python, or other scripting/automation → any of Python; found Python
- ⚪ *preferred* — Scientific software, scientific data, chemistry, cheminformatics, or spectroscopy → not screenable from a resume
- ⚪ *preferred* — Initially, you will work closely with experienced team members to learn our software, tools, and release proce → not screenable from a resume
- ⚪ *preferred* — We power infinite possibilities. → not screenable from a resume
- ⚪ *preferred* — For more than 200 years, we've transformed knowledge into discoveries that shape the world. Today, our global  → not screenable from a resume
- ⚪ *preferred* — We're not just observers of progress. We're the ones accelerating scientific breakthroughs, advancing learning → not screenable from a resume
- ⚪ *preferred* — Here, your talent matters. Your ideas have room to grow. And your work creates breakthroughs that can change e → not screenable from a resume
- ⚪ *preferred* — Wiley is an equal opportunity/affirmative action employer. We evaluate all qualified applicants and treat all  → not screenable from a resume
- ⚪ *preferred* — We are proud that our workplace promotes continual learning and internal mobility. We offer meeting-free Frida → not screenable from a resume
- ⚪ *preferred* — We are committed to fair, transparent pay, and we strive to provide competitive compensation in addition to a  → not screenable from a resume
- ⚪ *preferred* — When applying, please attach your resume/CV to be considered. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Sherwin-Williams: Associate Full Stack Application Developer - Industrial Automation (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.70 = skills 0.83×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, CI/CD, Git
- Missing: Ruby  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Republic Services: Full Stack Engineer 1 (Remote)

**Workday mock: A** ✅ PASS · basic 3/3 met · preferred 0/0 met · avg match 1.00
- ✅ *basic* — Experience with agile scrum software development methodologies. → needs Agile; found Agile
- ✅ *basic* — Experience in all aspects of the software development lifecycle: design, functional and technical requirements → needs Testing, Debugging / failure diagnosis; found Testing, Debugging / failure diagnosis
- ✅ *basic* — 0 - 2 years experience in software development, information systems, or equivalent technical environment. → 0 years accepted
- ⚪ *basic* — This role is primarily remote; however, candidates should be located within commuting distance of our Phoenix, → not screenable from a resume
- ⚪ *basic* — Please note, this position is not sponsorship eligible. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## Trimble: AI Agentic Software Engineer (Other US)

**Workday mock: Ungraded** ❌ FAIL · basic 0/0 met · preferred 0/0 met · avg match 0.00
- ⚪ *basic* — Travel Requirement: 5 to 10% → not screenable from a resume
- ⚪ *basic* — At Trimble, we're not just a company that "does good"—we are a team dedicated to making a tangible, positive R → not screenable from a resume
- ⚪ *basic* — You'll work on projects that truly matter: Our purpose-driven culture means you'll be helping to build and del → not screenable from a resume
- ⚪ *basic* — Collaborate with like-minded people: Our strong internal culture is a "hidden gem." You will work with a colla → not screenable from a resume
- ⚪ *basic* — Be an owner: Trimble thrives on individuals who take initiative and embrace ownership. You'll find an entrepre → not screenable from a resume
- ⚪ *basic* — Compensation:  Trimble provides the following compensation range and general description of other compensation → not screenable from a resume
- ⚪ *basic* — $78,400.00–$107,900.00 Pay Rate Type → not screenable from a resume
- ⚪ *preferred* — Active contributions to open-source or personal GitHub repositories. → not screenable from a resume
- ⚪ *preferred* — Exposure to cloud infrastructure, microservices architecture, or Trimble platform standards (such as TID, EMS, → not screenable from a resume
- ⚪ *preferred* — Location: Westminster, CO, Hybrid (4+ days in office per week) → not screenable from a resume
- ⚪ *preferred* — Bonus Eligible? → not screenable from a resume
- ⚪ *preferred* — No Commission Eligible? → not screenable from a resume
- ⚪ *preferred* — Benefits:   Trimble offers comprehensive core benefits that include Medical, Dental, Vision, Life, Disability, → not screenable from a resume
- ⚪ *preferred* — How to Apply: Please submit an online application for this position by clicking on one of the Apply buttons lo → not screenable from a resume
- ⚪ *preferred* — At Trimble, we are committed to fostering a diverse, inclusive, and equitable workplace where everyone can thr → not screenable from a resume
- ⚪ *preferred* — Our mission to transform the way the world works starts with transforming how we work together. By actively li → not screenable from a resume
- ⚪ *preferred* — Interactive US map containing lists of federal and state-specific labor law posters . → not screenable from a resume
- ⚪ *preferred* — If you need assistance or would like to request an accommodation in connection with the application process, p → not screenable from a resume
- ⚪ *preferred* — Similar jobs Software Engineer jobs in the United States 19829 Software Engineer jobs in Denver 347 Software E → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## CLEAR: Data Engineer 1 (New York)

**Greenhouse mock: Good Match** ✅ PASS · match 0.73 = skills 0.71×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, Git, Testing, Debugging / failure diagnosis
- Missing: Snowflake, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Infosys: GenAI Engineer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.73 = skills 0.71×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, React, REST APIs, AWS, Kubernetes, CI/CD, GitHub Actions, Observability / monitoring, LLMs, RAG, AI agents, LangGraph, Vector DB, Prompt engineering, PyTorch, AI-assisted development, Data structures & algorithms, Testing, Agile
- Missing: Angular, GraphQL, Azure, Terraform, LangChain, Fine-tuning, OpenAI API, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Relocation**

## JeffreyM Consulting: Applied AI Engineer - Forward Deployed (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.77 = skills 0.87×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, PostgreSQL, LLMs, AI agents, Evals, AI-assisted development
- Missing: Go  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Multiply Labs: Software Engineer - Planning (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 1.00×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, AI-assisted development, Data structures & algorithms
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## TransPerfect: Junior Frontend Engineer (Only Open in Myrtle Beach) (Other US)

**Workday mock: C** ❌ FAIL · basic 4/6 met · preferred 0/0 met · avg match 0.83
- ✅ *basic* — We operate more like a startup embedded inside a global company , which means we move fast, figure things out  → needs Embedded / firmware; found Embedded / firmware
- ❌ *basic* — Collaborate and shape frontend architecture decisions (React / Next.js) → needs React, Next.js; found React
- ❌ *basic* — React / Next.js (you’ve built and deployed projects) → needs React, Next.js; found React
- ✅ *basic* — TypeScript: you understand the why of types → needs TypeScript; found TypeScript
- ✅ *basic* — Modern CSS: Experience with Tailwind and/or MUI (we use both) → any of CSS; found CSS
- ✅ *basic* — A portfolio/Git account that shows you’ve built things → needs Git; found Git
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## CoorsTek: Data Engineer 1 (Other US)

**Workday mock: A** ✅ PASS · basic 2/2 met · preferred 1/1 met · avg match 1.00
- ✅ *basic* — Bachelor's degree in Computer Science, Data Engineering, Software Engineering, Information Systems, Industrial → degree found: B.S.
- ✅ *basic* — Experience with MLFlow, SQL and Python through coursework, internships, projects, or professional work. → any of Python, SQL; found Python, SQL
- ⚪ *basic* — Strong analytical, problem-solving, and communication skills. → not screenable from a resume
- ⚪ *basic* — Ability to learn manufacturing processes and work in a collaborative environment. → not screenable from a resume
- ✅ *preferred* — Experience with Databricks, PySpark, Azure, Git, or cloud-based data platforms. → any of Spark, Azure, Git; found Git
- ⚪ *preferred* — Internship, co-op, research, or project work involving data engineering, analytics, or software development. → not screenable from a resume
- ⚪ *preferred* — Exposure to manufacturing or industrial data environments. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## Pekin Insurance: Data Engineer I (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.71 = skills 0.69×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, REST APIs, Observability / monitoring, Security, Testing, Agile, Debugging / failure diagnosis
- Missing: Airflow, Snowflake, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Northrop Grumman: AI Software Engineer (Remote)

**Workday mock: A** ✅ PASS · basic 5/5 met · preferred 4/4 met · avg match 1.00
- ✅ *basic* — Bachelor’s degree with 2 years of relevant experience in software engineering, computer science, artificial in → 0 years accepted
- ✅ *basic* — Proficiency in developing software using Python or another object-oriented programming language. → any of Python; found Python
- ✅ *basic* — Experience with software-engineering fundamentals, including modular design, source control, debugging, automa → needs Testing, Code review, Debugging / failure diagnosis; found Testing, Code review, Debugging / failure diagnosis
- ✅ *basic* — Experience developing or integrating APIs, backend services, data pipelines, or software applications. → any of REST APIs; found REST APIs
- ✅ *basic* — Foundational knowledge of artificial intelligence, machine learning, generative AI, natural language processin → any of LLMs; found LLMs
- ⚪ *basic* — Experience working with both structured and unstructured data. → not screenable from a resume
- ⚪ *basic* — Ability to translate defined business or technical requirements into working software. → not screenable from a resume
- ⚪ *basic* — Ability to independently plan and execute well-scoped work, identify technical issues, communicate risks, and  → not screenable from a resume
- ✅ *preferred* — Experience developing applications using large language models or other generative AI technologies. → any of LLMs; found LLMs
- ✅ *preferred* — Experience with one or more of the following: retrieval-augmented generation, embeddings, vector search, promp → any of RAG, AI agents, Vector DB, Embeddings; found RAG, AI agents, Vector DB
- ✅ *preferred* — Experience applying machine learning algorithms to structures and unstructured data to solve complex business  → needs Data structures & algorithms; found Data structures & algorithms
- ✅ *preferred* — Familiarity with cloud computing environments, preferably AWS, and CI/CD practices, and containerized applicat → needs AWS, Docker / containers, CI/CD; found AWS, Docker / containers, CI/CD
- ⚪ *preferred* — Strong interpersonal, written, and verbal communication skills, with the ability to collaborate across enginee → not screenable from a resume
- ⚪ *preferred* — We offer flexible work arrangements, phenomenal learning opportunities, exposure to a wide variety of projects → not screenable from a resume
- ⚪ *preferred* — Depending on the position, employees may be eligible for overtime, shift differential, and a discretionary bon → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Relocation**

## Symbotic: New Grad: Software Engineer, Integrated Testing (Other US)

**Workday mock: A** ✅ PASS · basic 3/3 met · preferred 0/0 met · avg match 1.00
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ✅ *basic* — Bachelor's degree in Electrical Engineering, Mechanical Engineering, Computer Engineering, or a related techni → degree found: B.S.
- ⚪ *basic* — Experience troubleshooting integrated hardware and software systems using scripting, log parsing, and data ana → not screenable from a resume
- ✅ *basic* — Programming and scripting experience with tools and languages such as C++, Python, Perl, MATLAB, Bash, and Lin → any of Python, C++, Bash / shell, Linux; found Python, C++, Bash / shell, Linux
- ⚪ *basic* — Hands-on experience working with mechatronic systems, including stepper or servo motors, actuators, controller → not screenable from a resume
- ✅ *basic* — Strong analytical and problem-solving skills with the ability to investigate system data, identify root causes → needs Debugging / failure diagnosis; found Debugging / failure diagnosis
- ⚪ *basic* — Up to 10% of travel may be required. Employees must have a valid driver's license and the ability to drive and → not screenable from a resume
- ⚪ *basic* — Employees may be required to use a personal credit card for business travel expenses, which are reimbursed bas → not screenable from a resume
- ⚪ *basic* — Symbotic is an automation technology leader reimagining the supply chain with its end-to-end, AI-powered robot → not screenable from a resume
- ⚪ *basic* — We are a community of innovators, collaborators and pioneers who embrace our differences, because we know uniq → not screenable from a resume
- ⚪ *basic* — We do not discriminate based on race, color, ethnicity, ancestry, religion, sex, national origin, sexual orien → not screenable from a resume
- ⚪ *basic* — The base range for this position in the posted location is $93,000.00 - $136,400.00 however, base pay offered  → not screenable from a resume
- ⚪ *preferred* — Experience with robotics, motion control equipment, or material handling systems is preferred. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Sparksoft Corporation: Machine Learning (ML) Engineer (Remote)

**Greenhouse mock: Good Match** ✅ PASS · match 0.70 = skills 0.72×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, CI/CD, LLMs, AI agents, PyTorch, Claude, AI-assisted development, Security, Testing, Code review
- Missing: Spark, Snowflake, Azure, TensorFlow  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**

## SpaceX: Software Security Engineer, Access Control and Secrets… (Seattle)

**Greenhouse mock: Good Match** ✅ PASS · match 0.76 = skills 0.83×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, Distributed systems, Networking (TCP/IP, UDP), Security
- Missing: Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## SpaceX: Software Security Engineer, Access Control and Secrets (Starlink)  (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.76 = skills 0.83×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 2 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, Distributed systems, Networking (TCP/IP, UDP), Security
- Missing: Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## MiniMed: Software Engineer I - Mobile Apps (California)

**Workday mock: Ungraded** ❌ FAIL · basic 0/0 met · preferred 2/2 met · avg match 1.00
- ⚪ *basic* — The above statements are intended to describe the general nature and level of work being performed by employee → not screenable from a resume
- ⚪ *basic* — The physical demands described within the Responsibilities section of this job description are representative  → not screenable from a resume
- ✅ *preferred* — Knowledge of mobile application security (Cert pinning, TLS, SSL) → needs Security; found Security
- ✅ *preferred* — Have a deep understanding and experience working with Bluetooth Low Energy (BLE) → needs Device communication (serial/BLE/I2C); found Device communication (serial/BLE/I2C)
- ⚪ *preferred* — Experience in cross-platform technologies such as Flutter → not screenable from a resume
- ⚪ *preferred* — Experience creating and maintaining documentation for software systems such as design documents, class diagram → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Wellmark: Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.81×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: Java, TypeScript, C++, SQL, Node.js, Agile, Debugging / failure diagnosis
- Missing: C# / .NET, Angular  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Oddball: Front End Accessibility Engineer (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.80 = skills 0.92×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: JavaScript, HTML, CSS, Claude, AI-assisted development, Security, Code review, Agile
- Missing: C# / .NET  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## SDI Presence: Junior Data Engineer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.79 = skills 0.82×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: C, SQL, REST APIs, AWS, Security, Agile
- Missing: Azure  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Stuller: Digital Systems Engineer (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.67 = skills 0.68×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks 1 yrs; resume 2.5 yrs from job dates)
- Matched: SQL, React, REST APIs, Agile
- Missing: C# / .NET, GraphQL  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**
