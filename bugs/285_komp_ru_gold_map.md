# Bug 285 — the golden Russian map lies in Full and is never shown

**Status:** 🟡 proven, waits for the choice of Nikolai, which the coordinator asks in the morning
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

## Fix plan, one of two by his choice

- [ ] ❓ **Nikolai chooses,** picture above.
- **The golden one:** the three files of the archive get a name that stands before `SFRus…`, for instance `0000_ru_gold_4kmap_bymadis_P`. The composer row removes three and adds three, 12 MB for a player who updates. Full in Russian only, a new mod for Fixed Vanilla is his word.
- **The present one:** the three files leave Full, 12 MB less, with row 1843 of `mods.json`, the README and the guide.
- [ ] After either: one start in Russian, the page of the map in Cyrodiil and in the Shivering Isles by eye, MSPR.log without the line «does nothing».
- [ ] **The guard for the class:** the composer refuses an archive all of whose assets stand in archives with an earlier name. The tables of contents are enough for it, `komp_who_replaces.py` reads them the same way. It has to go red on this pair first.

**TWINS:** searched «does nothing» in MSPR.log of run r5b, Full RU — found 1, this one. Beside it the loader names `DisplayDateTimeLocation`, whose name ends without `_P`, so the game's own files win over it, [bug 181](181_komp_clock_widget.md). GreenerGrass, [bug 282](282_komp_greener_grass_header.md), is another way to the same end.

**Hygiene:** NONE. **Functional run:** NONE, the fault was read from stills and logs of earlier runs.

## Decisions made without the owner

None.

## Links

[Epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3 · [bug 279](279_komp_fixed_ru_voices.md)
