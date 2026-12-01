# ATS check: tailored resumes for 2026-11-27

Each tailored resume is scored against its job's own description and compared with the untailored master resume (`resume/Justin_Resume_base.pdf`). Scoring is explained at the top of `scripts/ats_check.py`. A JD whose board has no public API is scored from its stored keyword list (marked ◇).

| Resume | Job | Master | Tailored | Change | Still missing (true gaps) |
|---|---|---|---|---|---|
| [Justin_Resume_ShieldAI.pdf](Justin_Resume_ShieldAI.pdf) | Software Engineer I, Hardware Test - 6647 (body says Software Engineer II) (Seattle) | 63 | **87** | +24 | Hardware test / instrumentation, Debugging / failure diagnosis, Configuration management · ⚠️ addable but missing: CI/CD |
| [Justin_Resume_SynecticSolutions.pdf](Justin_Resume_SynecticSolutions.pdf) | Software Engineer 1 (California) ◇ | 81 | **94** | +13 | C# / .NET |

## Shield AI: Software Engineer I, Hardware Test - 6647 (body says Software Engineer II) (Seattle)

**ATS score: 87/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 34.0/45 | 13/17 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 8/10 | 3/4 title words (hardware missing) |
| Education | 10/10 | requires not stated |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (559 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Testing (req), Embedded / firmware (req), Error handling / fault recovery (req), Python (req), Git (req), Code review (req), Device communication (serial/BLE/I2C), C++, C, Bash / shell, Linux, Networking (TCP/IP, UDP), Sensors / data acquisition
- **Missing:** Hardware test / instrumentation (req), Debugging / failure diagnosis (req), Configuration management, CI/CD

## Synectic Solutions: Software Engineer 1 (California)

**ATS score: 94/100** (tailored) · based on keyword list only (JD page not reachable)

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 39.4/45 | 7/8 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 10/10 | all 2 title words found |
| Education | 10/10 | requires not stated |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (586 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Python, SQL, C++, C, JavaScript, Linux, Security
- **Missing:** C# / .NET
