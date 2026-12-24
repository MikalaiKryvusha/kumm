# TC · The golden Russian map opens in Full

> **Created:** 2026-12-24 07:01 +03:00 Minsk · seat lua046c
> **Parent:** [bug 285](../bugs/285_DONE_komp_ru_gold_map.md) · pack 0.4.6
> **Status:** all cases have passed on 24 December 2026, [report](reports/2026-12-24_komp046_gold_map_game.md)
> **Outbound:** composer step `tools/pack050/gold_map.py`, guard `tools/archive_order.py`, runner `testcases/tools/komp_gold_map.py`, the report goes to `testcases/reports/`

**Goal:** Achieve. The Russian player of Full sees the golden map Nikolai chose, in the province and in the Shivering Isles, and the other pictures of the translation stay.
**Basis:** [OWNER] 24 December 2026 05:04 Minsk · «Хочется золотую карту» · README row 26 as it was written for 0.4.5.
**Dimensions covered:** the archive under its old and its new name, the same save · both pictures of the mod · near and whole · the map of a town beside it · the other variants of the pack, by their lists.
**Left out on purpose:** the English edition in the game, no file of it changes, case L3 · the hand with a mouse, the page itself is not touched.

## Without the game

`BASE` and `GAME` as in the head of `tools/pack050/test_build.py`.

| Case | Steps | Expected | Status |
|---|---|---|---|
| L1 control | `archive_order.py <0.4.4>` | one idle archive in both Russian variants of Full, the golden map, and no other in eight variants | **pass**, [report](reports/2026-12-24_komp046_gold_map.md) |
| L2 | the same on the composed pack | no idle archive in any variant, the translation loses these two pictures and no third one | **pass**, [report](reports/2026-12-24_komp046_gold_map.md) |
| L3 neighbour | lists of the other six variants | no golden file, nothing added or removed by this row | **pass**, [report](reports/2026-12-24_komp046_gold_map.md) |
| L4 | another archive under that name, a second renaming | refused | **pass**, [report](reports/2026-12-24_komp046_gold_map.md) |
| L5 control | the real `build()`, every row it knows is chosen, once without and once with the row `gold_map`, three quick rows beside it | without it the pack is refused and the archive named, with it accepted | **pass**, [report](reports/2026-12-24_komp046_gold_map.md) |
| L6 | the objects of the new catalogue | none is new for this row, a player who updates loads nothing for it | **pass**, [report](reports/2026-12-24_komp046_gold_map.md) |

## In the game

Full in Russian is installed, the lock is held by the seat whose name is given, the game is closed. Two starts on the hidden desktop, about nine minutes, the old name comes back:

```
python -B -X utf8 testcases/tools/komp_gold_map.py guest <lock name>
```

| Case | Steps | Before | After | Status |
|---|---|---|---|---|
| G1 | the engine is asked for the size of the picture of the Shivering Isles | 2048, the translation | 4096, the golden mod | **pass**, 24 December 08:01, [report](reports/2026-12-24_komp046_gold_map_game.md) |
| G2 smoke, by eye | the map of the province, near and whole | the names in a handwritten letter, greyer | the names in a printed Russian letter, golden | **pass**, 24 December 08:01, [report](reports/2026-12-24_komp046_gold_map_game.md) |
| G3, by eye | the map of the Shivering Isles, near and whole | not opened | golden, Russian names, the markers on their places | **pass**, 24 December 08:25, [report](reports/2026-12-24_komp046_gold_map_game.md) |
| G4 neighbour, by eye | the map of Leyawiin | not opened | the map of the town as before | **pass**, 24 December 08:01, [report](reports/2026-12-24_komp046_gold_map_game.md) |
| G6 | MSPR.log | «zzz_ru_gold_4kmap_bymadis_P does nothing» | no such line about it | **pass**, 24 December 08:01, [report](reports/2026-12-24_komp046_gold_map_game.md) |

**Control:** the start `before` has to show the map of the translation, else the run proves nothing.
