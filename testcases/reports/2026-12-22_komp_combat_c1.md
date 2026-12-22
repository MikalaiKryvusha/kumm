# Test run report — KrinikOblivionCombat, first game run

**Created:** 2026-12-22 23:00 +03:00 · **Run by:** Claude Opus 5.6, the arrows from 22:43 to 22:46 by Nikolai · **Version/build:** KrinikOblivionCombat 1.0.0 build 1 with the observer CombatProbe

## 1. Work

[TC_komp_combat](../TC_komp_combat.md), cases C0, C1, C2, C3 and C5 planned. In the same game the control case A4 of [the soul gems](../TC_komp_souls101.md).

## 2. Contour

Pack 0.4.2 Full RU, receipt 7c3aec8f4fc7, Steam 1.512.105.0, started through Play of the launcher. REAL WORLD: accumulated — the owner's hero from his latest save; data and machine — his PC, saves and settings under the guard of komp_run.ps1; path — launcher, Continue. Machine lock kumm-combat 22:15:06 to 22:51.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-22 22:15 +03:00 | `python -X utf8 testcases/tools/komp-combat/cases.py .work/combat_src/runs/c1 first` | stopped, one frame of 1.4 s and the remote refused a command |
| 2 | 2026-12-22 22:18 +03:00 | the same command | exit 0, 1 of 5 cases passed, the stand was wrong in four |
| 3 | 2026-12-22 22:23 to 22:49 +03:00 | single shots, `.work/combat_src/try1.py` to `stick.py` | the stand corrected, the cause found |
| 4 | 2026-12-22 22:43 to 22:46 +03:00 | Nikolai with bow and mouse | 16 hits, by his word at least two of them in the head |
| 5 | 2026-12-22 22:49 +03:00 | `python -X utf8 testcases/tools/komp-souls/souls.py control <run>` | exit 0 |
| 6 | 2026-12-22 22:50 +03:00 | `python -X utf8 testcases/tools/komp-combat/run.py stop c1 .work/combat_src/run1` | game exit 0, 64 protected files verified, both DLLs out, the six others as before |

## 4. Checks

Hygiene: offline tests of build 1 on 22 December, tests of build 2 at 22:58: 65 checks, 17 broken versions caught, both code places equal to the executable.
Functional run: one game on the installed pack. Read: the observer's log, recordings, pictures, the bone of each arrow from `VAmmunition:OnBounce`.

| Case | Status | Observation |
|---|---|---|
| C0 head to body, seen | fail | 3.99 and 3.99 health. Seven arrows with the bone `head` by the game's own event came to the module without the mark of the loader |
| C1 mirror of the detection formula | pass | 27 039 calls, 0 different |
| C2, C3, C5 hidden | blocked | the hero stood up at the teleport, nothing was hidden. The stand is corrected, not run again |
| C14 the arrow stays in the head | fail | the game removes it at once. On the bone `FACIAL_L_Eye` of the same head it stays and is visible, picture `stick_row.webp` |
| Main menu | pass | «0.4.2», picture `menu.webp`, asked for by Nikolai |

## 5. Found

- **A head hit is not recognised.** The loader's `MSPR_HIT_HEAD` never came. The hit is sent by the arrow's hit box, which knows no bone. `OnBounce` names it, but once it came 1.4 ms after the damage. Build 2 looks the bone up before the hit is sent.
- **An arrow in a person's head disappears by the game's own design.** Build 2 gives it the time of an arrow in the body.
- The game's numbers of detection differ from the comments of Better Sneak: boots 10, not 14 · reach outside × 1.5, not × 2 · bonus in a fight 20, not 25. The module reads them from the game, only our table in the plan was wrong.
- The stand, all corrected: the camera goes behind an idle hero · `SwitchPOV` from the remote breaks the hero, seen by Nikolai at 22:39 · a teleport ends crouching · shots timed by frames left late · a target that walks.
- I told Nikolai at 22:41 that I had not hit a head yet. That was a guess from pictures without an arrow in the head, and the game removes such an arrow at once.

## 6. Traces

`.work/combat_src/c1.log`, `c1_second.log`, `runs/c1` with recordings, pictures, `MSPR_copy.log` and `UE4SS_copy.log`.

The recordings were deleted at the end of the session (15 GB), pictures and logs stay.

## 7. Verdict

fail — build 1 does not double head shots. The detection formula is proven. Build 2 waits for the game.
