# Kairos Power: Platform Automation and Infrastructure Engineer (Alameda, CA or Remote)

Apply: https://job-boards.greenhouse.io/kairospower/jobs/6240939004
Resume: `resumes/2026-12-02/Justin_Resume_KairosPower.pdf` · Cover letter: `Justin_Wan_Cover_Letter_KairosPower.pdf` (this folder)
Standard fields: `data/application_answers.json`. Kairos is a nuclear company: expect US-person / export-control (10 CFR 810) questions; answer from the bank.
Same company as the Software Engineer, Modeling and Simulation req (`applications/2026-12-02_KairosPower_SWE-Modeling-Simulation/`).

## Why Kairos Power?

Kairos is building reactors that could make clean power cheap and flexible, and the engineers designing them depend on computing platforms that have to be reliable and secure. I like infrastructure work that other engineers rely on every day, and I'd rather do it for a mission like this one. The posting's emphasis on mentorship, code review and knowing when to escalate also fits how I want to start my career.

## Role add-on: Platform Automation and Infrastructure

My closest experience is the Schrödinger Simulation project: a distributed CI/CD pipeline on AWS that ran simulation workers in Docker, with Prometheus and Grafana monitoring. Automating the platform under a scientific workload, and watching its health, is the same job at a smaller scale.

## Most technically challenging project

The Poker Server: a multi-threaded C++ server with a thread-per-client model and shared game state behind mutex-guarded critical sections, plus RFC 6455 implemented from scratch with strict validation of untrusted frames. Diagnosing races between threads taught me to approach unfamiliar failures methodically: reproduce, narrow down, then fix.
