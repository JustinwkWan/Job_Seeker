# HP: Software Engineer, Device Experience - HP IQ (San Francisco)

Apply: https://hp.wd5.myworkdayjobs.com/externalcareersite/job/san-francisco-california-united-states-of-america/software-engineer--device-experience---hp-iq_uni4820-1
Cover letter: `cover_letter.md` / PDF (this folder) · Standard fields: `data/application_answers.json`.

## Why HP?

HP IQ is building AI features into the devices people use every day, which joins two things I've worked on separately: on-device software and AI agents. A lab with startup speed and HP's reach is a good place to learn both.

## Most technically challenging project

My wearable badminton tracker. The firmware on an ESP32 with Zephyr RTOS had to sample an IMU over I2C, classify swings and stream results over BLE without draining the battery. I handled dropped connections on the Python side and used deep sleep and adaptive polling to take battery life from 3 to 5 hours.
