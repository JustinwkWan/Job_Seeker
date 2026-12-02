# ATS check: tailored resumes for 2026-12-01

Each tailored resume is scored against its job's own description and compared with the untailored master resume (`resume/Justin_Resume_base.pdf`). Scoring is explained at the top of `scripts/ats_check.py`. A JD whose board has no public API is scored from its stored keyword list (marked ◇).

| Resume | Job | Master | Tailored | Change | Still missing (true gaps) |
|---|---|---|---|---|---|
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Safety (California) | 74 | **80** | +6 | Scala, Angular, Vue, GraphQL, PostgreSQL, GCP, Azure |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Ads Product (California) | 73 | **81** | +8 | Rust, Scala, gRPC |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Network (C++) (Seattle) | 74 | **86** | +12 | Hardware test / instrumentation, Debugging / failure diagnosis |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Network (C++) (California) | 74 | **86** | +12 | Hardware test / instrumentation, Debugging / failure diagnosis |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Evaluation Infrastructure (California) | 69 | **78** | +9 | Rust, PyTorch, Inference / serving, Debugging / failure diagnosis |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Wireless Software Engineer (Starlink) (Seattle) | 70 | **81** | +11 | Debugging / failure diagnosis |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Wireless Software Engineer (Starlink) (California) | 70 | **81** | +11 | Debugging / failure diagnosis |
| [Justin_Resume_Sparksoft.pdf](Justin_Resume_Sparksoft.pdf) | Junior Software Engineer (Other US) | 80 | **87** | +7 | Azure, Terraform, Operating systems, Configuration management |
| [Justin_Resume_ComcastFreeWheel.pdf](Justin_Resume_ComcastFreeWheel.pdf) | Machine Learning Engineer 1 (New York) | 72 | **85** | +13 | Spark, Snowflake, Terraform |
| [Justin_Resume_Veradigm.pdf](Justin_Resume_Veradigm.pdf) | Associate Software Engineer (Other US) | 79 | **93** | +14 | C# / .NET, DynamoDB, Terraform |
| [Justin_Resume_HP.pdf](Justin_Resume_HP.pdf) | Software Engineer, Device Experience - HP IQ (California) | 89 | **95** | +6 | - |
| [Justin_Resume_Apple.pdf](Justin_Resume_Apple.pdf) | Systems Software Engineer (California) | 71 | **84** | +13 | Swift, Operating systems, System design, Debugging / failure diagnosis |
| [Justin_Resume_MeyerDistributing.pdf](Justin_Resume_MeyerDistributing.pdf) | Junior Full Stack Developer (Other US) | 71 | **86** | +15 | C# / .NET, Angular |
| [Justin_Resume_HomeDepot.pdf](Justin_Resume_HomeDepot.pdf) | Software Engineer II - ML & AI (Remote) | 74 | **84** | +10 | NoSQL, GCP, Azure, LangChain, Prompt engineering, PyTorch, TensorFlow, OpenAI API, Debugging / failure diagnosis, Configuration management |
| [Justin_Resume_NorthropGrumman.pdf](Justin_Resume_NorthropGrumman.pdf) | 2027 Software Engineer Dulles VA (Other US) | 88 | **90** | +2 | Operating systems |
| [Justin_Resume_Cloudflare.pdf](Justin_Resume_Cloudflare.pdf) | Community Engineer, AI & Developer Experience (California) | 88 | **100** | +12 | - |
| [Justin_Resume_Raytheon.pdf](Justin_Resume_Raytheon.pdf) | Software Engineer I - Onsite (Other US) | 75 | **90** | +15 | C# / .NET, Debugging / failure diagnosis |
| [Justin_Resume_CocoRobotics.pdf](Justin_Resume_CocoRobotics.pdf) | System Software Engineer (California) | 72 | **86** | +14 | Rust, Operating systems, ROS |

## SpaceX: Software Engineer, Safety (California)

