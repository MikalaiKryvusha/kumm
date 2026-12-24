# Bug 294 — The new eyes of H.U.E. never reach orcs and daedroth

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 seen in the game for both orcs and the daedroth, before and after, 24 December 2026, [report](../testcases/reports/2026-12-24_komp046_trials.md), [the daedroth](../testcases/reports/2026-12-24_komp294_daedroth.webp). Closed with the release of 0.4.6. Step `orc_eyes.py`, `feature/lua-one-thread`
**Severity:** S3 for the player, a promise of the guide is not kept: «У всех рас новые текстуры глаз», orcs have the old ones
**Version/build:** HUE-Vanilla_Replacer-Windows_P, [Nexus 108](https://www.nexusmods.com/oblivionremastered/mods/108), Bright - Whiter Sclera 1.0.4, file 15265, Full of both languages · **When/context:** 2026-12-24 13:02 +03:00 Minsk, the twins of [bug 293](293_DONE_komp_oblivionui_armour_icons.md), seat lua046h
**Goal:** Achieve. An orc and a daedroth look out of the eyes the author has drawn for them.
**Fixing:** this session. `main045g` decides whether it goes into 0.4.6.

## Symptom

![Irises of the game above, those of H.U.E. below: orc, daedroth and human, each colour and height](../testcases/reports/2026-12-24_komp294_irises.webp)

- **Expected:** orcs carry the iris of the lower row, 1024 pixels wide.
- **Actual:** they carry the one of the game, 256 pixels wide. The two pictures of the daedroth have the same size and another drawing.

## Repro

Without the game: `python -B -X utf8 testcases/tools/komp_never_asked.py <~mods>/KOMP_BATCH07 HUE`: 4 of 7 assets are not in the game, all four have a namesake there.

## Root cause

- The author packs `/Game/Materials/T_Iris_Orc_H`, `_M`, `T_Iris_Daedroth_H`, `_M`. The game has them in `/Game/Art/Character/Orc` and `/Game/Art/Creatures/Daedroth`. His other three, the iris and the white of everybody else, lie in `Materials` in the game too.
- He names all races since 1.0.2. The file we have is the newest one of 30 May 2025, read from the list of files on 2026-12-24, so an update does not repair it.
- The number of an asset is a hash of the name inside of its header. A file only moved to the right folder keeps the old number, tried with `retoc-5.8 to-zen`.

**TWINS:** `komp_never_asked.py` over all 81 archives once more, with a wider question: is there exactly one asset of this name in the game, in another folder. No other site. The copy of a robe in VanillaGauntletSleeveFix is meant so, four robes of Mankar in the same archive name it.

## The fix

`tools/pack050/orc_eyes.py` in `feature/lua-one-thread`, connected as `orc_eyes`. UAssetGUI writes the name anew in the four headers, the pictures go over as they are. The step ends only when the game knows the number of every asset under the same path.

**Hygiene:** two builds equal · taken apart again, seven assets, six irises byte for byte those of the author · `komp_never_asked.py` silent on the new archive, four assets on the old one · another archive is refused.
**Functional run:** two orcs and a daedroth from near, before and after, case T14 of [the trials](../testcases/TC_komp_trials180.md), pass.

## Decisions made without the owner

The repair itself, by his standing rule that faults of an author are repaired in our copy. The mod and its promise are already in the pack.

## Links

[Card 108](../ideas/oblivion/nexus-108.md) · [epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md)

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The eyes of H.U.E. reach the orcs and the daedroth.
- Where: pack 0.4.6.
- How verified: Both orcs and the daedroth, before and after, [report](../testcases/reports/2026-12-24_komp046_trials.md).
