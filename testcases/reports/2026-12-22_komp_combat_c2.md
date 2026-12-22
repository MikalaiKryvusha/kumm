# Test run report — KrinikOblivionCombat build 2, own recognition of head hits

**Created:** 2026-12-22 23:25 +03:00 · **Run by:** Claude Opus 5.6 · **Version/build:** KrinikOblivionCombat 1.0.0 build 2, DLL 957aceaf8027, public c782b8a

## 1. Work

[TC_komp_combat](../TC_komp_combat.md), cases C0, C2, C14 and C15. In the same game C1 of [the soul gems](../TC_komp_souls101.md), [its report](2026-12-22_komp_souls101_game2.md).

## 2. Contour

Trial catalogue 2997bf217660 of the seat voices, pack 0.4.2 with one other file, a speech faction in Bashed Patch. Steam 1.512.105.0, started through Play of the launcher. REAL WORLD: accumulated — the owner's hero from his latest save; data and machine — his PC, saves and settings under the guard of komp_run.ps1; path — launcher, Continue. KrinikOblivionSmartSoulGems 0.2.0 ran beside it. Machine lock kumm-combat 23:09 to 23:24.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-22 23:09 +03:00 | `bash .work/combat_src/begin_c2.sh` | both modules loaded, no place refused |
| 2 | 2026-12-22 23:18 +03:00 | `python -X utf8 testcases/tools/komp-combat/cases.py .work/combat_src/runs/c2 first` | C0 measured, stopped at C2: the target still saw the hero |
| 3 | 2026-12-22 23:21 +03:00 | `python -X utf8 .work/combat_src/order.py 5` | exit 0, order of the events |
| 4 | 2026-12-22 23:22 +03:00 | `python -X utf8 testcases/tools/komp-combat/cases.py .work/combat_src/runs/c2 loot head2` | exit 0, 15 hits, the man dead and searched |
| 5 | 2026-12-22 23:24 +03:00 | `python -X utf8 testcases/tools/komp-combat/run.py stop c2 .work/combat_src/run2` | game exit 0, 64 protected files verified, all module files out |

## 4. Checks

Hygiene: 65 offline checks, 17 broken versions caught, both code places equal to the executable.
Functional run: one game, arrows through the game's own input. Read: the logs of the module and the observer, `OnBounce`, pictures, the inventory of the dead man.

| Case | Status | Observation |
|---|---|---|
| C0 the head takes twice the health | fail | 2.773 in the body, 5.547 in the head, exactly 2.0. But the second of two head shots took 2.766 |
| The bone | pass | five of five arrows: the module's bone equals the bone of `OnBounce` |
| The order | fail | of 23 arrows the module was first on 18, on 5 the damage came 14 to 18 ms earlier, one frame |
| C14 the arrow stays | partial | arrows in the neck and shoulder of the living man are visible, `alive_head.webp`. A head with an arrow in it was not photographed |
| C15 arrows in the inventory | partial | 15 hits, 13 iron arrows on the body. No arrow too many. Two missing, the control without the module is open |
| C2, C3, C5 hidden | blocked | at 400 units, night, Chameleon 60 and Sneak 50 the game's level is −17, the module's +8, so the target sees him. The stand needs more distance or Sneak |

## 5. Found

- **The damage can still come first.** 0x48652E0 has two callers and the module stands in the function itself, so on five arrows an earlier call must have gone through it in silence: the module writes nothing when the shooter is not recognised as the player. Not proven yet, the next build has to log every call with its reason.
- `VHitBoxComponent:OnOverlapTriggered` never fired for an arrow, the hit box is reached by a direct call.
- Nikolai at 23:24: «Ты низко берешь». Right, 14 of 24 arrows of this game went into the neck. Aim 8 to 10 above the bone.

## 6. Traces

`.work/combat_src/c2_first.log`, `runs/c2` with `MSPR_copy.log`, pictures `alive_head`, `dead_head`, `pockets_head`, `count`.

The recordings were deleted at the end of the session (15 GB), pictures and logs stay.

## 7. Verdict

fail — the double damage and the bone are right, the moment is not: about one head shot in five goes without it.
