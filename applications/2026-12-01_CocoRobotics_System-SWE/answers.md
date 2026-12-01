# Coco Robotics: System Software Engineer (Palo Alto, Ashby c7f03bf4)

Resume: `resumes/2026-12-01/Justin_Resume_CocoRobotics.pdf` · Cover letter: `Justin_Wan_Cover_Letter_CocoRobotics.pdf` (this folder)

## Why Coco?

Coco puts robots on real sidewalks, so system software failures show up in the physical world right away. I like that feedback loop: I've written embedded C++ for an ESP32 wearable on Zephyr RTOS and multi-threaded C++ servers, and I want to work on the Linux and multi-process layer that keeps a robot running reliably. Being open to new grads on a small team means I'd own real parts of the robot stack early.

## Describe your most technically challenging project (if asked)

Two options. Poker Server: a multi-threaded C++ game server (thread-per-client, mutex-guarded shared state) with the WebSocket protocol implemented from scratch. Wearable Badminton Tracker: ESP32 firmware on Zephyr RTOS reading an MPU6050 over I2C, streaming over BLE with error handling for dropped connections, and power work (deep sleep + adaptive polling) that took battery life from 3 to 5 hours.
