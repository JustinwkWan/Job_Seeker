# Scout AI: Software Engineer, Agent Harnessing (New Grad, 2027) (Sunnyvale)

Apply: https://jobs.ashbyhq.com/scout-ai/1646dcb9-ed6d-468f-a2a6-c088fe92e48e
Resume: `resumes/2026-12-02/Justin_Resume_ScoutAI.pdf` · Cover letter: `Justin_Wan_Cover_Letter_ScoutAI.pdf` (this folder)
Standard fields: `data/application_answers.json` (US person / export control, clearance willingness, relocation).
Note: Justin already applied to Scout AI's "AI Engineer, Agent Harnessing" (ad3dd69f) and "SWE, Core Systems" on 2026-11-30. This is a separate new-grad req.

## Why Scout AI?

Scout AI is putting foundation models in control of real machines, and the agent harness is where that either works or doesn't. I've built a tool-using agent end to end and learned that most of the effort goes into the tools, the context and the evaluation around the model, which is exactly what this team owns. I want to do that work where the stakes are physical and the systems have to be dependable.

## Something you built with models or agents, end to end

NetSentinel is a ReAct agent in LangGraph that investigates flagged network flows. A flow comes in, the agent decides which tools to call, pulls CVE and threat-intel data through MCP tool servers, and writes a structured threat report. I built the tool layer, the prompt chain and the report generation. To know whether changes helped, I built an LLM-as-judge evaluation harness with position and verbosity bias mitigations that scores the agent's classifications and reasoning. When it got something wrong, I read the trace of tool calls to see whether the failure was missing context, a bad tool result or bad reasoning, and fixed that piece.

## Most technically challenging project

The Poker Server: a multi-threaded C++ game server with a thread-per-client model, where every connection reads and writes shared game state. Getting the mutex-guarded critical sections right so a player disconnecting mid-hand didn't leave state inconsistent took several rewrites. I implemented RFC 6455 from scratch with strict validation of untrusted client frames, and added a Claude API service that retrieves strategy context (RAG) and returns structured feedback after each hand.
