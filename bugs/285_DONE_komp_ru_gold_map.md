# Bug 285 — the golden Russian map lies in Full and is never shown

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 the golden map is chosen, the step and the guard stand in `0.4.6`, seen in the game on 24 December 2026, 07:54 to 08:25: province, town and the Shivering Isles pass by eye, [report r9](../testcases/reports/2026-12-24_komp046_r9.md). It is closed with the release
**Severity:** S2: a mod of the pack does nothing and the README and the guide promise its map
**Version/build:** Full in Russian, seen in the logs from 22 December 2026 on (the runs of 0.4.2) up to candidate c6 of 0.4.5, the mod is Russian Map Textures 1C 1.1.0 by madis, [Nexus 1843](https://www.nexusmods.com/oblivionremastered/mods/1843), variant Gold 4K · **When/context:** 2026-12-24 03:59 +03:00 Minsk, the audit of mods, seat lua046
**Goal:** Achieve. The Russian player sees the map Nikolai has chosen, and the texts name that one.
**Fixing:** pack 0.4.6. The files of 0.4.5 are public since 03:50 and stay, the line in the README is corrected by the seat docs056b.

**Decided:** [OWNER] 24 December 2026 05:04 Minsk · «Хочется золотую карту». The golden map wins, pack 0.4.6. The texts that name the map of the translation, README row 26 and `mods.json` 1843, change back with it.

## Symptom

- **Promised,** README row 26 and the guide of 0.4.5: «Золотистая карта мира в высоком разрешении подписана по-русски, как в переводе 1С».
- **Seen:** the map of the large translation, paler, with names in a handwritten letter.

![Above what the game shows now, below the golden map](../testcases/reports/2026-12-24_komp_ru_map_choice.webp)

## Repro

Full in Russian, any save, the page of the map. «Золотая дорога» begins with a curled handwritten letter: that is the map of the translation. On the golden one the same words stand in an upright printed letter.

## Forensics, three proofs

1. **The lists of files.** `komp_who_replaces.py .work/lua281/t1 T_cyrodiil_resized T_tes4semap`: each of the two pictures, the province and the Shivering Isles, stands in two archives of `~mods`, `SFRusTranslationTextures_P` and `zzz_ru_gold_4kmap_bymadis_P`, and in no third one.
2. **The loader says it at every start.** MSPR.log: «advice (high): zzz_ru_gold_4kmap_bymadis_P does nothing: all 2 of its files are replaced by mods that load over it (SFRusTranslationTextures_P)».
3. **The eye.** The still `.work/mods045/runs/r4a/map0.webp` of Full RU shows the handwritten names. Both pictures were taken out of their archives and laid side by side, the still fits the first one only.

## Root cause

Of two IoStore containers in `~mods` with one asset the FIRST name in the alphabet wins, measured on 23 December, [game map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md). `SFRus…` stands before `zzz_…`. The prefix `zzz_` was given to make the golden map win, that holds for old `.pak` archives and is the wrong way round here.

## What differs

| | Now, the map of the translation | The golden map |
|---|---|---|
| Province | 4096 × 4096, not compressed | 4096 × 4096, DXT1 |
| Shivering Isles | 2048 × 2048, not compressed | 4096 × 4096, DXT1 |
| Mean colour of the province | 155 138 117, greyer | 165 139 106, warmer |
| Names | Russian, handwritten letter | Russian, printed letter. The names looked at are the same words |

The colours are those of the files, the game lays its own light and shade over them.

## The fix, pack 0.4.6

- [x] **Nikolai has chosen the golden one.** The other way, the three files leave Full, is off.
- [x] **The step** `gold_map` of the composer, `tools/pack050/gold_map.py`: the three files are called `0000_ru_gold_4kmap_bymadis_P` now. The bytes are the same objects of the pack, so a player who updates loads nothing for it. In front of the translation it takes these two pictures alone, the other 254 stay as they are. Full in Russian only, a new mod for Fixed Vanilla is his word.
- [x] **The guard for the class,** `tools/archive_order.py`: `build.py` refuses a release with an archive all of whose assets stand in archives that win. It was red on the published 0.4.4 and on a composition without the step, and it names no other archive in eight variants. Its order was read in the game file, [game map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md).
- [x] **The look in the game,** 24 December 2026 07:55 to 08:25, [report](../testcases/reports/2026-12-24_komp046_gold_map_game.md), [still](../testcases/reports/2026-12-24_komp046_gold_map.webp), [cases](../testcases/TC_komp_gold_map285.md) G1 to G6. The province and the Isles are golden, all names are Russian.
- [x] **The texts,** done in branch `0.4.6` on 24 December: README row 26 in both languages, `docs/guide/mods.json` 1843. ⚠️ The branch 0.4.6 still has the words of the golden map, `main` has said since 24 December that another map opens. A merge of `main` brings that sentence in without a conflict, so the texts are looked at after it.

**TWINS:** searched «does nothing» in MSPR.log of run r5b, Full RU — found 1, this one. Beside it the loader names `DisplayDateTimeLocation`, whose name ends without `_P`, so the game's own files win over it, [bug 181](181_DONE_komp_clock_widget.md). GreenerGrass, [bug 282](282_DONE_komp_greener_grass_header.md), is another way to the same end.

**Hygiene:** NONE. **Functional run:** NONE, the fault was read from stills and logs of earlier runs.

## Decisions made without the owner

None.

## Links

[Epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3 · [bug 279](279_DONE_komp_fixed_ru_voices.md)

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The golden Russian map wins over the pictures of the large translation, and the composer refuses an archive nobody asks.
- Where: pack 0.4.6.
- How verified: Province, town and the Shivering Isles by eye, [report](../testcases/reports/2026-12-24_komp046_gold_map_game.md).
