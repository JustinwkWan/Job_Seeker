# Morgan Stanley: Consultant Conversion - Developer - Associate (New York)

Apply: https://ms.wd5.myworkdayjobs.com/en-US/private/job/New-York-New-York-United-States-of-America/Consultant-Conversion---Developer---Associate_PT-JR047167
Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Morgan Stanley?

Morgan Stanley is putting AI agents in front of enterprise systems where every action has to be authorized, logged and reversible. That is the part of agent engineering I find most interesting: the orchestration, state and controls around the model. I'd like to learn it at a firm where those controls are taken seriously.

## Most technically challenging project

NetSentinel, my LangGraph security agent. The agent had to investigate a flagged network flow, decide which CVE and threat-intel tools to call through MCP, and produce a report a person could trust. The hard part was measuring whether it was right. I built an LLM-as-judge harness with position and verbosity bias mitigations, which showed where the agent misclassified flows and let me fix the prompts and tool selection with numbers rather than impressions.

## Experience with LangGraph / MCP

I built NetSentinel's investigation pipeline in LangGraph (ReAct loop, prompt chaining, report generation) and integrated MCP tool servers so the agent pulls vulnerability and threat-intel data from several sources through one interface.

**Note for Justin:** the req is titled "Consultant Conversion", which Morgan Stanley sometimes uses for current contractors moving to full-time. Apply anyway; the form will show whether it's open to external candidates.
