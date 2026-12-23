# Test run report — combat, build 3: every head counts, control without the module

**Created:** 2026-12-23 06:02 +03:00 · **Run by:** Claude Opus 5.6, coordinator 1b5a33, for the free seat combat · **Version/build:** Steam 1.512.105.0, published 0.4.2 Full RU (7c3aec8f4fc7), KrinikOblivionCombat build 3 and the probe from `.work/combat_src/run3`

## 1. Work

The late head shot: in run c2 5 of 23 arrows were counted before the bone was known. Basis: `plans/NEW_combat_mods.md` of `feature/combat-mods`, cases [TC_komp_combat](../TC_komp_combat.md). What would refute the cause: no arrow counted by the TES side first without the module, or a wrong head with it.

## 2. Contour

The owner's machine, the stand of komp-combat with a test man, the hero immortal, the game's own bow and arrows.

REAL WORLD: accumulated — his save and the mods of Full RU; data and machine — his; path — the shots go through the player's own attack, places and targets are set by the remote.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 05:49 +03:00 | `python -X utf8 testcases/tools/komp-combat/run.py go c3 .work/combat_src/run3` | exit 1, the stand could not hide the hero for case C2 |
| 2 | 2026-12-23 05:52 +03:00 | `.work/combat_src/twenty.py` in the same open game | exit 0 |
| 3 | 2026-12-23 05:56 +03:00 | `python -X utf8 testcases/tools/komp-combat/run.py control c3off .work/combat_src/run3` | exit 0 |

Both games ended with exit 0, 64 saves and settings verified, both DLLs out.

## 4. Checks

Hygiene: none in this session, the 97 offline checks are of 22 December
Functional run: the installed game, shots of the hero at one man at 100, 250 and 600 units · read: health taken, bone and order of every arrow from the probe

| Case | Status | Observation |
|---|---|---|
| C0 body and head, seen | pass | 3.992 twice in the body, 7.977 and 7.984 in the head, 1 : 2 |
| C2 body and head, hidden | blocked | the stand, not the module, read again from the log at 06:34. Body: the target had seen the hero six seconds before the shot and only lost him, the game itself gave no sneak bonus, 3.992. «Head»: the target had never seen him, bonus x3, but at 1058 units the arrow went into `spine_04`, so 11.969 without the double of a head is right. Third target: flag 0x10, an earlier target still fought the hero, and in a fight the game lets nobody sneak |
| C14 twenty heads | pass | 20 arrows, 20 heads, 20 hits, 10 counted by the TES side first, 0 wrong |
| Control without the module | pass | 31 arrows, none doubled, 10 counted by the TES side first |
| Arrows on the dead man | observed | 6 arrows that hit him, the picture of one in a head was not taken |

## 5. Found

- The cause of the late head shots is confirmed: the old core counts about every third arrow first, with and without the module. Build 3 lets such a touch wait and loses none
- Open: the hidden shots C2 and the hidden spell. The stand takes the old target away, ends the fight, hides the hero and places the new target last since 23 December 06:35, `hidden_target` in `cases.py`, not in the game yet · C15 and C16, arrows that stay in the head · C4 and C6 to C13

## 6. Traces

`KUMM/.work/combat_src/runs/c3`, `c3off`, `KUMM/.work/combat_src/c3.txt`, `c3b.txt`, `c3off.txt`. Not in git.

## 7. Verdict

partial — head shots are right in every one of twenty arrows and the control holds. The cases from hiding did not run.
