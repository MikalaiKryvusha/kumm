# Bug 322 · Varla and Welkynd stone visibility and five unmatched placements

> ✅ **DONE, pack 0.6.0.** The section at the end says how it was verified, the status lines below are history.

**Status:** the cause is proven and repaired on the stand on 1 January 2027, d40 carries it. Severity S2, every player of Full misses 722 stones in 86 ruins. Full 0.5.0 has the same files. Fixed is outside this change. The five unmatched placements below stay open and hold nothing up.

## Evidence

28 December, 00:11 Minsk. Replayed the [independent d6 check](../.work/coord29/stones/README.md) with only the input directory and expected catalogue digest changed to d7. Run `python -B -I -X utf8 .work/coord29/d7/check_stones.py`. All four Full variants lack the two explicit mappings, all four Fixed variants omit the plugin. Exit 0 means the discrepancy was reproduced. The [d7 log](../.work/coord29/d7/check_stones.log) records the slots. Require the actual ACTI keys in TESSync.AllForms as well as a visual check. A successful readback of configured keys alone cannot detect an omitted key.

The [d7 check](../testcases/reports/2026-12-28_komp060_d7.md) reports both ACTI records as inherited in all four Full variants. The f17 plugin already had the same two records without explicit SyncMap entries. Only the two scripts changed. Their OnActivate and OnReset handlers cannot prove the engine renders the activators.

- Run `python -B -I -X utf8 .work/coord29/stones/check.py` for the d6 load order and mesh checks. Both ACTI records have the legacy mesh name of their stock MISC counterparts. This is insufficient to substitute an item blueprint for an activator. In Anutwyll, match EDF, EE0, EE1, EE2 in RespawningVarlaAndWelkyndStones.esp against disabled Oblivion.esm references 0BB9E8, 0A46CB, 0A46B3, 0A46C9 respectively.
- Run `python -B -X utf8 .work/coord29/stone_pairs.py` with GAME pointing at the game root for d7. Verify against Oblivion.esm, using original positions rather than the disabled references at Z -30000. In 86 cells, 727 disabled references correspond to 722 placements (51 Varla, 671 Welkynd). 721 match exactly by cell, type and position. Wendelbek04 has one replacement, 001F21, displaced by 19.47 units from 04C478. This leaves five Welkynd references without individual counterparts. The plugin wins on all four orders. These counts do not establish which overlap was intentional.

| Cell | Disabled stock reference | Nearest replacement already paired | Distance from Oblivion.esm position |
|---|---|---|---|
| Wendelbek04 | 04C529 | 001F1A | 2.54 |
| Beldaburo02 | 05DAC3 | 000F20 | 2.54 |
| Belda02 | 025354 | 000F02 | 2.54 |
| Ceyatatar03 | 0CA7DB | 000F2C | 2.54 |
| Piukanda | 0A05E0 | 001E28 | 512 |

AltarESPMain.esp also moves 05DAC3 and 0A05E0 slightly in height before the stone plugin disables them. Check the actual winning stock transforms in the clean control.

## 28 December · Full d8 and the winning placements

The table above compares against Oblivion.esm alone. The [d8 audit](../testcases/reports/2026-12-28_komp060_team30.md) found 193 AltarESPMain overrides. In Belda02 the distance from 0252E2 to 000F02 changes from zero to 6.0015. The remaining distance from 025354 is 2.5408. The nearest original for 000F02 has therefore changed. Preserve both identities for the live comparison. In Piukanda the nearest replacement for 0A05E0 lies 512.006 units away and already matches 0A05BF. The five unpaired positions are geometric evidence only. Do not infer the number of lost pickups.

## 1 January 2027 · The stones did not exist, two lines bring them back

INTENT: the plugin switches the stones of the game off and puts its own in their places. The player shall see, take and later find them again, the word of KRINIK in plan 180, card 1895. In d39 not one of the 722 was made.

- **Cause.** Unreal makes a placed thing only when its record has an entry in TESSync.AllForms. 000ED9 and 000EDA had none. The author ships a model map and names it as a must on [his page](https://www.nexusmods.com/oblivionremastered/mods/1895), it never came into the pack. The inventory of 0.1.0 had noted the missing file, games/OblivionRemastered/FULL_010_INVENTORY.md.
- **Control.** In one room the same console line made both stones of the game and neither of the two of the mod, [run 1](../testcases/reports/2027-01-01_coord60.md#stones).
- **Repair.** Data/SyncMap/RespawningVarlaAndWelkyndStones.ini with VarlaStone and WelkyndStone of the game, composer row tools/pack050/stone_models.py, Full alone. MSPR reads it at the start.
- **Seen with it.** Anutwyll02 and Vilverin03, the prompt, one stone for one press, the count kept over a load, both back after five days and taken again.

TWINS: 39 records without a model in every Full variant, counted with their placements by .work/coord60/missing.py. 722 placements are the two stones. 26 activators and two trigger zones of the Unofficial Patch are placed once each and are helpers nobody is meant to see. The other records, two of Little Locations, the tome of the guild, five robes and the token of the shops, stand nowhere in the world. None of them is a thing a player misses.

Fixing: this session, d40.

## Acceptance

- [ ] Compare clean and Full with a fresh protected slot. Inspect meshes, collision, visible activation prompt, placement and the number of distinct usable stones before activating. Stop on missing targets. Start with Anutwyll and Piukanda.
- [ ] Distinguish intentional overlap removal from a missing independent stone. Do not duplicate near-coincident placements or reuse cross-type assets without validation.
- [ ] Follow the reset cases in the private tree, testcases/wild21_reset.md. Require one reward, absence at 24 h, independent cell-reset witnesses and one more reward after reset. Check old saves, reload and cost. No forced reset or blind activation as a substitute.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2027-01-02 17:36 +03:00)

- What was done: the two stones of the mod have their models, 722 stones in 86 ruins are there again.
- Where: pack 0.6.0.
- How verified: seen, taken, back after five days and taken again in two ruins, [run](../testcases/reports/2027-01-01_coord60.md#stones). Public since 2 January 2027, [the release](../testcases/reports/2027-01-02_release060.md).
- Not covered: five placements without a partner, they hold nothing up.
