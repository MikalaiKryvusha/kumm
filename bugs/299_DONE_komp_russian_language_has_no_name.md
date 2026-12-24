# Bug 299 — The settings of the title menu say MISSING STRING TABLE ENTRY in place of «Русский»

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired and seen in the title menu of Full RU, 24 December 2026 16:52, «Русский (v1.0.1)», [report](../testcases/reports/2026-12-24_komp046_trials.md). Fixed Vanilla has the same step, its title menu is looked at with the candidate
**Severity:** S3 for the play, but every Russian player who opens the interface settings in the title menu reads it
**Version/build:** Full and Fixed Vanilla in Russian, 0.4.4 and 0.4.5, read in their files, seen in Full RU 0.4.5 · **When/context:** 24 December 2026, still `.work/mods045/runs/g7/m16_title1.webp`, seat main045g. Cause 2026-12-24 16:25 +03:00, seat main045h
**Goal:** Achieve. The row «Язык текста» names the language the player reads.
**Fixing:** this session, pack 0.4.6, open again since his word of 15:44.

## Symptom

- **Steps:** Russian edition, title menu, «Настройки», the page «Интерфейс», the row «Язык текста».
- **Expected:** «Русский (v1.0.1)», as Anna Segnet has written it, seen on 8 December 2026 before the pack had tables of MagicLoader.
- **Actual:** «MISSING STRING TABLE ENTRY».

## Root cause

The row asks the string table `ST_AltarDynamicTexts` for `LOC_AD_Settings_SettingOption_Russian`. The game has no such key, it knows no Russian. The translation brings the table with it, 1316 keys, `SFRusTranslationTextures_P`. MagicLoader has cooked the same table from the one of the game, 1315 keys, and its archive `!!!!_MagicLoader/MagicLoader_P` wins. It is the only key that is lost, all other rows are equal, compared on 24 December 2026.

## Fix

`tools/pack050/language_name.py`: the key goes back into the table of MagicLoader in both Russian editions, with the source text «Russian» of the translation. The translation file `ML_LocRes_P.pak` still holds the name with the checksum of that source, so the player reads the name she has written. 2.6 MB for Full, 8.2 MB for Fixed Vanilla to load at an update.

**Guard:** `test_language_name.py`, one key comes and nothing else moves, no key of the translation is lost, red on 0.4.4 by its own control line.
TWINS: every string table that stands in both archives was compared, there is one. The other nine tables of MagicLoader have no rival among the mods.

## Decisions made without the owner

The version «(v1.0.1)» behind the name stays, it is the author's.

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: The row of the text language names Russian.
- Where: pack 0.4.6.
- How verified: Main menu of Full and of Fixed Vanilla in Russian, [report](../testcases/reports/2026-12-24_komp046_c2_game.md).
