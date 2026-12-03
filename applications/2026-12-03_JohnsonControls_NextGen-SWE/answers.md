# Johnson Controls: NextGen Software Engineer (Westford, MA)

Apply: https://jci.wd5.myworkdayjobs.com/JCI/job/Westford-Massachusetts-United-States-of-America/NextGen-Software-Engineer_WD30279369
Resume: `resumes/2026-12-03/Justin_Resume_JohnsonControls.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Johnson Controls?

Johnson Controls makes buildings run more efficiently, which is software with a visible effect on energy use. The rotational program appeals to me because I want to see cloud and AI engineering, automation and product work before choosing where to go deep, and I'm glad to relocate for the rotations.

## Most technically challenging project

The AI network security agent. Getting a LangGraph ReAct agent to call CVE retrieval tools in a sensible order was the easy part; knowing whether its conclusions were right was harder. I built an LLM-as-judge evaluation harness and found the judge favored longer answers and whichever answer came first, so I added position swapping and verbosity controls before trusting the scores. That changed which prompt and tool setup I kept.
