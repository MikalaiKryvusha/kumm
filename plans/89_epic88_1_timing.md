# Plan 89 · Measure the gaps and compare equivalent routes

> **Created:** 30 December 2026 Minsk · **Parent:** [Epic 88, phase 1](88_EPIC_game_automation.md#1--instrument-and-implement-the-current-routes) · **Status:** In progress · **Outbound:** [Issue 1](https://github.com/MikalaiKryvusha/kumm/issues/1)

## Goal and acceptance

Find where elapsed time goes. A single command should reproduce the six rows in the [review](../researches/88_game_automation.md), identify the longest gap, and reject partial or crossed histories. The coordinator owns route_timing.py and its tests under testcases/tools/komp-scene.

## Steps

- [x] “Measure the gaps and compare equivalent routes.” Read active, channel identity, consecutive published requests, intents and replies. Verify times and exact identity. Keep terminal operations out of the reply population.
- [x] “Measure the gaps and compare equivalent routes.” Run against all six archives. Expect 286 replies and a maximum pre-command gap of 279.55 seconds before op003 on d19ru47a.
- [x] “Measure the gaps and compare equivalent routes.” Reject a mismatched process, missing reply, bad intent, reversed interval and an invalid terminal record. Verify a corrected copy passes. Record the command and covered sample.
- [ ] “Measure the gaps and compare equivalent routes.” For a matched route, separate loading and restoration from response latency. Record outcomes, manual decisions and operator delays separately. Leave the live comparison open until the same task runs again.

## Risk

File copying can replace timestamps. Retain the original chronology and reject invalid ordering. A delay is not by itself proof of waste.

[30 December evidence and limits](../testcases/reports/2026-12-30_coord47.md#tool-verification).
