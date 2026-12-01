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
| [Justin_Resume_Cloudflare.pdf](Justin_Resume_Cloudflare.pdf) | Community Engineer, AI & Developer Experience (California) | 88 | **100** | +12 | - |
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
