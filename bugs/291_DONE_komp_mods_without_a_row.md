# Bug 291 — five mods of Full stand in no list, their authors are not named

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 the rows and the guard are written in `0.4.6` and `feature/lua-one-thread`, the public README of 0.4.5 has them since 24 December 10:23
**Severity:** S2: the README says «Все моды и их авторы перечислены в составе сборки», for four authors this was not true
**Version/build:** Full in all variants, seen in 0.4.1 by the bugs 251 and 254 and in 0.4.4, 0.4.5 and the trial pack of 0.4.6 by their catalogues, older packs were not asked · **When/context:** 2026-12-24 08:47 +03:00 Minsk, phase 1 of the audit of mods, the table of files and rows, seat lua046e
**Goal:** Avoid. No file in the pack that changes the game without a row that names its author and tells the player what it does.
**Fixing:** this session, pack 0.4.6.

## Symptom

- **Expected:** every mod of Full has a row in the README and in the guide, with its author and its page.
- **Actual:** the table held 151 mods. Five more are installed and work:

| Mod | Author | What it does | Evidence that it works |
|---|---|---|---|
| [Xorberax's Slow Motion Shortcut Wheel](https://www.nexusmods.com/oblivionremastered/mods/1201) 0.1.3 | Xorberax | the world goes at 0.1 while the shortcut wheel is open | UE4SS.log of 24 December 08:37, «has enabled.txt, starting mod». The effect itself [NOT-TESTED] |
| [Delete Spells](https://www.nexusmods.com/oblivionremastered/mods/2440) 1.0.3 | xConfused | left Shift and a click ask whether to delete the spell | the owner used it on 21 December, [bug 251](251_DONE_komp_delete_spells_ru.md) |
| [Block Experience Multiplied](https://www.nexusmods.com/oblivionremastered/mods/2776), 2x | EliLauff | use values of Block 1.5 and 1.0 become 3.0 and 2.0 | the last record of the load order |
| [Sneak Experience Multiplied](https://www.nexusmods.com/oblivionremastered/mods/2770), 2x | EliLauff | use values of Sneak 0.5 and 2.0 become 1.0 and 4.0 | the same |
| [Heavy and Light Armor Skill exp multiplier](https://www.nexusmods.com/oblivionremastered/mods/4045), 2x | SoraFlamingstar | Light Armor 1.5 becomes 3.0, Heavy Armor 1.5 becomes 2.5 | the same |

The heavy armor grows 1.67 times as fast and not twice: the author has doubled the number of 2006, 1.25, the remaster has 1.5 there.

## Root cause

The list of mods was written by hand from the folders of the archives. Nothing ever compared it with the files of the pack. The three plugins stood in [bug 254](254_komp_skill_descriptions.md) and Delete Spells in [bug 251](251_DONE_komp_delete_spells_ru.md), each time nobody asked for their rows. The card of Delete Spells even said that the mod had been withdrawn.

**INTENT:** the pack installs 156 mods; the README lists 151; its own sentence says that all of them and their authors are listed.

## Fix

- [x] Five rows in `docs/guide/mods.json` and in both tables of the README, the numbers and the counts with them: 156 mods, 147 with English text and voices. Public `0.4.6` 3585cb3. The names of the authors come from the pages at Nexus, asked on 24 December 2026.
- [x] The guard: `tools/pack050/owners.json` names the row of each of the 203 plugins, archives, libraries and scripts of Full, `owners.py` refuses a file without a row and a row without a file. In `test_build.py`, `test_every_file_of_full_has_a_row_with_its_author`, red on the list of 0.4.5 with these five.
- [x] The public README of 0.4.5 on `main`: done by main045f on 24 December 2026 10:23, public 4ffee4c, read back without a login. The printed guide of 0.4.5 is a file of the release and stays as it is.
- [ ] The wheel in the game: the time of the world while it is open, one step in an open game.
- [x] A line in the notes of 0.4.6 that names the four authors, both languages.
- The message of the public commit 3585cb3 says «since 0.1.0», nobody has looked that up. The versions above are the ones that were seen.

**TWINS:** searched all 203 units of Full in both languages, no other one is without a row. Fixed Vanilla has the files of Full it shares and the OblivionPerfFix, all named.

## Decisions made without the owner

The five rows say what the mods do, whether a mod stays in the pack is Nikolai's word. His choice of these five stands in the list of what he played, [candidates](../games/OblivionRemastered/PACK_CANDIDATES.md).

## Links

[Epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md) · [bug 251](251_DONE_komp_delete_spells_ru.md) · [bug 254](254_komp_skill_descriptions.md)

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: Five mods and their authors stand in the README, the guide and the notes, the composer refuses a file without a row.
- Where: pack 0.4.6.
- How verified: `test_build.py` of the candidate, 30 of 30, red on the list of 0.4.5.
- Not covered: the time of the world while the shortcut wheel is open, it goes on in testcases/TC_komp_wheel_slow.md.
