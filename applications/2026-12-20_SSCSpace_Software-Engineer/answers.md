# SSC Space: Software Engineer (Spring House, PA)

Apply: https://ssc.careers.hibob.com/jobs/1f9ef454-fc05-4e28-bb2b-10726ced569c
Resume: `resumes/2026-12-20/Justin_Resume_SSCSpace.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why SSC Space?

SSC runs one of the largest networks of satellite ground stations, and this team is building the software that tracks, monitors and commands spacecraft through it. I want to work on Python services and Linux systems where reliability matters, and a ground system is about as clear a case as there is.

## Microservices / distributed systems experience

Led a team of four building a distributed CI/CD pipeline on AWS that parallelized simulations across Docker containers, monitored with Prometheus and Grafana; deployed to Kubernetes on AWS EKS; Redis Pub/Sub task queue for a worker pool. 10+ REST APIs in Nest.js during my internship.

## Most technically challenging project

My AI network security agent. It is a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools through MCP tool servers, and writes a structured threat report. Knowing whether the reports were right was the hard part, so I built an LLM-as-judge evaluation harness. The judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores, and that changed which prompt and tool setup I kept.

## Form notes

HiBob careers page (JavaScript only; could not confirm from the shell, Dreamwork listing still live Dec 19). 1-3 yrs Python. Bonus: Kubernetes, Go, NATS/RabbitMQ/Kafka, AI-assisted dev.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
