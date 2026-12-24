# Test run report — Russian voices in the game: bug 273 and the live demo of the Emperor

**Created:** 2026-12-22 23:38 +03:00 · **Run by:** Claude Opus 5.6, seat `voices`, from run 5 on Nikolai played himself · **Version/build:** Steam 1.512.105.0, published 0.4.2 (7c3aec8f4fc7) and the trial catalogue 2997bf217660, which is 0.4.2 with the first step of [bug 273](../../bugs/273_DONE_komp_ru_alt_voice.md)

## 1. Work

Do people speak Russian with the repaired Bashed Patch, and does the prison of a new game play with the voices and rebuilt lips of the GarikGrea pack, [voice notes](../../ideas/oblivion/russian-voice-coverage.md).

## 2. Contour

The installed game, started through the launcher's Play by `komp_run.ps1`, the catalogues installed by `komp_switch.ps1`. Saves and settings came back after every run.

REAL WORLD: accumulated — Nikolai's saves and settings, 64 saves verified after each run; data and machine — his; path — runs 1 to 4 by the remote, runs 5 and 6 by himself.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-22 22:52 +03:00 | `voices.py go before1 jailor,forester,maiq`, 0.4.2 | exit 0 · one greeting in English, heard by Nikolai |
| 2 | 2026-12-22 23:06 +03:00 | `voices.py go after1 jailor,forester,maiq`, trial | exit 0 · no talk opened, the people stood too far away |
| 3 | 2026-12-22 23:25 +03:00 | `voices.py go demo_people jailor,maiq`, trial | crash 23:27:50 after M'aiq's talk |
| 4 | 2026-12-22 23:30 +03:00 | `king.py play demo_king1`, trial with test voices and lips | crash 23:31:33 in the character editor |
| 5 | 2026-12-22 23:32 +03:00 | `watch_king.py king_owner1 900`, the same files, no remote | crash 23:33:29 in the cell |
| 6 | 2026-12-22 23:34 +03:00 | `watch_king.py king_owner2 900`, test voices without lips, no remote | exit 0 at 23:36:14, he quit himself |

## 4. Checks

Hygiene: `test_bashed.py` 14 of 14, see [the offline report](2026-12-22_komp_voices273_offline.md)
Functional run: talks in the open world and a new game up to the prison cell, on the installed game · read: the subtitles, the recordings of sound and picture, the crash records

| Case | Status | Observation |
|---|---|---|
| English speech before the repair | pass | [OWNER] 22:55 «На английском поприветствовал» |
| M'aiq speaks Russian after it | pass | recording equals the Russian file with 0.445, next best 0.056 |
| The guard speaks Russian after it | blocked | he stayed silent in runs 2 and 3, next: a talk by the hero's own interaction |
| The cutlass has its Russian name | skipped | needs the second step, not installed, still «Fine Steel Cutlass» |
| The rebuilt lips load | fail | «Bad name index 3918591/782» on the first line used |
| The game runs with the new voices alone | pass | two minutes without a crash, whether the Emperor was reached is not known |
| 0.4.2 is back | pass | 681 files equal by hash, no `KOMP_TEST_*` |

## 5. Found

- [bugs/274](../../bugs/274_DONE_komp_voice_demo_crashes.md) — three crashes of the demo
- [bugs/273](../../bugs/273_DONE_komp_ru_alt_voice.md) — repair confirmed on one person

## 6. Traces

`KUMM/.work/voice_lipsync/runs/<run>`: recordings, subtitles, logs, exit and verified marks. Crash records `UECC-Windows-26D9955C…`, `E6F75EE0…`, `55DDAA7C…` in Saved/Crashes. Not in git.

## 7. Verdict

fail — the lips crash the game. The repair of the voices is confirmed on one person only.
