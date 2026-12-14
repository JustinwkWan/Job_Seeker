# ATS check: tailored resumes for 2026-12-14

Each tailored resume is scored against its job's own description and compared with the untailored master resume (`resume/Justin_Resume_base.pdf`). Scoring is explained at the top of `scripts/ats_check.py`. A JD whose board has no public API is scored from its stored keyword list (marked ◇).

| Resume | Job | Master | Tailored | Change | Still missing (true gaps) |
|---|---|---|---|---|---|
| [Justin_Resume_Microsoft.pdf](Justin_Resume_Microsoft.pdf) | Software Engineer - Red Team (Seattle) | 76 | **87** | +11 | C# / .NET, Go, Rust, Azure, System design |
| [Justin_Resume_eClerx.pdf](Justin_Resume_eClerx.pdf) | AI Engineer (New York) | 77 | **93** | +16 | Snowflake, Azure, Fine-tuning |
| [Justin_Resume_LazarusAI.pdf](Justin_Resume_LazarusAI.pdf) | Forward Deployed Software Engineer (Remote) | 76 | **95** | +19 | - |
| [Justin_Resume_PersonaAI.pdf](Justin_Resume_PersonaAI.pdf) | Engineer I, Perception (Other US) | 63 | **80** | +17 | CUDA, ROS |

## Microsoft: Software Engineer - Red Team (Seattle)

**ATS score: 87/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 31.6/45 | 12/17 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 4 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (599 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Security (req), Python (req), Java (req), JavaScript (req), C++ (req), C (req), LLMs, AI agents, AWS, GCP, Testing, Code review
- **Missing:** C# / .NET (req), Go (req), Rust (req), Azure, System design

## eClerx: AI Engineer (New York)

**ATS score: 93/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 38.2/45 | 14/17 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 2 title words found |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 0+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (608 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** REST APIs (req), AI agents (req), Python (req), SQL (req), AWS (req), GCP (req), Git (req), LLMs (req), Security (req), Testing (req), Debugging / failure diagnosis (req), Docker / containers, CI/CD, Observability / monitoring
- **Missing:** Azure (req), Snowflake, Fine-tuning

## Lazarus AI: Forward Deployed Software Engineer (Remote)

**ATS score: 95/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 45.0/45 | 6/6 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 5/10 | 2/4 title words (forward, deployed missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 1+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (589 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** LLMs (req), Prompt engineering (req), Python, REST APIs, GCP, Git
- **Missing:** -

## Persona AI: Engineer I, Perception (Other US)

**ATS score: 80/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 34.6/45 | 7/9 keywords |
| Skills placement | 5.7/10 | 3 matched keywords only in bullets |
| Job title | 5/10 | 1/2 title words (perception missing) |
| Education | 10/10 | requires BS |
| Experience | 10/10 | 0+ yrs asked |
| Parseability | 15/15 | ✅ Text is machine-readable (587 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Sensors / data acquisition, Embedded / firmware, C++, Python, C, PyTorch, Performance / real-time
- **Missing:** CUDA, ROS
- **In bullets but not in Skills:** Performance / real-time, Embedded / firmware, Sensors / data acquisition
