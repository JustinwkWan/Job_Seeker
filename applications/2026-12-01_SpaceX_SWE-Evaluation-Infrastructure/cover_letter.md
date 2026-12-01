Justin Wan
Bellevue, WA | justinwan777@gmail.com | 425-499-8994 | linkedin.com/in/justin-wk-wan | github.com/JustinwkWan

December 1, 2026

SpaceX Hiring Team
SpaceXSI RL Infrastructure

Dear Hiring Team,

I'm applying for the Software Engineer, Evaluation Infrastructure role on the RL Infrastructure team. Building evaluation tooling that model teams trust is a problem I've already worked on at a small scale, and I'd like to do it where the evals decide how frontier models get trained.

For my AI network security agent, a LangGraph ReAct agent in Python that investigates flagged network flows and writes threat reports, I built an LLM-as-judge evaluation harness to measure classification accuracy and reasoning quality. Most of the work was keeping the signal honest: I added mitigations for position bias and verbosity bias so the judge scored the answer and not its length or ordering. I also integrated MCP tool servers so the agent could pull vulnerability and threat-intel data through one interface, which taught me how much evaluation results depend on the tools and context a model sees.

On the infrastructure side, I led a team of four building a distributed CI/CD pipeline on AWS that parallelized simulation jobs across Docker containers, and I instrumented it with Prometheus metrics and Grafana dashboards for worker throughput and task latency. Finding bottlenecks in that pipeline is the same habit your posting asks for across inference, fleet capacity and asynchronous orchestration. I've written concurrent C++ as well, including a multi-threaded game server with mutex-guarded shared state.

I write production code in Python and C++. I haven't used PyTorch or JAX in production yet, and I'd expect to ramp on them quickly.

I'm willing to work from anywhere, including fully on-site in Palo Alto, and can start two weeks from an offer.

Thank you for your time. I'd welcome the chance to talk.

Justin Wan
