# TC · A drawn bow goes down by the key, Bow Undraw 5801

> **Created:** 2026-12-24 04:49 +03:00 Minsk · seat lua046b
> **Parent:** [card 5801](../ideas/oblivion/nexus-5801.md) · queue 3 of [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · pack 0.4.6
> **Status:** ✅ B0 to B9 have passed on 24 December 2026, [run](reports/2026-12-24_komp046_bow.md)
> **Outbound:** runner `testcases/tools/komp_bow_undraw.py`, the report goes to `testcases/reports/`

**Goal:** Achieve. The key that puts the weapon away lets a drawn bow down, no arrow is lost, and the bow shoots as before.
**Basis:** the README of the author, version 1.0.1, quoted in the card.
**Dimensions covered:** the pack without the three files and with them · the attack held and let go after the key · the key with the bow drawn and with the bow at rest · the next draw · a draw broken off by a menu.
**Left out on purpose:** the setting «After a cancel the bow stays down», off · Attack-Cancelling 1228 beside it, it asks for a blow and not for a bow, its hooks are read in queue 6 · the headshots of KrinikOblivionCombat, they begin when an arrow hits · a real key, the game's own actions are used, `ready=` and `undraw=` in the log name the keys they hang on.

**One command,** the lock is held by the seat whose name is given, a Full edition is installed, the game is closed:

```
python -B -X utf8 testcases/tools/komp_bow_undraw.py guest <lock name>
```

| Case | Steps | Expected | Status |
|---|---|---|---|
| B0 control, without the files | the attack is held, the key after 3.7 s | the bow does not go down with the arrow kept | **pass**, 09:31, the key puts the whole bow away, [run](reports/2026-12-24_komp046_bow.md) |
| B1 | the attack for 2.5 s, let go | the game says «drawing», one arrow less | **pass**, 09:31 and 09:33, [run](reports/2026-12-24_komp046_bow.md) |
| B2 | the attack is held for 8.7 s, the key after 3.7 s | drawing ends within a second and does not begin again while the attack is held, no arrow less | **pass**, 09:34, the arrow is counted after the next shot, [run](reports/2026-12-24_komp046_bow.md) |
| B3 | the attack once more | drawing, one arrow less | **pass**, 09:34, [run](reports/2026-12-24_komp046_bow.md) |
| B4 neighbour | the key without a drawn bow, twice | the weapon goes away and comes back | **pass**, 09:34, [run](reports/2026-12-24_komp046_bow.md) |
| B5 neighbour | the inventory opens in the middle of a draw, is closed, then a shot | drawing, one arrow less | **pass**, 09:34, [run](reports/2026-12-24_komp046_bow.md) |
| B6 | the log of the loader | without the files it misses `MSPR_BowUndraw_997_P`, with them it does not | **pass**, both logs, [run](reports/2026-12-24_komp046_bow.md) |
| B7 neighbour | the log of the loader | no fault of a module | **pass**, both logs, [run](reports/2026-12-24_komp046_bow.md) |
| B8 boundary | one arrow is left, a cancel, then a shot | drawing, no arrow left | **pass**, 12:22, [run](reports/2026-12-24_komp046_bow.md) |
| B9 | the number of the arrows on the screen after a cancel, fewer than 100 | the number of the bag | **pass** by eye, 12:22: 40, a shot 39, a cancel 39, a shot 38, [run](reports/2026-12-24_komp046_bow.md) |

**By eye:** `cancel_drawn` and `cancel_held` of both starts in `.work/bow/runs/`: the string is drawn, then the bow hangs down.
