# Tencent: Multimodal Large Language Model Data Engineer (Palo Alto, CA)

Apply: https://tencent.wd1.myworkdayjobs.com/Tencent_Careers/job/US-California-Palo-Alto/Multimodal-Large-Language-Model-Data-Engineer_R108372
Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Tencent?

Training data is what makes multimodal models good, and building the platforms that clean, index and retrieve it at scale is the engineering problem I find most interesting in AI. Tencent Games has some of the largest image and video collections anywhere.

## Most technically challenging project

NetSentinel, my LangGraph security agent. Its retrieval had to find the right CVE and threat-intel context for each flagged flow, through vector search in ChromaDB and MCP tool servers. I built an LLM-as-judge evaluation harness with position and verbosity bias mitigations to measure accuracy, and used it to tune retrieval and tool selection.