**ATS score: 80/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 28.9/45 | 12/19 keywords |
| Skills placement | 9.2/10 | 1 matched keywords only in bullets |
| Job title | 7/10 | 2/3 title words (safety missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (603 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** REST APIs, TypeScript, JavaScript, SQL, React, AWS, Docker / containers, Kubernetes, Security, Java, MySQL, Performance / real-time
- **Missing:** Angular, Vue, GraphQL, GCP, Azure, Scala, PostgreSQL
- **In bullets but not in Skills:** Performance / real-time

## SpaceX: Software Engineer, Ads Product (California)

**ATS score: 81/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 28.1/45 | 5/8 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 8/10 | 3/4 title words (ads missing) |
| Education | 10/10 | requires not stated |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (603 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python, Java, React, LLMs, Distributed systems
- **Missing:** Rust, Scala, gRPC

## SpaceX: Software Engineer, Network (C++) (Seattle)

**ATS score: 86/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 39.4/45 | 11/13 keywords |
| Skills placement | 5.5/10 | 5 matched keywords only in bullets |
| Job title | 10/10 | all 4 title words found |
| Education | 10/10 | requires BS |
| Experience | 6/10 | 2+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (603 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** C++ (req), C (req), Distributed systems, Networking (TCP/IP, UDP), Performance / real-time, Security, CI/CD, Observability / monitoring, Data structures & algorithms, Testing, Code review
- **Missing:** Debugging / failure diagnosis, Hardware test / instrumentation
- **In bullets but not in Skills:** CI/CD, Observability / monitoring, Data structures & algorithms, Performance / real-time, Code review

## SpaceX: Software Engineer, Network (C++) (California)

**ATS score: 86/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 39.4/45 | 11/13 keywords |
| Skills placement | 5.5/10 | 5 matched keywords only in bullets |
| Job title | 10/10 | all 4 title words found |
| Education | 10/10 | requires BS |
| Experience | 6/10 | 2+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (603 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** C++ (req), C (req), Distributed systems, Networking (TCP/IP, UDP), Performance / real-time, Security, CI/CD, Observability / monitoring, Data structures & algorithms, Testing, Code review
- **Missing:** Debugging / failure diagnosis, Hardware test / instrumentation
- **In bullets but not in Skills:** CI/CD, Observability / monitoring, Data structures & algorithms, Performance / real-time, Code review

## SpaceX: Software Engineer, Evaluation Infrastructure (California)

**ATS score: 78/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 25.0/45 | 5/9 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 8/10 | 3/4 title words (infrastructure missing) |
| Education | 10/10 | requires not stated |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (603 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python (req), C++ (req), Evals, LLMs, Distributed systems
- **Missing:** Rust (req), PyTorch (req), Inference / serving, Debugging / failure diagnosis

## SpaceX: Wireless Software Engineer (Starlink) (Seattle)

**ATS score: 81/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 39.2/45 | 7/8 keywords |
| Skills placement | 5.7/10 | 3 matched keywords only in bullets |
| Job title | 5/10 | 2/4 title words (wireless, starlink missing) |
| Education | 10/10 | requires BS |
| Experience | 6/10 | 2+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (603 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** C++ (req), C (req), Data structures & algorithms, Testing, Networking (TCP/IP, UDP), Performance / real-time, Embedded / firmware
- **Missing:** Debugging / failure diagnosis
- **In bullets but not in Skills:** Data structures & algorithms, Performance / real-time, Embedded / firmware

## SpaceX: Wireless Software Engineer (Starlink) (California)

**ATS score: 81/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 39.2/45 | 7/8 keywords |
| Skills placement | 5.7/10 | 3 matched keywords only in bullets |
| Job title | 5/10 | 2/4 title words (wireless, starlink missing) |
| Education | 10/10 | requires BS |
| Experience | 6/10 | 2+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (603 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** C++ (req), C (req), Data structures & algorithms, Testing, Networking (TCP/IP, UDP), Performance / real-time, Embedded / firmware
- **Missing:** Debugging / failure diagnosis
- **In bullets but not in Skills:** Data structures & algorithms, Performance / real-time, Embedded / firmware

## Sparksoft: Junior Software Engineer (Other US)

**ATS score: 87/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 34.7/45 | 18/22 keywords |
| Skills placement | 7.8/10 | 4 matched keywords only in bullets |
| Job title | 10/10 | all 2 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 0+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (597 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Docker / containers (req), CI/CD (req), Kubernetes (req), Git (req), Linux (req), Security, Python, GitHub Actions, REST APIs, Testing, Java, SQL, AWS, Observability / monitoring, Concurrency / multithreading, Data structures & algorithms, Agile, Error handling / fault recovery
- **Missing:** Operating systems (req), Configuration management (req), Azure, Terraform
- **In bullets but not in Skills:** Observability / monitoring, Concurrency / multithreading, Security, Error handling / fault recovery

## Comcast (FreeWheel): Machine Learning Engineer 1 (New York)

**ATS score: 85/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 37.2/45 | 12/15 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 3/10 | 1/3 title words (machine, learning missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (598 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python, Data structures & algorithms, SQL, Docker / containers, Kubernetes, Distributed systems, AWS, CI/CD, Git, Prometheus, Grafana, Observability / monitoring
- **Missing:** Spark, Snowflake, Terraform

## Veradigm: Associate Software Engineer (Other US)

**ATS score: 93/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 37.8/45 | 14/17 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 2 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (503 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Testing (req), Python (req), Java (req), TypeScript (req), Node.js (req), Git (req), Data structures & algorithms (req), Code review (req), REST APIs, AWS, SQL, CI/CD, Security, Observability / monitoring
- **Missing:** C# / .NET (req), DynamoDB, Terraform

## HP: Software Engineer, Device Experience - HP IQ (California)

**ATS score: 95/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 45.0/45 | 3/3 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 5/10 | 3/6 title words (device, hp, iq missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (587 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Java (req), C++ (req), Sensors / data acquisition
- **Missing:** -

## Apple: Systems Software Engineer (California)

**ATS score: 84/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 28.9/45 | 7/11 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 3 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 0+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (596 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** C++ (req), C (req), Linux (req), Python, Bash / shell, Embedded / firmware, Device communication (serial/BLE/I2C)
- **Missing:** Swift (req), Debugging / failure diagnosis, Operating systems, System design

## Meyer Distributing: Junior Full Stack Developer (Other US)

**ATS score: 86/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 37.6/45 | 11/13 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 3/10 | 1/3 title words (full, stack missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (590 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** SQL (req), Java (req), JavaScript (req), C++ (req), HTML (req), CSS (req), Git (req), REST APIs, React, Testing, Code review
- **Missing:** C# / .NET (req), Angular

## Home Depot: Software Engineer II - ML & AI (Remote)

**ATS score: 84/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 28.6/45 | 17/27 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 4 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (600 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Observability / monitoring, Testing, Python, Java, TypeScript, JavaScript, SQL, HTML, CSS, REST APIs, AWS, CI/CD, Git, LLMs, Security, Code review, Agile
- **Missing:** NoSQL, GCP, Azure, LangChain, Prompt engineering, PyTorch, TensorFlow, OpenAI API, Debugging / failure diagnosis, Configuration management

## Northrop Grumman: 2027 Software Engineer Dulles VA (Other US)

**ATS score: 90/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 37.5/45 | 5/6 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 8/10 | 3/4 title words (dulles missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (584 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python (req), C++ (req), C (req), Linux (req), Security (req)
- **Missing:** Operating systems (req)

## Cloudflare: Community Engineer, AI & Developer Experience (California)

**ATS score: 100/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 45.0/45 | 3/3 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 5 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (590 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** AI agents, REST APIs, AI-assisted development
- **Missing:** -

## Raytheon: Software Engineer I - Onsite (Other US)

**ATS score: 90/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 37.9/45 | 9/11 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 7/10 | 2/3 title words (onsite missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (596 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Testing (req), Python (req), Java (req), C++ (req), C (req), Embedded / firmware (req), AI-assisted development, Security, Agile
- **Missing:** C# / .NET (req), Debugging / failure diagnosis

## Coco Robotics: System Software Engineer (California)

**ATS score: 86/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 33.2/45 | 5/8 keywords |
| Skills placement | 8.0/10 | 1 matched keywords only in bullets |
| Job title | 10/10 | all 3 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (590 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Linux (req), Embedded / firmware (req), C++ (req), Docker / containers (req), Sensors / data acquisition
- **Missing:** ROS, Rust, Operating systems
- **In bullets but not in Skills:** Sensors / data acquisition
