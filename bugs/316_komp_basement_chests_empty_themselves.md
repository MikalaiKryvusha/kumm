# Bug 316 — two desks in the basements of bought houses empty themselves

**Status:** 🔴 OPEN · **Severity:** S1, things of a player are lost without a word
**Version/build:** House Basements · Krinik Modified in Full, every pack that holds it up to 0.5.0, both languages · **When/context:** 2026-12-27 17:06 +03:00, the audit of the old mods for what they take away, seat life21, [epic 180, phase 4](../../OblivionRemastered/plans/180_EPIC_audit_of_mods.md)
**Fixing:** this session, a row of 0.5.1, `basement_chests.py` by life21

**Goal vector.** Maintain: what the hero lays into any store of a house he owns lies there when he comes back. Avoid: a repair that empties the desk of a hero who uses it today.
**Done when** both desks are of a kind that does not come back, an old save keeps the things in them, and the desks are seen in the game.

## Symptom

A hero lays things into the desk in the basement of his house in Bruma or Cheydinhal. After the room is reset by the game, some days without him, the desk holds the clutter of a new one, his things are gone.

## Repro, not run yet

1. Buy the house in Bruma, go down into the basement, desk 000F26 at (-476, 255, -879). Cheydinhal: 002D86 at (687, 952, -745).
2. Lay a named thing into it, leave, wait until the room is reset.
3. Open the desk. **Expected:** the thing. **Actual, read in the records, not seen in the game:** the desk is filled anew.

## Forensics

47 stores are placed by HouseBasements.esp in the trial of 0.5.1, 45 of kinds that keep things, two of the kinds DeskClutterUpper01 and DeskClutterMiddle02 of the game with the flag «respawns» in DATA. Both are off until the basement is bought.

TWINS: the same audit asks every house of the hero in the pack, `.work/team21/life21/audit_treasure.md`. In the mods of 0.6.0 there were 19 more, repaired on 27 December 2026 in d7dc2e4 and never in a player's game.

## Links

[Game map](../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md), «What a mod of places and nature can break without a word» · EXP-0906
