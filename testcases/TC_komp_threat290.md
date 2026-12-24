# TC · The threat level of the dungeons in Full

> **Created:** 2026-12-24 08:03 +03:00 Minsk · seat lua046d
> **Parent:** [bug 290](../bugs/290_DONE_komp_threat_level_of_dungeons.md) · pack 0.4.6
> **Status:** all cases have passed on 24 December 2026, [report](reports/2026-12-24_komp046_threat.md)
> **Outbound:** composer row `threat_levels`, `tools/pack050/restore.py`, runner `testcases/tools/komp_threat.py`, the report goes to `testcases/reports/`

**Goal:** Maintain. An easy dungeon is easy and a hard one hard, as the remaster has made them.
**Basis:** the field `XTLI` of 505 cells of the game and what the game does with it, bug 290 · the levelled lists at the end of the load order of Full, read by `testcases/tools/komp_dungeon_points.py`.
**Dimensions covered:** easy and hard · lists that leave nothing to chance and one that throws a die · the plugins as they lie there and repaired, one save, one level of the hero · by files all 505 cells in all four variants.
**Left out on purpose:** medium, its addition is 0 with and without the field · bandits and mages, their level follows the hero and not the list · a dungeon the hero has been in already, its creatures stay until the game empties it · Fixed Vanilla, it has lost nothing.

## Without the game

`BASE=<0.4.4> GAME=<game> python -B -X utf8 tools/pack050/test_restore.py` of the pack repository.

| Case | Steps | Expected | Status |
|---|---|---|---|
| L1 | every Full variant composed with the row | 505 levels at the end of the load order, those of the game | **pass**, 24 December 07:58 |
| L2 control | the published 0.4.4 | 152 of them gone, 32 easy, 82 medium, 38 hard | **pass** |
| L3 | the records that differ | one field each, nothing else | **pass** |
| L4 | the row alone, without its neighbour `patch_fields` | its four files and no other | **pass** |
| L5 | the row on a pack that has it | refused | **pass** |

## In the game

A Full edition is installed, the lock is held by the seat whose name is given, the game is closed. Two starts on the hidden desktop, about nine minutes:

```
python -B -X utf8 testcases/tools/komp_threat.py guest <lock name>
```

| Case | Steps | Before | After | Status |
|---|---|---|---|---|
| D1 smoke | hero of level 12, `coc Veyond04`, easy, seven points of the list TrollLeveled | trolls of the third kind, TrollHard | trolls of the second kind, TrollMedium | **pass**, 24 December 08:16, [report](reports/2026-12-24_komp046_threat.md) |
| D2 | level 12, `coc FortFacian02`, hard | skeleton heroes, a faded wraith as the boss | dread zombies, a skeleton champion | **pass**, 24 December 08:16, [report](reports/2026-12-24_komp046_threat.md) |
| D3 | level 10, `coc Vilverin03`, easy, ten to twelve points | guardians among the skeletons | plain skeletons alone | **pass**, 24 December 08:16, [report](reports/2026-12-24_komp046_threat.md) |

**Control:** the start `before` has to show the creatures of the column «before», else the run proves nothing.
