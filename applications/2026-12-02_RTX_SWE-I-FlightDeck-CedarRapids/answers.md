# RTX: Software Engineer I, Flight Deck (Cedar Rapids, IA)

Apply: https://globalhr.wd5.myworkdayjobs.com/en-US/rec_rtx_ext_gateway/job/US-IA-CEDAR-RAPIDS-105--400-Collins-Rd-NE--BLDG-105/Software-Engineer-I--Onsite-_01879214
Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why RTX?

Flight deck software is something pilots rely on in every phase of flight, and the role pairs new engineers with a technical copilot. I'd like to learn avionics development with that kind of support.

## Most technically challenging project

My wearable badminton tracker. The firmware on an ESP32 with Zephyr RTOS had to sample an IMU over I2C, classify swings and stream results over BLE without draining the battery. I handled dropped connections on the Python side and used deep sleep and adaptive polling to take battery life from 3 to 5 hours.
