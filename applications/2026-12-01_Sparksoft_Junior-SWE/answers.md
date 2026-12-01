# Sparksoft: Junior Software Engineer (Columbia, MD 5310840007)

Resume: `resumes/2026-12-01/Justin_Resume_Sparksoft.pdf` · Cover letter: `Justin_Wan_Cover_Letter_Sparksoft.pdf` (this folder)
Standard fields: `data/application_answers.json`. Public Trust: answer from the bank (US residency 3 of past 5 years).

## Why Sparksoft?

Sparksoft builds software for federal health programs, where reliability and testing matter because real people depend on the systems. I want to start my career on a team that takes DevSecOps and quality seriously and gives junior engineers real ownership. I've built CI/CD pipelines on AWS with Docker and Kubernetes, written unit tests with pytest and Jest, and worked in an Agile team with code reviews, and I'd like to grow those skills in Java and microservices on government programs.

## Describe your most technically challenging project (if asked)

My Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the locking right (mutex-guarded critical sections that do not deadlock when a player disconnects mid-hand) took several rewrites. I implemented the WebSocket protocol (RFC 6455) from scratch, with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
