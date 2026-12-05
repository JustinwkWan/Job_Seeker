# ATS check: tailored resumes for 2026-12-05

Each tailored resume is scored against its job's own description and compared with the untailored master resume (`resume/Justin_Resume_base.pdf`). Scoring is explained at the top of `scripts/ats_check.py`. A JD whose board has no public API is scored from its stored keyword list (marked ◇).

| Resume | Job | Master | Tailored | Change | Still missing (true gaps) |
|---|---|---|---|---|---|
| [Justin_Resume_Affirm.pdf](Justin_Resume_Affirm.pdf) | Software Engineer I, Backend (Remote) | 72 | **84** | +12 | Kotlin, Debugging / failure diagnosis |
| [Justin_Resume_TheHomeDepot.pdf](Justin_Resume_TheHomeDepot.pdf) | Software Engineer, Backend & Distributed Systems (REMOTE) (Remote) | 75 | **89** | +14 | NoSQL, GCP, Debugging / failure diagnosis, Configuration management |
| [Justin_Resume_SpaceX.pdf](Justin_Resume_SpaceX.pdf) | Site Reliability Engineer (Silicon Engineering) (Seattle) | 75 | **84** | +9 | PostgreSQL, Terraform, Operating systems, Configuration management · ⚠️ addable but missing: Embedded / firmware |
| [Justin_Resume_MeadHunt.pdf](Justin_Resume_MeadHunt.pdf) | Junior Automation & AI Solutions Developer (Other US) | 67 | **88** | +21 | C# / .NET |
| [Justin_Resume_CACI.pdf](Justin_Resume_CACI.pdf) | Systems/Software Engineer - Interface Development (Remote) | 75 | **85** | +10 | Azure, Debugging / failure diagnosis, Configuration management |
| [Justin_Resume_RCWilley.pdf](Justin_Resume_RCWilley.pdf) | Frontend Web Developer I (Other US) | 73 | **83** | +10 | Next.js, Spring, Debugging / failure diagnosis |
| [Justin_Resume_Toast.pdf](Justin_Resume_Toast.pdf) | Software Engineer, Toast Delivery Services (Remote) | 69 | **78** | +9 | Kotlin, GraphQL, PostgreSQL, DynamoDB |
| [Justin_Resume_AppliedMaterials.pdf](Justin_Resume_AppliedMaterials.pdf) | Software Engineer New College Grad - BS/MS Degree (California) | 37 | **70** | +33 | Debugging / failure diagnosis |
| [Justin_Resume_RTX.pdf](Justin_Resume_RTX.pdf) | HWIL Software Engineer I (Other US) | 68 | **66** | -2 | C# / .NET, Performance / real-time, System design, Hardware test / instrumentation, Debugging / failure diagnosis · ⚠️ addable but missing: Observability / monitoring |
| [Justin_Resume_GlobalLendingServices.pdf](Justin_Resume_GlobalLendingServices.pdf) | Data Developer (Other US) | 70 | **98** | +28 | - |
| [Justin_Resume_Amentum.pdf](Justin_Resume_Amentum.pdf) | Part-time C/C++ GUI Developer (Other US) | 78 | **86** | +8 | Configuration management |

## Affirm: Software Engineer I, Backend (Remote)

