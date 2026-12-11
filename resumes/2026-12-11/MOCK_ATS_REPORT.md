# Mock ATS results: resumes for 2026-12-11

Each resume is graded by a mock of the ATS its job is posted on (Workday for myworkdayjobs.com links, Greenhouse for everything else). How the mocks work and which numbers are guesses: top of `scripts/mock_ats.py`. Research: project docs `workday-ats-research.md` and `greenhouse-ats-research.md`.

**20/29 pass.**

| Resume | Job | ATS | Result | Pass |
|---|---|---|---|---|
| [Justin_Resume_BroadviewFederalCreditUnion.pdf](Justin_Resume_BroadviewFederalCreditUnion.pdf) | AI Context Engineer (New York) | Workday | C | ❌ |
| [Justin_Resume_CyberneticLabs.pdf](Justin_Resume_CyberneticLabs.pdf) | Software Engineer New Grad - Product (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_CyberneticLabs.pdf](Justin_Resume_CyberneticLabs.pdf) | Forward Deployed Engineer New Grad (California) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Visa.pdf](Justin_Resume_Visa.pdf) | Software Engineer, Agentic Developer(Junior level) (Other US) | Workday | D | ❌ |
| [Justin_Resume_Microsoft.pdf](Justin_Resume_Microsoft.pdf) | Software Engineer - Engineering Operations (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_ToplinePro.pdf](Justin_Resume_ToplinePro.pdf) | Software Engineer - Associate (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_ChartaHealth.pdf](Justin_Resume_ChartaHealth.pdf) | Software Engineer (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_ZotecPartners.pdf](Justin_Resume_ZotecPartners.pdf) | Software Engineer 1 (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Entrust.pdf](Justin_Resume_Entrust.pdf) | AI Software Developer 1 (Other US) | Workday | A | ✅ |
| [Justin_Resume_Entrust.pdf](Justin_Resume_Entrust.pdf) | Software Developer 1 (Other US) | Workday | A | ✅ |
| [Justin_Resume_GeneralDynamicsMissionSystems.pdf](Justin_Resume_GeneralDynamicsMissionSystems.pdf) | Software Engineer - Entry Level for Crypto and Cross Domain Solutions (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_MayoClinic.pdf](Justin_Resume_MayoClinic.pdf) | Associate AI/ML Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Oracle.pdf](Justin_Resume_Oracle.pdf) | Application Software Engineer 1 (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_LibertyUniversity.pdf](Justin_Resume_LibertyUniversity.pdf) | Software Developer 1 (Remote) | Workday | C | ❌ |
| [Justin_Resume_SusquehannaInternationalGroup.pdf](Justin_Resume_SusquehannaInternationalGroup.pdf) | New Grad: Associate Linux/Windows Engineer (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Accenture.pdf](Justin_Resume_Accenture.pdf) | Application Developer Springboot Java (Other US) | Workday | Ungraded | ❌ |
| [Justin_Resume_Salesforce.pdf](Justin_Resume_Salesforce.pdf) | Site Reliability Engineer - Gov Cloud (Seattle) | Workday | A | ✅ |
| [Justin_Resume_Gauntlet.pdf](Justin_Resume_Gauntlet.pdf) | Quant Developer - Early Career (Remote) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Cohere.pdf](Justin_Resume_Cohere.pdf) | Forward Deployed Engineer, Agentic Platform (California) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_Citi.pdf](Justin_Resume_Citi.pdf) | Forward Deployed AI Engineer - Mortgage - Officer (New York) | Workday | C | ❌ |
| [Justin_Resume_Citi.pdf](Justin_Resume_Citi.pdf) | Forward Deployed AI Engineer - Credit - Officer (New York) | Workday | C | ❌ |
| [Justin_Resume_Amentum.pdf](Justin_Resume_Amentum.pdf) | Early Career Flight Software Requirements Engineer - Flight Software - Requirements Engineer (Other US) | Workday | C | ❌ |
| [Justin_Resume_L3Harris.pdf](Justin_Resume_L3Harris.pdf) | Engineering Aide / Software Engineering (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_TorchTechnologies.pdf](Justin_Resume_TorchTechnologies.pdf) | Entry-Level Systems Engineer/Analyst (Other US) | Workday | A | ✅ |
| [Justin_Resume_NXPSemiconductors.pdf](Justin_Resume_NXPSemiconductors.pdf) | HPC/Linux DevOps Engineer (Other US) | Workday | C | ❌ |
| [Justin_Resume_AppianCorporation.pdf](Justin_Resume_AppianCorporation.pdf) | Software Engineer II - Customer Networking (Other US) | Greenhouse | Good Match | ✅ |
| [Justin_Resume_Uniphore.pdf](Justin_Resume_Uniphore.pdf) | Software Engineer (California) | Workday | C | ❌ |
| [Justin_Resume_UrsaMajor.pdf](Justin_Resume_UrsaMajor.pdf) | Software Engineer - Additive Manufacturing (Other US) | Greenhouse | Strong Match | ✅ |
| [Justin_Resume_WoongjinInc.pdf](Justin_Resume_WoongjinInc.pdf) | Mid. Software Engineer (Other US) | Greenhouse | Strong Match | ✅ |

## Broadview Federal Credit Union: AI Context Engineer (New York)

