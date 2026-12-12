# Cohere: Forward Deployed Engineer, Agentic Platform (San Francisco, CA / United States)

Apply: https://jobs.ashbyhq.com/cohere/1fa01a03-9253-4f62-8f10-0fe368b38cb9/application
Resume: `resumes/2026-12-11/Justin_Resume_Cohere.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Cohere?

Cohere builds security-first AI for enterprises, and North connects agents to sensitive workplace data. I want to build agents for customers whose standards for reliability and auditability are high.

The role's emphasis on ReAct-style agents and real evaluation frameworks matches my NetSentinel project directly.

## Most technically challenging project

The AI Network Security Agent. I built a ReAct agent in LangGraph that investigates flagged network flows, calls CVE retrieval tools, and pulls threat-intel data through MCP tool servers before writing a structured report. The hard part was knowing whether it was right: I wrote an LLM-as-judge evaluation harness with position and verbosity bias mitigations and used it to measure classification accuracy and reasoning.

## Form notes

Ashby form. 20-40% travel. Posting reads mid-level (architecture standards); apply anyway.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.

## Submitted essay answers (2026-12-11, drafted by Claude at Justin's request)

**Hands-on experience building and evaluating agentic systems:** Yes. In my AI Network Security Agent project, I built a ReAct agent in LangGraph that autonomously investigates flagged network flows. It calls CVE retrieval tools, pulls vulnerability and threat-intel data through MCP tool servers behind one standardized interface, and writes a structured threat report. I built the pipeline end to end, from data ingestion through the agent to the threat-report UI. To evaluate it, I wrote an LLM-as-judge harness with position- and verbosity-bias mitigations that measures the agent's classification accuracy and the quality of its reasoning, so I could tell whether a prompt or tool change actually made it better. I also built an LLM analysis service on the Claude API that retrieves strategy context (RAG) and returns structured feedback in my multiplayer Poker Server.

**Working with stakeholders:** Yes. As a software engineering intern at Digital Omni Consulting, I partnered with our PM and UX designer to scope requirements with real-estate stakeholders, then shipped a React/TypeScript and Node.js property platform for them. I demoed working features in bi-weekly sprint reviews, gathered user feedback, and turned it into the next sprint's work tracked in Jira. As a teaching assistant for Data Structures and Neural Networks at UW, I led weekly sections and office hours for 250+ students and wrote documentation and walkthroughs, which taught me to explain technical material clearly to people with very different backgrounds.

**Project shipped as a lead:** My clearest lead role was the Schrodinger Simulation project (Jan-Mar 2026), where I led a team of 4 to architect a distributed CI/CD pipeline on AWS that parallelized Schrodinger wave-equation simulations in Docker containers. To make it scale, we distributed work through a Redis Pub/Sub task queue and ran the workers on Kubernetes (AWS EKS). To keep it observable, I instrumented it with Prometheus metrics and Grafana dashboards for worker throughput and task latency, so bottlenecks showed up in data rather than guesses. For production code more broadly: at my Digital Omni internship I built a Nest.js API layer with 10+ REST endpoints and server-side search over 1,000+ listings, enforced JWT + RBAC checks at the API layer, and took part in regular code reviews. In my projects I use Git, GitHub Actions, and pytest/Jest.

**What sets you apart:** Beyond agents, I'm comfortable close to the network and the hardware: a multi-threaded C++ game server with the WebSocket protocol (RFC 6455) implemented from scratch, ESP32 / Zephyr RTOS firmware for a wearable badminton tracker that streams sensor data over BLE, and UW research on crowdsensing security, where I built a PyShark packet-capture pipeline over 500,000+ MAC addresses and an LSTM model that detects spoofed GPS coordinates with 92% accuracy. I'm a U.S. citizen, willing to relocate anywhere, and happy to travel to customers.
