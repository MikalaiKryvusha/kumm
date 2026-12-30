# Plan 91 · Find visual primitives on independent frames

> **Created:** 30 December 2026 Minsk · **Parent:** [Epic 88, phase 1](88_EPIC_game_automation.md#1--instrument-and-implement-the-current-routes) · **Status:** In progress · **Outbound:** [Issue 3](https://github.com/MikalaiKryvusha/kumm/issues/3)

## Goal and acceptance

Identify a lock, an action and a genuine exit question without any input. vision47 owns visual_parts.py, test_visual_parts.py and VISUAL_PARTS.md in testcases/tools/komp-scene.

## Steps

- [ ] “Find visual primitives on independent frames.” Use the private OpenCV environment and keep pixels out of git. Record resolutions, regions, score cutoffs and duplicate rejection. Use frame 1111 for the lock and E glyph, reserve 2266 for validation.
- [ ] “Find visual primitives on independent frames.” Check 1421, 1563, 1667 and 2375 show the adjacent crate without a lock. Reject 0882, 2160, 2449, blank, duplicate and wrong-scale cases.
- [ ] “Find visual primitives on independent frames.” Use the previous RU confirmation for a reference and test on an independent run. Reject the load question, menu and transition. A match never authorizes confirmation.
- [ ] “Find visual primitives on independent frames.” Time decoding separately from matching. Compare the same primitives on cropped and full frames. Report false positives, misses and a repeatable command.

## Risk

A different language or scale can invalidate a template. Require explicit evidence before extending coverage.
