# TC · The walks of the loader MSPR, before and after

> **Created:** 2026-12-24 04:43 +03:00 Minsk · seat lua046b
> **Parent:** [bug 287](../bugs/287_DONE_komp_mspr_walks.md) · queue 3 of [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · pack 0.4.6
> **Status:** W1 to W9 have passed on 24 December 2026, [report](reports/2026-12-24_komp046_walks.md)
> **Outbound:** runner `testcases/tools/komp_mspr_walks.py`, reader `testcases/tools/komp_mspr_cost.py`, the report goes to `testcases/reports/`

**Goal:** Avoid. No module of the loader stops the game for a millisecond while the hero plays, and the Mods page, the bars and the names stay as they were.
**Basis:** house rule 7, 1 ms for all mods in the worst frame · the measurements of 24 December in bug 287.
**Dimensions covered:** the installed libraries and the repaired ones, the same save, the same place, the same length · before any menu was opened and after one · the button and the page itself, which the repaired library has to go on building · another class of question to the loader, by the clock of our compass, which finds its widget the author's way.
**Left out on purpose:** English, neither repair reads a word · Fixed Vanilla has no loader · the player's own keys.

**One command,** the lock is held by the seat whose name is given, a Full edition is installed, the game is closed:

```
python -B -X utf8 testcases/tools/komp_mspr_walks.py guest <lock name>
```

Two starts on the hidden desktop, about nine minutes. The installed libraries come back and are compared. **Control:** the start `before` has to show the fault, else the run proves nothing.

| Case | Steps | Before | After | Status |
|---|---|---|---|---|
| W1 | the hero stands, 40 s | 20 frames a second and more | the same | **pass**, 24 December 07:54, [report](reports/2026-12-24_komp046_walks.md) |
| W2 | calls of the Mods page of 1 ms and more in these 40 s | 10 and more | at most 2 | **pass**, 24 December 07:54, [report](reports/2026-12-24_komp046_walks.md) |
| W2 after a menu | the settings opened and left, 15 s | 5 and more | at most 1 | **pass**, 24 December 07:54, [report](reports/2026-12-24_komp046_walks.md) |
| W3 | updates of names and levels of 1 ms and more, 40 s | 10 and more | at most 2 | **pass**, 24 December 07:54, [report](reports/2026-12-24_komp046_walks.md) |
| W4 neighbour | Esc, System | the button «Моды» stands there | the same | **pass**, 24 December 07:54, [report](reports/2026-12-24_komp046_walks.md) |
| W5 neighbour | the button is pressed | the page is open, the library says so, a still | the same | **pass**, by eye, 08:03, [report](reports/2026-12-24_komp046_walks.md) |
| W6 control | the log | lines «diag: no player menu up» | none | **pass**, 24 December 07:54, [report](reports/2026-12-24_komp046_walks.md) |
| W7 | the log | — | «the loader finds actors of a class by the game's list», and its cost once a minute | **pass**, 24 December 07:54, [report](reports/2026-12-24_komp046_walks.md) |
| W8 neighbour | the log | no fault of a module | the same | **pass**, 24 December 07:54, [report](reports/2026-12-24_komp046_walks.md) |
| W9 | a creature is summoned, somebody attacks the hero | the library counts an ally, a green bar over it | the same | **pass**, by eye, 24 December 08:29, [report](reports/2026-12-24_komp046_walks.md), a runner of its own, `testcases/tools/komp_summon_bar.py guest <lock name>` |

**By eye:** `world`, `system` and `page` of both starts in `.work/walks/runs/`: the clock above the compass, the bars, the page with its rows.
