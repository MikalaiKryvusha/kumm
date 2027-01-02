# Bug 316 — two desks in the basements of bought houses empty themselves

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

## 28 December 2026 · Earlier instructions, superseded at 18:30 Minsk

[OWNER] 18:10:58 Minsk · «Как вы меня заебали этими вещами в подвале блять!!! Целый день блять их хотите проверить и до сих пор не проверили!»

[OWNER] 18:11:38 Minsk · «Я скоро нахуй разозлюсь и скажу хуй забить на эти вещи, если вы в течение часа не закроете этот вопрос!»

[Owner decision](../PROJECT_HISTORY.md#28-december-2026--scope-of-the-storage-check). Dedicated checks ended on 28 December. [Installed d12 evidence](../testcases/reports/2026-12-28_coord34.md). Both actual deposits remained on reopening. No further dedicated runs requested.

**Status:** Corrected templates in 0.6.0. Live transfer and immediate reopening verified. No observation of an old deposit across upgrade or a natural room reset.
**Version/build:** House Basements · Krinik Modified in Full, every pack that holds it up to 0.5.0, both languages · **When/context:** 2026-12-27 17:06 +03:00, the audit of the old mods for what they take away, seat life21, [epic 180, phase 4](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md)
**Correction:** included in 0.6.0, `basement_chests.py` by life21

**Goal vector.** Maintain: what the hero lays into any store of a house he owns lies there when he comes back. Avoid: a repair that empties the desk of a hero who uses it today.
**Done when** both desks are of a kind that does not come back, an old save keeps the things in them, and the desks are seen in the game.

## Symptom

A hero lays things into the desk in the basement of his house in Bruma or Cheydinhal. After the room is reset by the game, some days without him, the desk holds the clutter of a new one, his things are gone.

## Original reproduction scenario

1. Buy the house in Bruma, go down into the basement, desk 000F26 at (-476, 255, -879). Cheydinhal: 002D86 at (687, 952, -745).
2. Lay a named thing into it, leave, wait until the room is reset.
3. Open the desk. **Expected:** the thing. **Actual, read in the records, not seen in the game:** the desk is filled anew.

## Forensics

47 stores are placed by HouseBasements.esp in the trial of 0.5.1, 45 of kinds that keep things, two of the kinds DeskClutterUpper01 and DeskClutterMiddle02 of the game with the flag «respawns» in DATA. Both are off until the basement is bought.

TWINS: the same audit asks every house of the hero in the pack, `.work/team21/life21/audit_treasure.md`. In the mods of 0.6.0 there were 19 more, repaired on 27 December 2026 in d7dc2e4 and never in a player's game.

## 28 December · historical d8 storage audit

The two reset flags are absent from the winning desk templates on d8. The 47 placements comprise 46 references owned by HouseBasements and its override of Oblivion.esm:03CA40. The old Bruma desk 000F26 used 024466 and now uses 00514A. Cheydinhal 002D86 changed from 024458 to 005137. Both preserve the room, purchase parent, initial disabled flag and default contents. See [the independent checks and limits](../testcases/reports/2026-12-28_komp060_team30.md).

The old probe creates arrows at the destination. It cannot verify a debit from the player, retrieval or a cell reset. Check both inventories through a real transfer and return, two protected cold loads, independent 24 and 73 hour branches and a same-house witness. Keep the migration case open.

## Links

[Game map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), «What a mod of places and nature can break without a word» · EXP-0906

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the two desks stand on templates without the flag that fills them anew.
- Where: pack 0.6.0.
- How verified: both deposits lay there on reopening, [d12](../testcases/reports/2026-12-28_coord34.md). KRINIK ended the checks on 28 December 2026. Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