**ATS score: 84/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 35.0/45 | 7/9 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 4/10 | 3/7 title words (backend, remote, first, published missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (596 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python, MySQL, AWS, Kubernetes, Observability / monitoring, Distributed systems, Code review
- **Missing:** Kotlin, Debugging / failure diagnosis

## The Home Depot: Software Engineer, Backend & Distributed Systems (REMOTE) (Remote)

**ATS score: 89/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 34.1/45 | 13/17 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | n/a |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (506 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Java, SQL, CI/CD, Git, Prometheus, Grafana, Observability / monitoring, LLMs, Claude, Security, Testing, Code review, Agile
- **Missing:** NoSQL, GCP, Debugging / failure diagnosis, Configuration management

## SpaceX: Site Reliability Engineer (Silicon Engineering) (Seattle)

**ATS score: 84/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 36.5/45 | 18/23 keywords |
| Skills placement | 9.4/10 | 1 matched keywords only in bullets |
| Job title | 3/10 | 3/9 title words (site, reliability, silicon, redmond, first, published missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (504 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Performance / real-time (req), Python (req), Bash / shell (req), Linux (req), REST APIs, CI/CD, MySQL, Docker / containers, Kubernetes, Prometheus, Grafana, Observability / monitoring, LLMs, Claude, AI-assisted development, Concurrency / multithreading, Networking (TCP/IP, UDP), Git
- **Missing:** Operating systems (req), Terraform, PostgreSQL, Embedded / firmware, Configuration management
- **In bullets but not in Skills:** Performance / real-time

## Mead & Hunt: Junior Automation & AI Solutions Developer (Other US)

**ATS score: 88/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 38.6/45 | 6/7 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 4/10 | 9/23 title words (title, automation, solutions, dateposted, validthrough, loc, place, postaladdress, milwaukee, wisconsin, streetaddress, street, n#, postalcode missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (594 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python, Java, JavaScript, SQL, REST APIs, Testing
- **Missing:** C# / .NET

## CACI: Systems/Software Engineer - Interface Development (Remote)

**ATS score: 85/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 34.7/45 | 7/10 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 5/10 | 5/10 title words (title, dateposted, validthrough, loc, null missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (587 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** REST APIs (req), Python (req), Java (req), C (req), SQL (req), Agile, Testing
- **Missing:** Azure, Configuration management, Debugging / failure diagnosis

## RC Willey: Frontend Web Developer I (Other US)

**ATS score: 83/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 34.3/45 | 10/13 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 4/10 | 6/15 title words (title, frontend, dateposted, validthrough, loc, place, postaladdress, south, west missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (589 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** JavaScript (req), REST APIs (req), Java (req), TypeScript (req), HTML (req), CSS (req), React (req), Git (req), Testing (req), Code review
- **Missing:** Next.js (req), Spring (req), Debugging / failure diagnosis (req)

## Toast: Software Engineer, Toast Delivery Services (Remote)

**ATS score: 78/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 27.9/45 | 7/11 keywords |
| Skills placement | 8.6/10 | 1 matched keywords only in bullets |
| Job title | 6/10 | 5/9 title words (toast, remote, first, published missing) |
| Education | 10/10 | requires not stated |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (589 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Java (req), REST APIs (req), Distributed systems (req), Performance / real-time (req), TypeScript, JavaScript, React
- **Missing:** Kotlin (req), PostgreSQL (req), DynamoDB (req), GraphQL
- **In bullets but not in Skills:** Performance / real-time

## Applied Materials: Software Engineer New College Grad - BS/MS Degree (California)

**ATS score: 70/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 22.5/45 | 1/2 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 2/10 | 4/19 title words (original, https, amat, wd, myworkdayjobs, external, job, santa, claraca, college, bs, ms, degree, santa, clara missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (587 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Testing
- **Missing:** Debugging / failure diagnosis

## RTX: HWIL Software Engineer I (Other US)

**ATS score: 66/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 19.0/45 | 5/11 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 2/10 | 5/20 title words (original, https, globalhr, wd, myworkdayjobs, rec, rtx, gateway, job, az, tucson, hermans, rd, bldg, hwil missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (544 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Security (req), C++, C, Testing, Embedded / firmware
- **Missing:** Observability / monitoring (req), Performance / real-time (req), Hardware test / instrumentation (req), C# / .NET, System design, Debugging / failure diagnosis

## Global Lending Services: Data Developer (Other US)

**ATS score: 98/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 45.0/45 | 4/4 keywords |
| Skills placement | 7.5/10 | 1 matched keywords only in bullets |
| Job title | 10/10 | all 2 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (589 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** SQL (req), Data structures & algorithms, Security, Performance / real-time
- **Missing:** -
- **In bullets but not in Skills:** Performance / real-time

## Amentum: Part-time C/C++ GUI Developer (Other US)

**ATS score: 86/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 37.9/45 | 5/6 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 3/10 | 5/16 title words (original, https, pae, wd, myworkdayjobs, amentum, careers, job, tx, houston, gui missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (583 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** C++ (req), C (req), Python (req), Git (req), AI-assisted development (req)
- **Missing:** Configuration management (req)