**Workday mock: C** ❌ FAIL · basic 5/6 met · preferred 12/12 met · avg match 0.96
- ✅ *basic* — Bachelor's degree in Computer Science, Information Systems, Data Science, or a related field, or equivalent pr → degree found: B.S.
- ✅ *basic* — 0–2 years of experience in software engineering, data engineering, or applied AI (internships, co-ops, and sub → 0 years accepted
- ✅ *basic* — Working proficiency in Python, including calling REST APIs and handling JSON. → needs Python, REST APIs; found Python, REST APIs
- ✅ *basic* — Hands-on experience using at least one large language model API (e.g., OpenAI, Anthropic, Google, or an open-w → any of REST APIs, LLMs, OpenAI API; found REST APIs, LLMs
- ❌ *basic* — Basic understanding of how LLMs use context: prompts, context windows, tokens, embeddings, and retrieval. → needs LLMs, Embeddings; found LLMs
- ✅ *basic* — Familiarity with SQL and with one cloud platform (OCI, AWS, Azure, or GCP). → any of SQL, AWS, GCP, Azure; found SQL, AWS, GCP
- ⚪ *basic* — Clear written communication; able to document what you built and why. → not screenable from a resume
- ✅ *preferred* — A project that built a RAG app, chatbot, or AI agent over real documents (link to a repo or demo). → any of RAG, AI agents; found RAG, AI agents
- ✅ *preferred* — Experience with a vector database or vector search feature. → any of Vector DB; found Vector DB
- ✅ *preferred* — Exposure to MCP servers, function calling, or agent frameworks. → any of AI agents, MCP; found AI agents, MCP
- ✅ *preferred* — Familiarity with LLM evaluation methods (golden datasets, LLM-as-judge, retrieval metrics such as recall@k). → any of LLMs, Evals; found LLMs, Evals
- ⚪ *preferred* — Awareness of AI risk topics: prompt injection, data leakage, hallucination, and model governance. → not screenable from a resume
- ✅ *preferred* — Experience with AI and enterprise systems such as AWS Bedrock AgentCore, LangGraph, OnDefend, TrueFoundry. → any of AWS, LangGraph; found AWS, LangGraph
- ⚪ *preferred* — Background in financial services or a similar regulated industry. → not screenable from a resume
- ✅ *preferred* — Relevant certifications, such as OCI Generative AI Professional or AWS AI Practitioner, or Azure AI Engineer A → any of AWS, Azure, LLMs; found AWS, LLMs
- ⚪ *preferred* — Experience with every item is not expected; this is the stack you will learn on the job. → not screenable from a resume
- ✅ *preferred* — LLM Platforms such as: Claude, GPT, Gemini, Llama via OCI Generative AI, Azure OpenAI, or Amazon Bedrock → any of Azure, LLMs, Claude, OpenAI API; found LLMs, Claude
- ✅ *preferred* — Retrieval and search; for example, Vector stores (Oracle 23ai Vector Search, pgvector, Pinecone), hybrid keywo → needs Vector DB; found Vector DB
- ✅ *preferred* — Frameworks such as LangChain, LlamaIndex, or vendor agent SDKs → any of AI agents, LangChain; found AI agents
- ✅ *preferred* — Agent connectivity- MCP servers, function/tool calling, REST and GraphQL APIs → needs GraphQL, REST APIs, AI agents, MCP; found REST APIs, AI agents, MCP
- ✅ *preferred* — Evaluation and observability: Ragas, promptfoo, LangSmith, or similar; logging and tracing → any of Observability / monitoring; found Observability / monitoring
- ✅ *preferred* — Engineering basics, such as Python, SQL, Git, CI/CD, and Docker → any of Python, SQL, Docker / containers, CI/CD, Git; found Python, SQL, Docker / containers, CI/CD, Git
- ⚪ *preferred* — First 30 days: Set up your environment, learn the AI platform and data governance rules, and ship one small pr → not screenable from a resume
- ⚪ *preferred* — By 60 days: Own the context pipeline for one assistant or use case, including its evaluation set and documenta → not screenable from a resume
- ⚪ *preferred* — By 90 days: Improve a measurable quality metric (e.g., answer accuracy or retrieval recall) for that use case  → not screenable from a resume
- ⚪ *preferred* — First year: Independently onboard new data sources and connectors, contribute reusable context patterns to the → not screenable from a resume
- ⚪ *preferred* — This role grows into Enterprise AI Context Engineer, then Senior AI Engineer or AI Solutions Architect. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Cybernetic Labs: Software Engineer New Grad - Product (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.86 = skills 0.88×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, React, REST APIs, LLMs, RAG, AI agents, Agile
- Missing: Embeddings  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Cybernetic Labs: Forward Deployed Engineer New Grad (California)

**Greenhouse mock: Good Match** ✅ PASS · match 0.78 = skills 0.85×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, React, Node.js, REST APIs, Observability / monitoring, LLMs, RAG, AI agents, Vector DB, Debugging / failure diagnosis
- Missing: FastAPI, Fine-tuning  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Visa: Software Engineer, Agentic Developer(Junior level) (Other US)

**Workday mock: D** ❌ FAIL · basic 0/1 met · preferred 10/10 met · avg match 0.90
- ❌ *basic* — Bachelor's degree, OR 3+ years of relevant work experience. → asks 3+ yrs; resume shows 0.3 yrs SWE-titled
- ⚪ *basic* — This position requires travel 5-10% of the time. → not screenable from a resume
- ⚪ *basic* — This position will be performed in an office setting. The position will require the incumbent to sit and stand → not screenable from a resume
- ⚪ *basic* — Qualified applicants will receive consideration for employment without regard to race, color religion, sex, na → not screenable from a resume
- ⚪ *basic* — Software Engineer jobs in the United States 19557 Software Engineer jobs in Denver 298 Software Engineer jobs  → not screenable from a resume
- ⚪ *basic* — This listing is tracked by dreamwork from public job postings. Want it prepared into a personalized applicatio → not screenable from a resume
- ⚪ *preferred* — Interested in this role? → not screenable from a resume
- ✅ *preferred* — Dreamwork can write a resume and cover letter tailored to this Software Engineer, Agentic Developer(Junior lev → any of AI agents; found AI agents
- ⚪ *preferred* — Department 810 Visa Technology and Operations LLC → not screenable from a resume
- ✅ *preferred* — General SQL and database concepts; Oracle Database, Linux/Unix, or Oracle E-Business Suite (EBS) exposure is a → any of SQL, Linux; found SQL, Linux
- ✅ *preferred* — Bachelor's degree in Computer Science, Information Technology, Engineering, or a related field (recent graduat → degree found: B.S.
- ✅ *preferred* — 1–2 years of experience in software development, automation, IT support engineering, or a related technical fi → asks 1+ yrs; resume shows 2.5 yrs total
- ✅ *preferred* — Foundational proficiency in at least one programming or scripting language (e.g., Python, PowerShell, Bash, Ja → any of Python, Java, TypeScript, JavaScript, Bash / shell; found Python, Java, TypeScript, JavaScript, Bash / shell
- ✅ *preferred* — Basic familiarity with APIs, version control (Git), and software testing/debugging concepts. → needs REST APIs, Git, Testing, Debugging / failure diagnosis, Configuration management; found REST APIs, Git, Testing, Debugging / failure diagnosis
- ✅ *preferred* — Exposure to or coursework/self-study in Large Language Models (LLMs), prompt engineering, or AI concepts; hand → any of LLMs, Prompt engineering; found LLMs, Prompt engineering
- ⚪ *preferred* — Strong analytical and problem-solving mindset with a willingness to learn enterprise IT operations and automat → not screenable from a resume
- ⚪ *preferred* — Clear written and verbal communication skills in English. → not screenable from a resume
- ⚪ *preferred* — Ability to collaborate with senior engineers, incorporate feedback, and build independent judgment over time. → not screenable from a resume
- ✅ *preferred* — Academic, internship experience with GenAI, LLM, RAG, chatbot, or agentic workflow concepts. → any of LLMs, RAG, AI agents; found LLMs, RAG, AI agents
- ✅ *preferred* — Exposure to agent orchestration frameworks such as LangChain, LangGraph, CrewAI, AutoGen, or Semantic Kernel. → any of AI agents, LangChain, LangGraph, Operating systems; found AI agents, LangGraph
- ✅ *preferred* — Familiarity with ServiceNow, Jira, GitHub, Azure DevOps, or similar enterprise ticketing/dev tools. → any of Azure, Jira; found Jira
- ⚪ *preferred* — Coursework or interest in reliability engineering, incident/problem management, or IT service management (ITIL → not screenable from a resume
- ⚪ *preferred* — Interest in learning approved enterprise AI tooling, human approval gates, quality gates, and reusable automat → not screenable from a resume
- ⚪ *preferred* — Experience building simple dashboards or reports to show basic metrics or progress. → not screenable from a resume
- ⚪ *preferred* — For roles located in the US, the estimated salary range for this position is $86,500.00 to $ 134,400.00 USD pe → not screenable from a resume
- ⚪ *preferred* — Varies upon the needs of the department. → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Microsoft: Software Engineer - Engineering Operations (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.95 = skills 1.00×0.6 + title 0.75×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: HTML, CSS, Docker / containers
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Relocation**

## Topline Pro: Software Engineer - Associate (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.94 = skills 0.90×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, TypeScript, JavaScript, HTML, CSS, React, REST APIs, PostgreSQL, Redis, AWS, CI/CD, GitHub Actions, LLMs, AI agents, Evals, AI-assisted development, Testing, Code review
- Missing: Django, OpenAI API  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Charta Health: Software Engineer (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.94 = skills 0.91×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, C, React, Node.js, PostgreSQL, AWS, Docker / containers, Kubernetes, LLMs, Distributed systems, Testing
- Missing: Next.js, Operating systems  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Zotec Partners: Software Engineer 1 (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.84 = skills 0.74×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, TypeScript, SQL, Node.js, REST APIs, PostgreSQL, AWS, Docker / containers, Agile
- Missing: C# / .NET, Angular, Kafka  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**

## Entrust: AI Software Developer 1 (Other US)

**Workday mock: A** ✅ PASS · basic 6/6 met · preferred 3/3 met · avg match 0.89
- ⚪ *basic* — Detail-oriented, deadline-driven, and self-directed individuals → not screenable from a resume
- ⚪ *basic* — Good understanding of key AI frameworks and ability to adapt them to business problems → not screenable from a resume
- ⚪ *basic* — Strong written and verbal communication skills → not screenable from a resume
- ⚪ *basic* — A team player who excels in a collaborative environment → not screenable from a resume
- ✅ *basic* — BS or MS degree in Computer Engineering, Data Science or related degrees → degree found: B.S.
- ✅ *basic* — Experience with development frameworks like Vue.js, React and Node.js → needs React, Vue, Node.js; found React, Node.js
- ✅ *basic* — Experience with backend technologies such as ASP.NET and agent frameworks → any of C# / .NET, AI agents; found AI agents
- ✅ *basic* — Experience with the workings of LLMs, prompt engineering, context engineering and fine tuning → needs LLMs, Prompt engineering, Fine-tuning; found LLMs, Prompt engineering
- ✅ *basic* — Strong knowledge and application of agile software delivery → needs Agile; found Agile
- ✅ *basic* — Strong experience with Python, C#, Typescript → needs Python, TypeScript, C# / .NET; found Python, TypeScript
- ✅ *preferred* — Has completed multiple front-end projects using Vue.js or React and is able to share a demonstration → any of React, Vue; found React
- ✅ *preferred* — Has experience developing with agents and serving more as an orchestrator, reviewer and approver → needs AI agents; found AI agents
- ✅ *preferred* — Has previous experience building, testing and deploying agents within Microsoft AI Foundry or AWS Bedrock → any of AWS, AI agents, Testing; found AWS, AI agents, Testing
- ⚪ *preferred* — Has completed at least one smart application project → not screenable from a resume
- ⚪ *preferred* — Familiarity with cloud DevOps or/and MLOps or/and AIOps → not screenable from a resume
- ⚪ *preferred* — At Entrust, we don’t just offer jobs – we offer career journeys. Here is what you c an expect when you join ou → not screenable from a resume
- ⚪ *preferred* — Career Growth: Whether you’re a budding developer or a seasoned expert, we’re invested in your professional jo → not screenable from a resume
- ⚪ *preferred* — Flexibility: Life is all about balance. Whether you’re remote, hybrid, or on-site, we offer flexible options t → not screenable from a resume
- ⚪ *preferred* — Collaboration: Here, your voice matters. Our teams thrive on sharing ideas, brainstorming solutions, and worki → not screenable from a resume
- ⚪ *preferred* — We believe in securing identities—but it doesn’t stop there. At Entrust, we’re passionate about valuing all id → not screenable from a resume
- ⚪ *preferred* — Ready to Make an Impact? → not screenable from a resume
- ⚪ *preferred* — If you’re excited by the prospect of innovating, growing your career, and collaborating in a dynamic environme → not screenable from a resume
- ⚪ *preferred* — Apply today! → not screenable from a resume
- ⚪ *preferred* — For more information, visit www.entrust.com .  Follow us on, LinkedIn , Facebook , Instagram , and YouTube → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **On-site / in-office days**

## Entrust: Software Developer 1 (Other US)

**Workday mock: A** ✅ PASS · basic 5/5 met · preferred 8/9 met · avg match 0.96
- ⚪ *basic* — Assist in reviewing product requirements and estimation of work → not screenable from a resume
- ⚪ *basic* — Work with test group to validate functionality → not screenable from a resume
- ✅ *basic* — Use AI-assisted tools to improve productivity in coding, test creation and documentation, while validating all → needs AI-assisted development, Testing, Code review; found AI-assisted development, Testing, Code review
- ⚪ *basic* — Software Continuation - 10% → not screenable from a resume
- ⚪ *basic* — Review and respond to reported field problems → not screenable from a resume
- ⚪ *basic* — Fix and/or identify workaround to the problem → not screenable from a resume
- ✅ *basic* — Reviewing and Testing work from others on the team - 30% → needs Testing; found Testing
- ✅ *basic* — Reviewing and unit testing code from others on team → needs Testing; found Testing
- ⚪ *basic* — Reviewing Technical documents of released functionality → not screenable from a resume
- ✅ *basic* — BS / BA in computer science, mathematics, or equivalent technical degree → degree found: B.S.
- ✅ *basic* — Experience with Java, C++ and/or C# software development → any of Java, C++, C# / .NET; found Java, C++
- ⚪ *basic* — Experience with Windows updates and securing Windows OS systems. → not screenable from a resume
- ⚪ *basic* — Experience with diagnostics and problem solving. → not screenable from a resume
- ✅ *preferred* — Experience with Subversion and/or GIT code repositories → any of Git; found Git
- ✅ *preferred* — Experience with Python ML or computer-vision libraries, such as OpenCV, NumPy, PyTorch, TensorFlow or scikit-l → any of Python, PyTorch, TensorFlow; found Python, PyTorch
- ⚪ *preferred* — Exposure to computer vision techniques, such as image classification, defect detection or OCR, applied to prin → not screenable from a resume
- ✅ *preferred* — Experience writing effective prompts and using large language models to speed up coding, debugging, test gener → needs LLMs, Debugging / failure diagnosis; found LLMs, Debugging / failure diagnosis
- ✅ *preferred* — Familiarity with deploying or integrating pre-trained models, into Windows or Java/C# applications. → any of Java, C# / .NET; found Java
- ✅ *preferred* — Awareness of responsible AI practices: data privacy, security of identity data and licensing risks of AI-gener → needs Security; found Security
- ❌ *preferred* — Experience in Python, .NET, Windows development → needs Python, C# / .NET; found Python
- ✅ *preferred* — GUI application programing using Java Swing and/or Java FX → any of Java; found Java
- ✅ *preferred* — Experienced with agile processes, methodologies, and tools on multi-person teams and projects → needs Agile; found Agile
- ⚪ *preferred* — Experience or desire working with machine vision systems. → not screenable from a resume
- ⚪ *preferred* — Experience with image generation and processing including color managed workflow. → not screenable from a resume
- ✅ *preferred* — Experience with concurrency/multi-threaded development environments → needs Concurrency / multithreading; found Concurrency / multithreading
- ⚪ *preferred* — Where you will be : This is a hybrid role requiring three days per week in our Shakopee, MN headquarters offic → not screenable from a resume
- ⚪ *preferred* — NO AGENCIES, NO RELOCATION → not screenable from a resume
- ⚪ *preferred* — At Entrust, we don’t just offer jobs – we offer career journeys. Here is what you c an expect when you join ou → not screenable from a resume
- ⚪ *preferred* — Career Growth: Whether you’re a budding developer or a seasoned expert, we’re invested in your professional jo → not screenable from a resume
- ⚪ *preferred* — Flexibility: Life is all about balance. Whether you’re remote, hybrid, or on-site, we offer flexible options t → not screenable from a resume
- ⚪ *preferred* — Collaboration: Here, your voice matters. Our teams thrive on sharing ideas, brainstorming solutions, and worki → not screenable from a resume
- ⚪ *preferred* — We believe in securing identities—but it doesn’t stop there. At Entrust, we’re passionate about valuing all id → not screenable from a resume
- ⚪ *preferred* — Ready to Make an Impact? → not screenable from a resume
- ⚪ *preferred* — If you’re excited by the prospect of innovating, growing your career, and collaborating in a dynamic environme → not screenable from a resume
- ⚪ *preferred* — Apply today! → not screenable from a resume
- ⚪ *preferred* — For more information, visit www.entrust.com .  Follow us on, LinkedIn , Facebook , Instagram , and YouTube → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**; **On-site / in-office days**; **Relocation**

## General Dynamics Mission Systems: Software Engineer - Entry Level for Crypto and Cross Domain Solutions (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.77 = skills 0.87×0.6 + title 0.25×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, C++, C, Bash / shell, Git, Linux, Security, Performance / real-time, Agile, Embedded / firmware, RTOS
- Missing: C# / .NET, Rust  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **On-site / in-office days**

## Mayo Clinic: Associate AI/ML Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 0.84×0.6 + title 1.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, CI/CD, LLMs, Evals, PyTorch, Testing
- Missing: TensorFlow  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Oracle: Application Software Engineer 1 (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.89 = skills 0.94×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Java, SQL, REST APIs, Git, AI-assisted development, Testing, Code review, Agile, Debugging / failure diagnosis
- Missing: Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Liberty University: Software Developer 1 (Remote)

**Workday mock: C** ❌ FAIL · basic 6/7 met · preferred 0/0 met · avg match 0.93
- ✅ *basic* — Bachelor’s degree in Computer Science or related field, or equivalent experience, is required. → degree found: B.S.
- ⚪ *basic* — Internship or coursework experience in software development is required. → not screenable from a resume
- ✅ *basic* — Back-End Technologies: Familiarity with fundamental programming concepts and at least one programming language → any of Java, C# / .NET, REST APIs; found Java, REST APIs
- ✅ *basic* — Database Technologies: Familiarity with relational databases and queries (SQL). → needs SQL; found SQL
- ✅ *basic* — Front-End Technologies: Familiarity of HTML, CSS, and JavaScript frameworks (e.g., VueJS or Angular). → any of JavaScript, HTML, CSS, Angular; found JavaScript, HTML, CSS
- ✅ *basic* — Basic Testing Skills: Knowledge of basic testing frameworks and methodologies (e.g., unit testing). → any of Testing; found Testing
- ❌ *basic* — Version Control Proficiency: Comfortable using Git for version control and collaboration. → needs Git, Configuration management; found Git
- ⚪ *basic* — ABILITIES AND COMPETENCIES ESSENTIAL TO THE FUNCTION OF THE JOB → not screenable from a resume
- ⚪ *basic* — Ability to communicate clearly and professionally, both verbally and in writing. → not screenable from a resume
- ⚪ *basic* — Proficiency in understanding, speaking, reading, and writing English to support professional correspondence an → not screenable from a resume
- ⚪ *basic* — Strong interpersonal and public communication skills to represent Liberty University in a professional manner. → not screenable from a resume
- ⚪ *basic* — Strong organizational skills. → not screenable from a resume
- ⚪ *basic* — Strong analytical and critical thinking skills; ability to assess situations, evaluate information, and solve  → not screenable from a resume
- ⚪ *basic* — Frequently required to perform desk-based work, including computer use and data entry. → not screenable from a resume
- ⚪ *basic* — Ability to communicate effectively in meetings and collaborative settings, with or without reasonable accommod → not screenable from a resume
- ⚪ *basic* — If the employee is required to travel in performing the duties and responsibilities of the position, the use o → not screenable from a resume
- ✅ *basic* — Compensation is determined based on factors such as qualifications, experience, education, skills, and certifi → any of Evals; found Evals
- ⚪ *basic* — The position may also be eligible for comprehensive benefits , including health insurance, retirement plans, a → not screenable from a resume
- ⚪ *basic* — $70,000.00 - $85,000.00 → not screenable from a resume
- ⚪ *basic* — The University is an Equal Opportunity Employer. We believe it is our moral and legal obligation to meet the r → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Susquehanna International Group: New Grad: Associate Linux/Windows Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.80 = skills 0.89×0.6 + title 0.33×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Bash / shell, Docker / containers, Kubernetes, CI/CD, Linux, Grafana, Performance / real-time
- Missing: Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Visa sponsorship**; **On-site / in-office days**

## Accenture: Application Developer Springboot Java (Other US)

**Workday mock: Ungraded** ❌ FAIL · basic 0/0 met · preferred 2/4 met · avg match 0.62
- ⚪ *basic* — A minimum of 6 months or less of experience in IT or Software Engineering → not screenable from a resume
- ❌ *preferred* — Experience with Spring Boot. → needs Spring; found none
- ❌ *preferred* — Experience with Microsoft Azure SQL. → needs SQL, Azure; found SQL
- ✅ *preferred* — Experience with Python Programming Language . → needs Python; found Python
- ✅ *preferred* — Experience with software testing methodologies. → needs Testing; found Testing
- ⚪ *preferred* — Compensation at Accenture varies depending on a wide array of factors, which may include but are not limited t → not screenable from a resume
- ⚪ *preferred* — We anticipate this job posting will be posted until 01/23/2027. → not screenable from a resume
- ⚪ *preferred* — Accenture Flex offers a market competitive suite of benefits including medical, dental, vision, and long-term  → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Visa sponsorship**; **On-site / in-office days**

## Salesforce: Site Reliability Engineer - Gov Cloud (Seattle)

**Workday mock: A** ✅ PASS · basic 1/1 met · preferred 3/3 met · avg match 1.00
- ✅ *basic* — BS or MS in Computer Science, System Engineering, Information Security, Business/Management Information System → any of Security; found Security
- ⚪ *basic* — Working knowledge of any combination of software, database, web, or systems and network technologies. → not screenable from a resume
- ⚪ *basic* — Excellent communication and interpersonal skills. → not screenable from a resume
- ⚪ *basic* — Able to work well in a cross-functional, matrix management environment. → not screenable from a resume
- ⚪ *basic* — Focus on quality and details. → not screenable from a resume
- ⚪ *basic* — A team player. → not screenable from a resume
- ⚪ *basic* — Ability to establish credibility and rapport with senior leaders and technical and non-technical team members  → not screenable from a resume
- ⚪ *basic* — Ability to successfully collaborate with multiple technical functions in the areas of infrastructure, technica → not screenable from a resume
- ⚪ *basic* — Ability to quickly learn new technologies. → not screenable from a resume
- ⚪ *basic* — Strong analytical and problem-solving skills. → not screenable from a resume
- ⚪ *basic* — Be a self-starter and possess a strong sense of self-motivation → not screenable from a resume
- ✅ *preferred* — Experience working in an Agile environment or knowledge of Agile principles → any of Agile; found Agile
- ⚪ *preferred* — Completion of an introductory Project Management class. → not screenable from a resume
- ⚪ *preferred* — Completion of an introductory Marketing class which included Product Management. → not screenable from a resume
- ✅ *preferred* — Completion of an introductory Perl/Python/BASH scripting class. → needs Python, Bash / shell; found Python, Bash / shell
- ⚪ *preferred* — Prior work in Data Analytics, Data Mining, Data Science or Reporting Tools → not screenable from a resume
- ⚪ *preferred* — This candidate must be a U.S. citizen (U.S. born or naturalized) who does not hold dual citizenship and agrees → not screenable from a resume
- ✅ *preferred* — When you join Salesforce, you’ll be limitless in all areas of your life. Our benefits and resources support yo → needs AI agents; found AI agents
- ⚪ *preferred* — If you need a reasonable accommodation during the application or the recruiting process, please submit a reque → not screenable from a resume
- ⚪ *preferred* — Please note that Salesforce uses artificial intelligence (AI) tools to help our recruiters assess and evaluate → not screenable from a resume
- ⚪ *preferred* — Salesforce is an equal opportunity employer and maintains a policy of non-discrimination with all employees an → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**

## Gauntlet: Quant Developer - Early Career (Remote)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.80 = skills 1.00×0.6 + title 0.00×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, SQL, Observability / monitoring, Data structures & algorithms, Testing
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Cohere: Forward Deployed Engineer, Agentic Platform (California)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.84 = skills 1.00×0.6 + title 0.20×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, REST APIs, LLMs, RAG, AI agents, Vector DB, Security
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Citi: Forward Deployed AI Engineer - Mortgage - Officer (New York)

**Workday mock: C** ❌ FAIL · basic 4/5 met · preferred 0/0 met · avg match 0.92
- ✅ *basic* — 1-3 years of relevant experience in software engineering building distributed applications in Python or Java → asks 1+ yrs; resume shows 2.5 yrs total
- ✅ *basic* — Experience using agentic coding agents to accelerate development while maintaining high-quality code and compr → needs AI agents; found AI agents
- ⚪ *basic* — Strong engineering fundamentals - managing complexity and designing for stability and maintainability → not screenable from a resume
- ✅ *basic* — Experience with containerized deployment Kubernetes/OpenShift, Helm and Docker → needs Docker / containers, Kubernetes; found Docker / containers, Kubernetes
- ⚪ *basic* — Excellent oral and written communication skills → not screenable from a resume
- ❌ *basic* — Experience with LLM APIs (Claude, OpenAI, Vertex) and toolkits (ADK, Langchain) is a plus → needs REST APIs, LLMs, LangChain, Claude, OpenAI API; found REST APIs, LLMs, Claude
- ⚪ *basic* — Prior experience in Credit or capital markets is a plus → not screenable from a resume
- ✅ *basic* — Bachelor’s degree/University degree or equivalent experience → degree found: B.S.
- ⚪ *basic* —  → not screenable from a resume
- ⚪ *basic* — Technology ------------------------------------------------------ → not screenable from a resume
- ⚪ *basic* — Applications Development ------------------------------------------------------ → not screenable from a resume
- ⚪ *basic* — Full time ------------------------------------------------------ → not screenable from a resume
- ⚪ *basic* — New York New York United States ------------------------------------------------------ → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Citi: Forward Deployed AI Engineer - Credit - Officer (New York)

**Workday mock: C** ❌ FAIL · basic 4/5 met · preferred 0/0 met · avg match 0.92
- ✅ *basic* — 1-3 years of relevant experience in software engineering building distributed applications in Python or Java → asks 1+ yrs; resume shows 2.5 yrs total
- ✅ *basic* — Experience using agentic coding agents to accelerate development while maintaining high-quality code and compr → needs AI agents; found AI agents
- ⚪ *basic* — Strong engineering fundamentals - managing complexity and designing for stability and maintainability → not screenable from a resume
- ✅ *basic* — Experience with containerized deployment Kubernetes/OpenShift, Helm and Docker → needs Docker / containers, Kubernetes; found Docker / containers, Kubernetes
- ⚪ *basic* — Excellent oral and written communication skills → not screenable from a resume
- ❌ *basic* — Experience with LLM APIs (Claude, OpenAI, Vertex) and toolkits (ADK, Langchain) is a plus → needs REST APIs, LLMs, LangChain, Claude, OpenAI API; found REST APIs, LLMs, Claude
- ⚪ *basic* — Prior experience in Credit or capital markets is a plus → not screenable from a resume
- ✅ *basic* — Bachelor’s degree/University degree or equivalent experience → degree found: B.S.
- ⚪ *basic* —  → not screenable from a resume
- ⚪ *basic* — Technology ------------------------------------------------------ → not screenable from a resume
- ⚪ *basic* — Applications Development ------------------------------------------------------ → not screenable from a resume
- ⚪ *basic* — Full time ------------------------------------------------------ → not screenable from a resume
- ⚪ *basic* — New York New York United States ------------------------------------------------------ → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Amentum: Early Career Flight Software Requirements Engineer - Flight Software - Requirements Engineer (Other US)

**Workday mock: C** ❌ FAIL · basic 5/7 met · preferred 1/1 met · avg match 0.81
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ⚪ *basic* — Candidates must meet the following education and experience thresholds (internship and co-op experience applie → not screenable from a resume
- ✅ *basic* — Bachelor’s Degree (BS) with 0 to 5 years of relevant academic or professional experience. → 0 years accepted
- ❌ *basic* — Master’s Degree (MS) with 0 to 3 years of relevant academic or professional experience. → asks for MS/PhD
- ⚪ *basic* — Academic or professional exposure to requirements definition for complex systems. → not screenable from a resume
- ⚪ *basic* — Solid technical writing foundation with an eagerness to learn how to write singular, verifiable requirements. → not screenable from a resume
- ✅ *basic* — Foundational knowledge of object-oriented design and development methodology (Python, C++, and C). → needs Python, C++, C; found Python, C++, C
- ⚪ *basic* — Basic understanding of the Validation & Verification (V&V) lifecycle and the Systems Engineering "V-Model". → not screenable from a resume
- ⚪ *basic* — Exposure to UML modeling techniques through coursework or projects. → not screenable from a resume
- ✅ *basic* — Familiarity with or willingness to learn the Atlassian tools suite (e.g., Jira, Stash/Bitbucket, etc.) or equi → any of Agile, Jira; found Agile, Jira
- ⚪ *basic* — Exposure to or willingness to learn requirements management tools such as IBM Rational DOORS or DOORS Next Gen → not screenable from a resume
- ✅ *basic* — Understanding of Agile software development processes and methodologies. → needs Agile; found Agile
- ❌ *basic* — Awareness of configuration management tools, change request systems, and automated software testing tools. → needs Testing, Configuration management; found Testing
- ⚪ *basic* — Eagerness to learn, ask questions, and collaborate with senior engineers and stakeholders. → not screenable from a resume
- ✅ *basic* — Ability to work effectively as an active participant in small teams within agile software development processe → needs Agile; found Agile
- ⚪ *basic* — Excellent communication, team interaction, and problem-solving skills. → not screenable from a resume
- ⚪ *basic* — Ability to work effectively both independently (with guidance) and as part of a diverse, cross-organizational  → not screenable from a resume
- ⚪ *basic* — Professional demeanor with the ability to interface effectively with customers and team members. → not screenable from a resume
- ⚪ *basic* — Requires sitting for extended periods of time in meetings with peers, management, and with our client at NASA  → not screenable from a resume
- ⚪ *basic* — Requires ability to operate a personal computer, a telephone, fax machine, copier, calculator, and other gener → not screenable from a resume
- ⚪ *basic* — Normal workday 7:30-4:30, Monday thru Friday. Minimal overtime may be required (10%) to meet schedule mileston → not screenable from a resume
- ⚪ *basic* — The ability to work independently with minimal supervision, and to make rational decisions, and to exercise go → not screenable from a resume
- ⚪ *basic* — #ESSCA #ASED #Amentum → not screenable from a resume
- ✅ *preferred* — A Bachelor’s degree or higher in Computer Science, Software Engineering, Electrical Engineering, or a closely  → degree found: B.S.
- ⚪ *preferred* — (Familiarity gained through coursework, projects, or internships is acceptable) → not screenable from a resume
- ⚪ *preferred* — Introductory knowledge of Model-Based Systems Engineering (MBSE) and Systems Modeling Language (SysML). → not screenable from a resume
- ⚪ *preferred* — Awareness of safety-critical aerospace software development standards (e.g., DO-178C or NASA NPR 7150.2). → not screenable from a resume
- ⚪ *preferred* — Familiarity with INCOSE guidelines for systems engineering and requirements writing. → not screenable from a resume
- ⚪ *preferred* — Proof of U.S. Citizenship is required. → not screenable from a resume
- ⚪ *preferred* — Office environment. Requires ability to provide clear, concise, accurate and timely communication, both verbal → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Visa sponsorship**

## L3Harris: Engineering Aide / Software Engineering (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.80 = skills 0.76×0.6 + title 0.75×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, C++, C, Git, Security, Testing, Embedded / firmware
- Missing: C# / .NET, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **Security clearance**

## Torch Technologies: Entry-Level Systems Engineer/Analyst (Other US)

**Workday mock: A** ✅ PASS · basic 3/3 met · preferred 2/2 met · avg match 1.00
- ℹ️ Campus/graduate req: real HiredScore doesn't grade these; a recruiter screens the queue. Grade shown is what it would be.
- ⚪ *basic* — U.S. Citizenship. → not screenable from a resume
- ✅ *basic* — B.S. or B.S.E in Physics, Computer Science, Computer Eng, Mech Eng, Aerospace Eng, Math, or Statistics from an → degree found: B.S.
- ⚪ *basic* — 0-2 years of applicable systems engineering and analysis experience. → not screenable from a resume
- ✅ *basic* — Using Python and Python-based libraries for data analysis. → needs Python; found Python
- ✅ *basic* — Obtain and maintain a DoW security clearance. → needs Security; found Security
- ⚪ *preferred* — Experience with IBCS, Patriot, LTAMDS, Sentinel, or other Army air and missile defense systems and components  → not screenable from a resume
- ✅ *preferred* — Proficiency in Python or software design. → any of Python; found Python
- ✅ *preferred* — Currently possess a DoW security clearance. → needs Security; found Security
- ⚪ *preferred* — Schedule:  M-F; 8-5 → not screenable from a resume
- ⚪ *preferred* — Work Location: Customer- site. → not screenable from a resume
- ⚪ *preferred* — Travel:  Yes,10-20% → not screenable from a resume
- ⚪ *preferred* — Relocation Assistance Available:  No → not screenable from a resume
- ⚪ *preferred* — Position Contingent Upon Award of Contract:  No → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**; **Relocation**

## NXP Semiconductors: HPC/Linux DevOps Engineer (Other US)

**Workday mock: C** ❌ FAIL · basic 9/10 met · preferred 0/0 met · avg match 0.95
- ✅ *basic* — Entry Level HPC/Linux DevOps Engineer → needs Linux; found Linux
- ✅ *basic* — This is what you will do as HPC/Linux DevOps engineer at NXP → needs Linux; found Linux
- ✅ *basic* — You are expected to work very closely with your global colleagues within R&D IT and help deliver the HPC servi → needs Performance / real-time; found Performance / real-time
- ✅ *basic* — The team keeps a healthy mix of 50% development and 50% operational activities. This requires a constant eye o → needs Testing; found Testing
- ✅ *basic* — • You will receive support from your direct colleagues, a Scrum team of data engineers and data scientists → needs Agile; found Agile
- ✅ *basic* — • The opportunity to work with cutting-edge technologies in an AWS cloud based serverless data platform archit → needs AWS; found AWS
- ❌ *basic* — • Have knowledge and experience with Linux Operating systems as SysAdmin. → needs Linux, Operating systems; found Linux
- ✅ *basic* — • Have good programming skill using Python, or Bash. → any of Python, Bash / shell; found Python, Bash / shell
- ✅ *basic* — • Have experience with DevOps tools like Git, Ansible, Satellite, Salt, Python, Docker. → needs Python, Docker / containers, Git; found Python, Docker / containers, Git
- ✅ *basic* — • Experience with AI-assisted development, code review tools, or LLM-based automation is a plus. → any of LLMs, AI-assisted development, Code review; found LLMs, AI-assisted development, Code review
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Appian Corporation: Software Engineer II - Customer Networking (Other US)

**Greenhouse mock: Good Match** ✅ PASS · match 0.74 = skills 0.74×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: Python, Node.js, AWS, Docker / containers, Kubernetes, Linux, Prometheus, Grafana, Observability / monitoring, Networking (TCP/IP, UDP), Security
- Missing: Go, Elasticsearch, Terraform, Operating systems, Configuration management  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it

## Uniphore: Software Engineer (California)

**Workday mock: C** ❌ FAIL · basic 12/18 met · preferred 12/18 met · avg match 0.77
- ❌ *basic* — Uniphore is the Business AI company. Our sovereign, composable and secure AI platform connects enterprise data → needs AI agents, Fine-tuning; found AI agents
- ✅ *basic* — This is an early-career role for engineers who are strong fundamentals-first builders — curious, rigorous, and → needs Performance / real-time; found Performance / real-time
- ✅ *basic* — Design, build, and maintain backend services, APIs, and platform components that power Uniphore's AI products → needs REST APIs; found REST APIs
- ✅ *basic* — Write clean, well-tested, production-grade code in Python and/or Java → any of Python, Java; found Python, Java
- ❌ *basic* — Participate in system design discussions and contribute to technical decision-making within your team → needs System design; found none
- ✅ *basic* — Write unit and integration tests and contribute to CI/CD pipeline quality → needs CI/CD, Testing; found CI/CD, Testing
- ✅ *basic* — Review code from peers and incorporate feedback from code reviews into your own work → needs Code review; found Code review
- ✅ *basic* — Document technical decisions, APIs, and system behaviors clearly → needs REST APIs; found REST APIs
- ❌ *basic* — 1–3 years of professional software engineering experience → asks 1+ yrs; resume shows 0.3 yrs SWE-titled
- ❌ *basic* — Strong foundations in computer science — data structures, algorithms, system design basics → needs Data structures & algorithms, System design; found Data structures & algorithms
- ✅ *basic* — Proficiency in Python and/or Java; comfort working in a polyglot codebase → any of Python, Java; found Python, Java
- ✅ *basic* — Experience building and consuming REST APIs → needs REST APIs; found REST APIs
- ✅ *basic* — Familiarity with relational and/or NoSQL databases (PostgreSQL, MySQL, MongoDB, or similar) → any of MySQL, PostgreSQL, NoSQL, MongoDB; found MySQL, PostgreSQL
- ❌ *basic* — Understanding of version control (Git) and collaborative development workflows → needs Git, Configuration management; found Git
- ✅ *basic* — Exposure to cloud platforms (AWS, Azure, or GCP) → any of AWS, GCP, Azure; found AWS, GCP
- ✅ *basic* — Familiarity with containerization (Docker, Kubernetes) → needs Docker / containers, Kubernetes; found Docker / containers, Kubernetes
- ❌ *basic* — Experience with message queues or event-driven systems (Kafka, RabbitMQ) → any of Kafka; found none
- ✅ *basic* — Basic understanding of ML concepts or experience integrating ML model APIs → any of REST APIs; found REST APIs
- ⚪ *preferred* — Interested in this role? → not screenable from a resume
- ⚪ *preferred* — Dreamwork can write a resume and cover letter tailored to this Software Engineer role at Uniphore, and on Pro  → not screenable from a resume
- ⚪ *preferred* — Department Uniphore Technologies North America Inc → not screenable from a resume
- ❌ *preferred* — Uniphore is the Business AI company. Our sovereign, composable and secure AI platform connects enterprise data → needs AI agents, Fine-tuning; found AI agents
- ⚪ *preferred* — As a Software Engineer, you will contribute to the design, development, and delivery of Uniphore's enterprise  → not screenable from a resume
- ✅ *preferred* — This is an early-career role for engineers who are strong fundamentals-first builders — curious, rigorous, and → needs Performance / real-time; found Performance / real-time
- ✅ *preferred* — Design, build, and maintain backend services, APIs, and platform components that power Uniphore's AI products → needs REST APIs; found REST APIs
- ✅ *preferred* — Write clean, well-tested, production-grade code in Python and/or Java → any of Python, Java; found Python, Java
- ❌ *preferred* — Participate in system design discussions and contribute to technical decision-making within your team → needs System design; found none
- ⚪ *preferred* — Debug and resolve issues across the stack — from application logic to infrastructure → not screenable from a resume
- ✅ *preferred* — Write unit and integration tests and contribute to CI/CD pipeline quality → needs CI/CD, Testing; found CI/CD, Testing
- ⚪ *preferred* — Collaborate with senior engineers, product managers, and QA to deliver features end to end → not screenable from a resume
- ✅ *preferred* — Review code from peers and incorporate feedback from code reviews into your own work → needs Code review; found Code review
- ✅ *preferred* — Document technical decisions, APIs, and system behaviors clearly → needs REST APIs; found REST APIs
- ❌ *preferred* — 1–3 years of professional software engineering experience → asks 1+ yrs; resume shows 0.3 yrs SWE-titled
- ❌ *preferred* — Strong foundations in computer science — data structures, algorithms, system design basics → needs Data structures & algorithms, System design; found Data structures & algorithms
- ✅ *preferred* — Proficiency in Python and/or Java; comfort working in a polyglot codebase → any of Python, Java; found Python, Java
- ✅ *preferred* — Familiarity with relational and/or NoSQL databases (PostgreSQL, MySQL, MongoDB, or similar) → any of MySQL, PostgreSQL, NoSQL, MongoDB; found MySQL, PostgreSQL
- ❌ *preferred* — Understanding of version control (Git) and collaborative development workflows → needs Git, Configuration management; found Git
- ⚪ *preferred* — Ability to write readable, testable, maintainable code → not screenable from a resume
- ✅ *preferred* — Bachelor's degree in Computer Science, Engineering, or equivalent → degree found: B.S.
- ✅ *preferred* — Exposure to cloud platforms (AWS, Azure, or GCP) → any of AWS, GCP, Azure; found AWS, GCP
- ✅ *preferred* — Familiarity with containerization (Docker, Kubernetes) → needs Docker / containers, Kubernetes; found Docker / containers, Kubernetes
- ❌ *preferred* — Experience with message queues or event-driven systems (Kafka, RabbitMQ) → any of Kafka; found none
- ✅ *preferred* — Basic understanding of ML concepts or experience integrating ML model APIs → any of REST APIs; found REST APIs
- ⚪ *preferred* — Contributions to open-source projects or strong academic project work → not screenable from a resume
- ⚪ *preferred* — Work on real AI systems at enterprise scale — billions of live interactions, not toy demos → not screenable from a resume
- ⚪ *preferred* — Learn from a world-class engineering team building some of the most technically ambitious AI infrastructure in → not screenable from a resume
- ⚪ *preferred* — Fast growth environment with clear paths for advancement → not screenable from a resume
- ⚪ *preferred* — Based in Palo Alto, CA with hybrid flexibility → not screenable from a resume
- ⚪ *preferred* — $131,400 - $164,300 → not screenable from a resume
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **On-site / in-office days**

## Ursa Major: Software Engineer - Additive Manufacturing (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.90 = skills 1.00×0.6 + title 0.50×0.2 + experience 1.00×0.2 (asks 0 yrs; resume 2.5 yrs from job dates)
- Matched: Python, C, REST APIs, Linux, Data structures & algorithms, Security, Performance / real-time, Sensors / data acquisition
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
- 📝 Knockout questions to expect (answered on the form, not graded from the resume): **US citizenship / US person**; **Security clearance**

## Woongjin, Inc: Mid. Software Engineer (Other US)

**Greenhouse mock: Strong Match** ✅ PASS · match 0.93 = skills 1.00×0.6 + title 0.67×0.2 + experience 1.00×0.2 (asks no yrs; resume 2.5 yrs from job dates)
- Matched: JavaScript, SQL, HTML, CSS, React, REST APIs, CI/CD, Git, AI-assisted development, Testing, Agile, Jira
- Missing: -  (full JD)
- Parsed: B.S., grad date **missing**, 2.5 yrs total / 0.3 yrs SWE-titled; Undergrad Researcher @ University of Washington; Software Engineering Intern @ Digital Omni Consulting; Teaching Assistant @ University of Washington
- ⚠️ Parse issues: graduation date missing (Education has no date) -> autofill leaves it blank; graduation-window questions and filters can't see it
