# ATS check: tailored resumes for 2026-12-20

Each tailored resume is scored against its job's own description and compared with the untailored master resume (`resume/Justin_Resume_base.pdf`). Scoring is explained at the top of `scripts/ats_check.py`. A JD whose board has no public API is scored from its stored keyword list (marked ◇).

| Resume | Job | Master | Tailored | Change | Still missing (true gaps) |
|---|---|---|---|---|---|
| [Justin_Resume_Parambil.pdf](Justin_Resume_Parambil.pdf) | Forward Deployed Engineer (New York) | 79 | **93** | +14 | - |
| [Justin_Resume_SystImmune.pdf](Justin_Resume_SystImmune.pdf) | Data Engineer (Seattle) | 78 | **91** | +13 | Django, MongoDB, Airflow, Azure |
| [Justin_Resume_SSCSpace.pdf](Justin_Resume_SSCSpace.pdf) | Software Engineer (Other US) | 80 | **90** | +10 | Go, NoSQL, Kafka |
| [Justin_Resume_IncredibleTechnologies.pdf](Justin_Resume_IncredibleTechnologies.pdf) | Junior Systems Software Engineer (Other US) | 81 | **89** | +8 | Operating systems, Configuration management |

## Parambil: Forward Deployed Engineer (New York)

**ATS score: 93/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 45.0/45 | 7/7 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 3/10 | 1/3 title words (forward, deployed missing) |
| Education | 10/10 | requires not stated |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (495 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** AI agents, Python, TypeScript, SQL, REST APIs, AI-assisted development, Security
- **Missing:** -

## SystImmune: Data Engineer (Seattle)

**ATS score: 91/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 36.0/45 | 16/20 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 2 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (599 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python, React, Node.js, REST APIs, JavaScript, SQL, HTML, CSS, MySQL, PostgreSQL, Docker / containers, CI/CD, Linux, Security, Testing, Error handling / fault recovery
- **Missing:** Django, MongoDB, Airflow, Azure

## SSC Space: Software Engineer (Other US)

**ATS score: 90/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 34.6/45 | 10/13 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 2 title words found |
| Education | 10/10 | requires not stated |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (600 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python, SQL, REST APIs, Kubernetes, CI/CD, Git, Linux, Observability / monitoring, AI agents, AI-assisted development
- **Missing:** Go, NoSQL, Kafka

## Incredible Technologies: Junior Systems Software Engineer (Other US)

**ATS score: 89/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 34.4/45 | 6/8 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 3 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (585 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Linux, Python, C++, C, Bash / shell, Git
- **Missing:** Operating systems, Configuration management
