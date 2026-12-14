# Microsoft: Software Engineer - Red Team, req 200070968 (Redmond, WA)

Apply: https://apply.careers.microsoft.com/careers/job/1970393557136543
Resume: `resumes/2026-12-14/Justin_Resume_Microsoft.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

A second requisition for the same APEX Red Team role as QUEUE #76 (req 1970393557045558, still waiting on your Microsoft careers sign-in). Apply to both; Microsoft treats each req separately.

Why Microsoft: use the company-wide answer in `applications/2026-12-02_Microsoft_SWE-CEAI/answers.md`, plus the role add-on below.

## Role add-on: Red Team

Red teaming AI systems is the work I'd most like to do. My security agent taught me that an LLM's answer can sound confident and still be wrong, and my GPS-spoofing research taught me how a determined adversary probes a system's assumptions. I'd like to combine both on Microsoft's AI products, 15 minutes from where I live.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
