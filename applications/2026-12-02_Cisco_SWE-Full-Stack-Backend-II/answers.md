# Cisco: Software Engineer Full Stack / Backend II (United States)

Apply: https://cisco.wd5.myworkdayjobs.com/Cisco_Careers/job/San-Jose-California-US/Software-Engineer-Full-Stack---Backend-II--Full-Time----United-States_2023953
Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why Cisco?

Cisco's products sit on the networks everything else runs on, and networking is the thread through my work, from 802.11 packet capture in research to writing the WebSocket protocol from scratch. I'd like to build full-stack software for the platforms that run those networks.

## Most technically challenging project

My multi-threaded C++ game server. I used a thread-per-client model, so shared game state had to stay consistent across connections; I guarded critical sections with mutexes and worked through the race conditions that showed up under load. I also implemented RFC 6455 from scratch, validating every frame from untrusted clients.
