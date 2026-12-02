# ATS check: tailored resumes for 2026-12-02

Each tailored resume is scored against its job's own description and compared with the untailored master resume (`resume/Justin_Resume_base.pdf`). Scoring is explained at the top of `scripts/ats_check.py`. A JD whose board has no public API is scored from its stored keyword list (marked ◇).

| Resume | Job | Master | Tailored | Change | Still missing (true gaps) |
|---|---|---|---|---|---|
| [Justin_Resume_ScoutAI.pdf](Justin_Resume_ScoutAI.pdf) | Software Engineer, Agent Harnessing (New Grad, 2027) (California) | 81 | **87** | +6 | Prompt engineering, Fine-tuning, PyTorch |
| [Justin_Resume_OctantBio.pdf](Justin_Resume_OctantBio.pdf) | Software Engineer, Agentic Discovery (California) | 72 | **86** | +14 | Hardware test / instrumentation, Configuration management · ⚠️ addable but missing: Sensors / data acquisition |
| [Justin_Resume_KairosPower.pdf](Justin_Resume_KairosPower.pdf) | Platform Automation and Infrastructure Engineer (Remote) | 73 | **86** | +13 | GCP, Terraform, Configuration management |
| [Justin_Resume_KairosPower.pdf](Justin_Resume_KairosPower.pdf) | Software Engineer, Modeling and Simulation (Remote) | 82 | **95** | +13 | GCP |
| [Justin_Resume_Affirm.pdf](Justin_Resume_Affirm.pdf) | Software Engineer I, Fullstack (Disputes Platform) (Remote) | 70 | **77** | +7 | Kotlin, Vue, Debugging / failure diagnosis |
| [Justin_Resume_Talkdesk.pdf](Justin_Resume_Talkdesk.pdf) | Applied AI Engineer (Remote) | 82 | **88** | +6 | GCP, Azure, Debugging / failure diagnosis |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Flight Software Engineer (Starlink Mobile) (Seattle) | 67 | **79** | +12 | Rust, Operating systems |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Software Engineer, Ads Serving (California) | 68 | **75** | +7 | Rust, Scala, Operating systems |
| [Justin_Resume_FullStory.pdf](Justin_Resume_FullStory.pdf) | Data Engineer (Other US) | 73 | **81** | +8 | Go, Spark, Airflow, Debugging / failure diagnosis |

## Scout AI: Software Engineer, Agent Harnessing (New Grad, 2027) (California)

**ATS score: 87/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 33.5/45 | 8/11 keywords |
| Skills placement | 8.8/10 | 1 matched keywords only in bullets |
| Job title | 10/10 | all 4 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (498 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** AI agents (req), Python (req), Security (req), REST APIs, LLMs, Evals, AI-assisted development, Performance / real-time
- **Missing:** Fine-tuning (req), PyTorch, Prompt engineering
- **In bullets but not in Skills:** Performance / real-time

## Octant Bio: Software Engineer, Agentic Discovery (California)

**ATS score: 86/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 36.8/45 | 12/15 keywords |
| Skills placement | 9.2/10 | 1 matched keywords only in bullets |
| Job title | 5/10 | 2/4 title words (agentic, discovery missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 0+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (504 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** LLMs, AI agents, AI-assisted development, Python, SQL, AWS, Git, Observability / monitoring, MCP, Claude, Testing, Code review
- **Missing:** Hardware test / instrumentation, Sensors / data acquisition, Configuration management
- **In bullets but not in Skills:** Observability / monitoring

## Kairos Power: Platform Automation and Infrastructure Engineer (Remote)

**ATS score: 86/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 36.3/45 | 16/19 keywords |
| Skills placement | 9.4/10 | 1 matched keywords only in bullets |
| Job title | 5/10 | 2/4 title words (automation, infrastructure missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (515 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** AWS (req), Linux (req), Networking (TCP/IP, UDP) (req), Security (req), Code review (req), Python (req), Bash / shell (req), Git (req), Observability / monitoring, Docker / containers, CI/CD, GitHub Actions, Grafana, Performance / real-time, Testing, AI agents
- **Missing:** Terraform (req), Configuration management (req), GCP (req)
- **In bullets but not in Skills:** Performance / real-time

## Kairos Power: Software Engineer, Modeling and Simulation (Remote)

**ATS score: 95/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 42.9/45 | 14/15 keywords |
| Skills placement | 9.3/10 | 1 matched keywords only in bullets |
| Job title | 8/10 | 3/4 title words (modeling missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (515 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python (req), C++ (req), Docker / containers (req), CI/CD (req), Testing (req), Code review (req), Bash / shell (req), Git (req), Linux (req), Data structures & algorithms (req), REST APIs, AWS, Performance / real-time, Security
- **Missing:** GCP
- **In bullets but not in Skills:** Performance / real-time

## Affirm: Software Engineer I, Fullstack (Disputes Platform) (Remote)

**ATS score: 77/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 25.7/45 | 4/7 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 6/10 | 3/5 title words (fullstack, disputes missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (588 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python, React, REST APIs, Code review
- **Missing:** Kotlin, Vue, Debugging / failure diagnosis

## Talkdesk: Applied AI Engineer (Remote)

**ATS score: 88/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 36.1/45 | 10/13 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 7/10 | 2/3 title words (applied missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (501 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** REST APIs (req), AI agents (req), Python (req), TypeScript (req), LLMs (req), RAG (req), AI-assisted development (req), MCP, AWS, Observability / monitoring
- **Missing:** Debugging / failure diagnosis (req), GCP, Azure

## SpaceX: Flight Software Engineer (Starlink Mobile) (Seattle)

**ATS score: 79/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 32.1/45 | 6/8 keywords |
| Skills placement | 8.3/10 | 1 matched keywords only in bullets |
| Job title | 4/10 | 2/5 title words (flight, starlink, mobile missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (509 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** C++ (req), C (req), Embedded / firmware, Testing, Linux, Performance / real-time
- **Missing:** Rust (req), Operating systems
- **In bullets but not in Skills:** Performance / real-time

## SpaceX: Software Engineer, Ads Serving (California)

**ATS score: 75/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 30.8/45 | 6/9 keywords |
| Skills placement | 8.3/10 | 1 matched keywords only in bullets |
| Job title | 5/10 | 2/4 title words (ads, serving missing) |
| Education | 10/10 | requires not stated |
| Experience | 6/10 | 2+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (509 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Observability / monitoring, Performance / real-time, Python, Java, C++, Distributed systems
- **Missing:** Rust, Scala, Operating systems
- **In bullets but not in Skills:** Performance / real-time

## FullStory: Data Engineer (Other US)

**ATS score: 81/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 25.7/45 | 6/10 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 2 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (585 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Java, SQL, REST APIs, Python, MCP, Code review
- **Missing:** Go, Airflow, Spark, Debugging / failure diagnosis
