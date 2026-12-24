# Bug 290 — a third of the dungeons have lost their threat level in Full

> ✅ **DONE, pack 0.4.6.** The section at the end says how it was verified, the status lines below are history.

**Status:** 🔧 repaired and seen in the game, the row `threat_levels` stands in branch `0.4.6`, closed with the release
**Severity:** S2: every player of Full, 70 of 505 dungeon cells pick their creatures three levels too low or too high
**Version/build:** Full in all four variants, read in the published 0.4.4, so in 0.4.5 too. Fixed Vanilla has none of the four plugins and has lost nothing · **When/context:** 2026-12-24 07:49 +03:00 Minsk, phase 3 of the audit of mods, seat lua046d
**Goal:** Maintain. A dungeon of the pack is as dangerous as the game has made it.
**Fixing:** this session, pack 0.4.6.

## Symptom

- **Expected:** the remaster gives 505 cells of dungeons a threat level: 124 easy, 251 medium, 130 hard. Where the game sets a creature of a levelled list, the hero's level is taken with -3, 0 or +3 for it, and never below 1.
- **Actual, by the files:** at the end of the load order 152 of these cells carry no level, 32 easy, 82 medium and 38 hard ones. For the game that is an addition of 0. So Vilverin, the first ruin of nearly every hero, is no longer easy, and Niryastare, Malada and Silorn are no longer hard. For the 82 medium ones nothing changes.

## Repro

`BASE=<0.4.4> GAME=<game> python -B -X utf8 tools/pack050/test_restore.py` of the pack repository, `test_a_third_of_them_had_none`. In the game: `komp_threat.py`.

## Forensics

- **The field:** `XTLI` of a CELL, a number, 1 easy, 2 medium, 3 hard. Its name and values stand in the definitions of [xEdit](https://github.com/TES5Edit/TES5Edit/blob/dev-4.1.6/Core/wbDefinitionsTES4.pas), only for the remaster, and as `threat_level` in Wrye Bash. `Oblivion.esm` has none, `AltarESPMain.esp` brings them.
- **What the game does with it,** read in 1.512.105.0: 6616DD0 looks for the entry 61, `VExtraAltarThreatLevel`, of the cell and answers with `LowThreatLevelOffset`, `MediumThreatLevelOffset` or `HighThreatLevelOffset` of `VOblivionInitialSettings`, places 88C, 890 and 894, written as -3, 0 and 3 by the constructor 458C460. No entry gives 0. 66564D0, the filling of a cell, adds the answer to the level at 6656A35, holds 1 as the lowest and asks the levelled list with it, 68B5ED0.
- **Under the open sky** the same comes from a grid of the world, `XLRL` of the cell 023777, entry 62, 6616EB0. Little Locations and two guild mods drop it, the unofficial patch brings it back, so it stands in Full.

| Plugin that stands last | Cells without a level |
|---|---|
| RespawningVarlaAndWelkyndStones.esp | 80 |
| KnightsOfNineRadiantDungeonQuests.esp | 61 |
| MagesGuildRadiantNecroQuests.esp | 7 |
| Bashed Patch, 0.esp | 4 |

CountyBounties.esp drops 50 as well and stands in front of the others.

## Root cause

A plugin carries whole records. These four want a stone, a quest or a door in the dungeon and bring the cell along. They were saved by a tool that does not know the field of the remaster, so it was gone.

**Nobody of the authors wanted it.** Their pages on Nexus, read on 24 December 2026 07:57, [1895](https://www.nexusmods.com/oblivionremastered/mods/1895), [3858](https://www.nexusmods.com/oblivionremastered/mods/3858), [5478](https://www.nexusmods.com/oblivionremastered/mods/5478) and [5724](https://www.nexusmods.com/oblivionremastered/mods/5724), speak of stones that come back and of quests, not of the strength of enemies. The two mods of roymend and the stones carry 107, 100 and 84 cells that have a level in the game, every one of them without the field and none with another level.

**INTENT:** the pack leaves 152 dungeons without a level; the game sets 505; nobody of the authors speaks of it and no text of the pack promises it.

## Fix

- [x] The row `threat_levels` of the composer, `tools/pack050/restore.py`, 1b61226: the last level of the load order goes into the record that stands last. It can be taken out alone. The row `patch_fields` beside it gives back twelve small fields of [bug 288](288_DONE_komp_teachers_above_100.md) the same way.
- [x] The guard, `test_restore.py`: 505 levels at the end of the load order of every Full variant, red on 0.4.4 with 152. `still_lost` asks a finished pack.
- [x] **The game,** 24 December 2026 08:07 to 08:16, `komp_threat.py`, [report](../testcases/reports/2026-12-24_komp046_threat.md), [cases](../testcases/TC_komp_threat290.md): one hero of one level. Veyond, seven trolls of the third kind became seven of the second. Fort Facian, two skeleton heroes and a faded wraith became two dread zombies and a skeleton champion. Vilverin, six guardians among nine skeletons became none among ten.
- [x] A line in the notes of 0.4.6, public 2ea2c00.

**TWINS:** every field of every record of the game that is not there any more at the end of the load order, 9588 records, 403 fields, placed things left out. The remaster's own fields: only this one. Of the other 251 the unofficial patch takes out 192, conditions, packages and scripts, that is its work, the Bashed Patch 56, and three by two mods of weather and ruins. They were counted and not read one by one.

## Decisions made without the owner

The levels are those of the game, no new balance: a dungeon that a mod has changed keeps the level the game gave it.

## Links

[Epic 180](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md), phase 3 · [the birth of a creature](../../OblivionRemastered/researches/132_birth_paths.md) · [bug 288](288_DONE_komp_teachers_above_100.md), the same cause

## ✅ STATUS: DONE (2026-12-24 23:16 +03:00)

- What was done: 152 dungeons and one cave have their threat level again.
- Where: pack 0.4.6.
- How verified: Three places in the game, [report](../testcases/reports/2026-12-24_komp046_threat.md), all of them by the records.
- Not covered: Nikolai may still take it out, the question lies with him.
