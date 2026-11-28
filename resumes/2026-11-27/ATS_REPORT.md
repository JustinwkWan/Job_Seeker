# ATS check: tailored resumes for 2026-11-27

Each tailored resume is scored against its job's own description and compared with the untailored master resume (`resume/Justin_Resume_base.pdf`). Scoring is explained at the top of `scripts/ats_check.py`. A JD whose board has no public API is scored from its stored keyword list (marked ◇).

| Resume | Job | Master | Tailored | Change | Still missing (true gaps) |
|---|---|---|---|---|---|
| [Justin_Resume_ShieldAI.pdf](Justin_Resume_ShieldAI.pdf) | Software Engineer II, Hardware Test (X-BAT) (Seattle) | 66 | **77** | +11 | Embedded / firmware, Hardware test / instrumentation, Device communication (serial/BLE/I2C), Sensors / data acquisition, Debugging / failure diagnosis, Configuration management |

## Shield AI: Software Engineer II, Hardware Test (X-BAT) (Seattle)

**ATS score: 77/100** (tailored) · based on full JD

| Part | Score | Detail |
|---|---|---|
| Hard-skill match | 26.2/45 | 10/16 keywords |
| Skills placement | 10.0/10 | 0 matched keywords only in bullets |
| Job title | 6/10 | 3/5 title words (hardware, bat missing) |
| Education | 10/10 | requires not stated |
| Experience | 10/10 | no years stated |
| Parseability | 15/15 | ✅ Text is machine-readable (509 words extracted); ✅ Standard section headings (experience, education, skills, projects); ✅ Email and phone found; ✅ Dates readable (Month YYYY); ✅ Length 1-2 pages (1 page(s)); ✅ No images or text-in-graphics (0 image(s)) |

- **Matched:** Testing (req), Python (req), Git (req), Code review (req), C++, C, Bash / shell, CI/CD, Linux, Networking (TCP/IP, UDP)
- **Missing:** Embedded / firmware (req), Hardware test / instrumentation (req), Debugging / failure diagnosis (req), Device communication (serial/BLE/I2C), Configuration management, Sensors / data acquisition
