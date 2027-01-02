# Bug 344 · A confirmed deletion of a spell does nothing in a fast menu, and the second of two spells in a row does not ask

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired in d57 and seen in the game, closed with the release · **Severity:** S2, a promised thing answers a Yes with nothing, and only on a fast machine
**Build:** KrinikOblivionDeleteSpells 1.0.0 up to build 13, d56 and every Full pack since 0.5.1, both languages · **Found:** 2 January 2027, 07:03 Minsk, by coordinator 73 in the run d56rurewards73a, looking at [bug 343](343_DONE_komp_deleted_reward_spell_returns.md)
**Fixing:** this session
**Fix accepted when (observable):** without a limit of frames a spell is deleted by Shift + left click and «Да», and the spell below it right after that without a walk to another row

## Symptom

1. The player says Yes, the question fades out, the spell stays in the book. No word about it. At 60 frames a second the same Yes works.
2. Behind a deletion the next spell moves up under the pointer. Shift + left click on it does nothing until the pointer has been on another row.

## Root cause

1. delete.hpp, `apply`: the removal waits until the window of the question is gone and gave up behind 24 frames. The window fades by the clock. MSPR.log of six runs: 80 to 151 ms. 24 frames are 0.4 s at 60 and 0.15 s at 160. On 28 December one deletion came through on frame 24 of 24, .work F:/ai_sandbox/KUMM_TEMP/runs44/sliders8/runs/d629en, nobody noticed. d56rurewards73a: `Magic refusal ticket=1 index=5 wait_frames=24 reason=closing dialog timeout`, 155 ms behind the Yes.
2. `hover`: another spell on the same index is «replaced behind the player's back» and is refused on purpose, case D11. Our own deletion did exactly that to the next row.

## The fix

1. The patience is 3 s by the clock, `patience` and `timeNow`. The guards of a foreign window, a closed page and a changed selection stay as they were.
2. Behind our own removal the focus of the deleted spell is forgotten before the list is drawn anew. A row replaced by anybody else is still refused.

Tests: test_ui.py with --mutate, 1 to 151 frames at 1 ms and 58 frames at 50 ms pass, 3.1 s do not. The old limit of 24 frames is one of the 19 broken versions and is refused. Two spells in a row are deleted without another row.

- [x] the run of d57, [Full EN](../testcases/reports/2027-01-02_coord73.md#orders): 37 and 34 frames, 216 and 220 ms, both spells in a row, both counters 9

TWINS: searched `maxFrames`, `frames <`, `ticks <` in github/mods, 2 January 07:19 — found 0 other sites.

## Decisions made without the owner

3 s: twenty times the longest fade that was seen, and a player who waits that long has a window that hangs.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: a deletion waits by time and not by frames.
- Where: pack 0.6.0.
- How verified: two spells in a row, 216 and 220 ms, [Full EN](../testcases/reports/2027-01-02_coord73.md#orders). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
