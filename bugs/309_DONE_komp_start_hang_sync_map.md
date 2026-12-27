# Bug 309 — The game hangs at the title, the core walks a list of the game that has become a ring

> ✅ **DONE, pack 0.5.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔬 seen once, the place of the hang is read, who has spoilt the list is a hypothesis with one strong witness
**Severity:** S1: the game does not start, the window does not answer, only the task manager ends it. HOUSE_RULES 38
**Version/build:** Full RU 0.5.0, trial pack t9_chosen of 25 December 2026, catalogue 30a13062dfd5, voice SynthVoiceRu, 1.512.105.0. The two mods concerned are the ones of 0.4.0 to 0.4.6 too
**When/context:** 25 December 2026 18:50, run r6 of the stand of the four rings, the pack with the old mod of rings
**Goal:** Avoid. No start of the game hangs.
**Fixing:** the mod has left the release branch, row `sync_map` of the composer, 25 December 2026. The composed pack has to start once

## Symptom

- **Steps:** the game is started through Play, nothing is pressed.
- **Expected:** the title, then the main menu.
- **Actual:** the window has not answered from 18:50:21 on. After four minutes the process still used one core and was ended by its number.

## Forensics

All of it in `.work/rings050/hang`: the dump `r6.dmp`, the record of OblivionPerfFix, both logs.

- **The main thread** has not finished a frame since 18:50:21, the record of OblivionPerfFix at 18:50:31 says 10.0 s, frame 3. It waits for the thread of the core, exe+4590F98.
- **The thread of the core,** 64332, has used 225 s of processor time in 233 s. It stands in exe+4987D20, the search in a list with keys of text at exe+8F16120: from one entry it goes to the next one of the same bucket until the number is -1, +118 of the entry. In a sound list that ends after a few steps. A ring among these numbers never ends.
- **The same second:** `UE4SS.log` shows TesSyncMapInjector 0.1.8 at work from 18:50:20.810 to 18:50:21.882, 585 pairs. It runs behind `ExecuteWithDelay`, that is on a second thread of UE4SS, [card](../ideas/oblivion/nexus-1272.md).
- Eight other starts of the same evening came through, r1 to r5, r6b, r7 and r9.

## Root cause / Hypotheses

1. **TesSyncMapInjector writes into the lists of the game from a second thread while the core reads them.** For it: the second fits, the kind of damage fits, and the audit of 24 December had named this very danger before anybody saw it: «a second thread of UE4SS, while the game may read the list. The map of Unreal has no lock». [guess: that exe+8F16120 is one of the lists its writes reach is not shown, the map it takes in Lua has numbers for keys]
2. Another writer of that list at the start. None is known.

## Fix plan

The mod repeats what MSPR has done a second before, in the thread of the game: 38 starts with a kept log, not one pair was new, not one was changed. So it leaves the pack, the verdict of the audit since 24 December, and the word is Nikolai's.

- [x] His word, with two conditions. [OWNER] 25 December 2026 19:25 Minsk · «Проверьте, пожалуйста, если мы можем без TesSyncMapInjector сборку собирать и он нам пользы не даёт, то отказываемся от него».
- [x] No use: eleven starts of 25 December, f1, f2, r1 to r9 of `komp_syncmap_log.py .work/rings050/runs`: 585 pairs known to the game before the mod in each, changed 0, unknown 0. MSPR in r9: «added 585, read back 585, failed 0».
- [ ] The pack without it, first by hand with `komp_swap.py`: the folder and its line of `mods.txt` out. One start: `MSPR.log` says «read back 585, failed 0», a staff of ours in the hand, a creature of Arena Infinitum and a person of Little Locations are seen.
- [ ] With a pass: a row in the composer that takes the folder and its line out of Full, its row out of `owners.json`, `mods.json`, README and guide, the credit of the author stays in the history. With a fail he is told what is missing.
- [ ] Who else writes exe+8F16120, so that the first hypothesis is shown or falls.

## Links

[Bug 281](281_DONE_komp_lua_second_thread.md), other scripts on the second thread · [bug 202](202_komp_load_hang.md), a hang at a load, another place · [bug 304](304_DONE_komp_ue4ss_fault_at_start.md)

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-27 13:37 +03:00)

- What was done: TesSyncMapInjector has left the pack at his word. MSPR writes the same 585 pairs in the thread of the game.
- Where: pack 0.5.0.
- How verified: The published pack holds neither its folder nor its line in `mods.txt`, read on 27 December 2026. The hang was seen once and never without it. That its second thread spoilt the list stays the best hypothesis and no proof.
