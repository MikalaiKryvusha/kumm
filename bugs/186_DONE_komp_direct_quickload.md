# Direct quickload request can leave the scene black

> ✅ **DONE, a request of the stand, never in a pack.** The section at the end says how it was verified, the status lines below are history.

Open · developer harness · 15 December 02:48. RequestQuickLoad in the dungeon left the world black for over one minute. Menu remained responsive, position still in the dungeon. No load-complete message for that request. F9 recovered to the exact shore save. Re-entered the sewer, switched to third person and F9 worked again. Use the actual quickload input with the isolated test save and verify the loaded destination and visible world. No player-path failure established. See .work/komp112/camera176a/confirm.webp, exitinv.webp, fkeyafter.webp and keyload.mp4.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: no tool of the stand sends RequestQuickLoad any more, saves are loaded by Continue, by the load menu or by F9.
- Where: a request of the stand, never in a pack.
- How verified: searched for the request in `testcases/tools` on 24 December, no place left. The loads of 0.4.2 to 0.4.6 go through `komp_enter.py` and `komp_load.py`, for example [here](../testcases/reports/2026-12-23_komp202_loads.md).
