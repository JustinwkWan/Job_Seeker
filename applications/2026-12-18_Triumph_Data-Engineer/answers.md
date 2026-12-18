# Triumph: Data Engineer (San Francisco)

Apply: https://jobs.ashbyhq.com/triumph-arcade/ab36ef22-3fbc-48bd-9cc5-bcd9a17a8a88
Resume: `resumes/2026-12-18/Justin_Resume_Triumph.pdf` · Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Triumph?

Triumph is growing fast on a platform that mixes gaming, finance and social, and a small team means the data engineers own real systems early. My packet-capture pipeline and distributed simulation pipeline were both data systems I had to make reliable, and I want to do that at consumer scale.

## Most technically challenging project

The Schrödinger simulation pipeline. I led a team of four to split wave equation simulations into tasks that ran in parallel Docker containers on AWS, then added Prometheus metrics and Grafana dashboards so we could see worker throughput and task latency. The hard part was finding why some runs were slow: the dashboards showed workers waiting on the queue, and fixing the task size fixed the throughput.

## Form notes

Ashby. On-site SF 5 days. $200K-$400K.

## Location / work arrangement

I'm willing to work from anywhere, including fully on-site.
