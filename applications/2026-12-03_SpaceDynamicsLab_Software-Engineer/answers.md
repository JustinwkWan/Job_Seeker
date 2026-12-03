# Space Dynamics Laboratory: Software Engineer (Logan, UT)

Apply: https://spacedynamicslaboratory.applytojob.com/apply/lyGLfHnIwb/Software-Engineer
Resume: `resumes/2026-12-03/Justin_Resume_SpaceDynamicsLaboratory.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Space Dynamics Laboratory?

SDL builds software that supports real missions, and the posting asks for the mix I have: Python on Linux, networking, distributed systems and security. I'd like my first full-time role to be on systems where reliability matters, and a lab environment that values research experience fits how I've worked so far.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
