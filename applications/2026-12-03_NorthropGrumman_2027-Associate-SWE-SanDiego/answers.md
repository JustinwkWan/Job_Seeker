# Northrop Grumman: 2027 Associate Software Engineer - San Diego CA (San Diego, CA)

Apply: https://ngc.wd1.myworkdayjobs.com/Northrop_Grumman_External_Site/job/United-States-California-San-Diego/XMLNAME-2027-Associate-Software-Engineer---San-Diego-CA_R10262862
Resume: `resumes/2026-12-03/Justin_Resume_NorthropGrumman.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

Why Northrop Grumman: use the company-wide answer in `applications/2026-12-02_NorthropGrumman_2027-SWE-Dulles/answers.md`, plus the role add-on below.

## Role add-on: San Diego

The San Diego programs cover autonomous and networked systems, which connects to my networking research and my agent work. I'm a U.S. citizen and ready for the clearance and Special Access Program process.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
