# SpaceX: Software Engineer, Ads Serving (Palo Alto, CA)

Apply: https://job-boards.greenhouse.io/spacex/jobs/8967956002
Resume: `resumes/2026-12-02/Justin_Resume_SpaceX.pdf` · Cover letter: `Justin_Wan_Cover_Letter_SpaceX.pdf` (this folder)
Standard fields: `data/application_answers.json` (ITAR / US person).
**On hold in QUEUE.md: Justin said "no SpaceX for now" (2026-11-30).**

Why SpaceX: use the company-wide answer in `applications/2026-11-30_SpaceX_GTM-Applications-Engineer/answers.md`, plus the role add-on below.

## Role add-on: Ads Serving

Ads serving is a backend problem with hard latency and reliability limits: every request needs a decision in milliseconds, and the system has to keep doing that when traffic spikes. My closest experience is the multi-threaded C++ server I built (thread-per-client, shared state behind mutexes) and the distributed AWS pipeline I led, which I instrumented with Prometheus and Grafana so we could see throughput and latency in real time. Yesterday's Ads Product application covers the product side; this role is the serving side, which is closer to the systems work I like most.
