# Bug 288 — six masters teach only up to 100 though the pack has lifted the limit

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 the repair stands in `0.4.6` and passes in the game with its control, 24 December 2026 09:19, [report](../testcases/reports/2026-12-24_komp046_teachers.md). DONE comes with the release
**Severity:** S2: every player of Full whose skill has passed 100, six of 21 skills
**Version/build:** Full in all four variants, published 0.4.4 and the trial pack of 0.4.6 · **When/context:** 2026-12-24 07:37 +03:00 Minsk, phase 3 of the audit of mods, seat lua046c
**Goal:** Achieve. Every master of the pack teaches a hero above 100, as [Simple Uncapped Skills](https://www.nexusmods.com/oblivionremastered/mods/2445) has set it.
**Fixing:** this session, pack 0.4.6.

## Symptom

- **Expected:** a hero with a skill above 100 and gold takes a lesson from the master of that skill. The mod gives all 21 masters the limit 255.
- **Actual, by the files:** Marana Rian (Sneak), Alawen (Marksman), Tooth-in-the-Sea (Alteration), Bralsa Andaren (Destruction), Torbern (Acrobatics) and Irene Metrick (Blunt) have 100 at the end of the load order. The other fifteen have 255.

## Repro

`BASE=<0.4.4> python -B -X utf8 tools/pack050/test_teachers.py` of the pack repository, `test_six_of_them_did_not`. In the game: skill above 100, the lesson of one of the six. Seen on 24 December 2026 09:18: the window refuses, «Этот человек не сможет помочь тебе тренироваться дальше.»

## Forensics

The field AIDT of the six records, byte 9 is the level up to which somebody teaches, through the load order, the same in all four variants:

| Plugin | Limit |
|---|---|
| Oblivion.esm, AltarESPMain.esp, the unofficial patch | 100 |
| SimpleUncappedSkills.esp, for three of them its patch for UORP too | 255 |
| **Traveling Npcs Carry Torches.esp** | **100** |
| Bashed Patch, 0.esp | 100 |

## Root cause

A plugin carries whole records. Traveling NPCs Carry Torches wants a torch for these travellers, brings the rest of the record as the game has it and stands behind the skills. The Bashed Patch has merged the things and taken the number of the last plugin.

**INTENT:** code gives 100; the mod of the skills sets 255 for its 21 masters; README row 97 says «Навыки можно развивать выше 100».

## Fix

- [x] The step `teachers` of the composer, `tools/pack050/teachers.py`: one byte in six records of every Bashed Patch of Full, the last word of the load order. The torches stay.
- [x] The guard, `test_teachers.py`: 21 masters at 255 at the end of the load order of every Full variant, red on 0.4.4 with these six.
- [x] **With the repair** Alawen teaches at Marksman 110: 110 to 111 for 1100 gold, and below 100 as before, both starts.
- [x] **Without it** the lesson at 110 is refused before our eyes, run r10d, 09:18, the same hero, the same gold.
- **The whole run,** one command, a Full edition is installed, the game is closed: `python -B -X utf8 testcases/tools/komp_teacher.py guest <lock name>`. The hero gets Marksman 110 and gold, the task of the master is set as done. T1 the lesson opens with an open button · T2 the skill grows by one · T3 with Marksman 60 she teaches in both starts. Control: the start `before`, the installed Bashed Patch, gives no lesson at 110.
- [ ] The line in the notes of 0.4.6 stands under `wait: teachers`, after the run `texts.py seen teachers "<report>"`.

**TWINS:** `testcases/tools/komp_plugin_undo.py` asked the whole load order for changes that a later plugin takes back to the value of the game: 155 fields. Every value was read on 24 December 2026:

| Group | Fields | Verdict |
|---|---|---|
| teachers, AIDT | 6 | **this bug** |
| things of guards and knights, CNTO | 18 | harmless: UORP takes one spare shirt and one pair of trousers out of the pocket of 11 guards, one archer gets his arrows once and no new ones, six knights of the Nine differ in the order alone |
| hair length, LNAM | 22 | harmless, the same number to the fifth digit |
| climate, water and frame of towns, WRLD | 45 | harmless, three defaults an editor writes into 15 towns, the same in each: climate 15F, water 18, an empty frame. The game has none there |
| light of ten rooms, XCLL | 10 | harmless, the same four bytes in each: fog from 0.0001 in place of 0. [AI] As far as known a cure for black rooms in the renderer of 2006 [/AI] |
| regions of cells, XCLR | 12 | harmless, the same regions in the other order, all twelve |
| XTLI of dungeons | 7 | the value of the game is back, right for six of them |
| scripts of horses, SCRO and SCDA | 11 | wanted, the Deluxe part of UORP adds the armour of the add-on |
| names of four ruins, FULL | 4 | wanted, the key of the text table is back, so the name is Russian again |
| the potion against vampirism, SCIT | 1 | harmless, three bytes of filler |
| filler of two factions, SNAM, and the lowest level of one man, ACBS, 1 in place of 0 | 3 | harmless |
| threat levels of the squares under the open sky, cell 023777, XXXX and XLRL | 2 | wanted: Little Locations and two guild mods drop the field of the remaster, UORP brings it back, [bug 290](290_DONE_komp_threat_level_of_dungeons.md) |
| pictures of five robes, ICON | 5 | ✖ **not repaired, on purpose,** 24 December 2026: the picture of 0.4.5 is a robe, the one of the patch a waistcoat, [review](../testcases/reports/2026-12-24_komp046_review.md), finding 2. Before that it was read as lost, small: Robes Unlocker takes the repair of UORP back, so the Robe of Deflection and its four sisters show a shirt in the inventory. The game keeps a picture for each path of this field, `Dynamic_Icons/menus/Icons/Clothes/robelc01/T_robelc01`. Repaired by the row `patch_fields` |
| script of the dark minion of Vile Lair, SCVR, SCRO | 2 | harmless: No Annoying Messages has the script of the game, UORP has a quest beside its own version, UOMPMinionFix, every 71 s. Both ask one flag, `KillCheck`, and the first takes it down, so a deed counts once. The quest reaches the variables of the script by number, the numbers are the same in both versions |
| spells of two Argonian tribesmen of Veyond and of both forms of Atrabhi, SPLO | 4 | **lost,** small: All Original Voices takes the lists of spells back, and the Bashed Patch has not merged them. Repaired by `patch_fields` |
| skeletons of Dulphumph gro-Urgash and Erver Devani, MODL | 2 | **lost,** small: an orc and a dark elf with the bones of a lizard, whether the remaster shows it is not known. Repaired by `patch_fields` |
| packages of Ilav Dralgoner, PKID, found by another question, two mods want one field | 1 | **lost,** small: the Bashed Patch has dropped `DEAkIlavCastWait` of the Deluxe quest of the time wound. The quest goes on without it, but the priest may walk about while he casts his spell on the hero. Repaired by `patch_fields` |
| last entry of the journal of «Mystery at Harlun's Watch», CNAM | 1 | wanted, the key of the text table is back, so the entry is Russian again |

## Decisions made without the owner

The repair stands in the Bashed Patch and not in the plugin of the torches: the file of the author stays as it came.

## Links

[Epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3 · [epic 176](../../OblivionRemastered/plans/176_EPIC_skills_without_end.md), skills without an end · [bug 273](273_DONE_komp_ru_alt_voice.md)

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: Six masters teach beyond 100 again, seven fields of the unofficial patch are back.
- Where: pack 0.4.6.
- How verified: One of the six masters with its control, [report](../testcases/reports/2026-12-24_komp046_teachers.md), the other five and the seven fields by the records of the composed pack.
- Not covered: the seven fields of the patch have not been seen in the game.
