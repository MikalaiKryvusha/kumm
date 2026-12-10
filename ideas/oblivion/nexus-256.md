# Staffed - Staves and Weapons Charge Increased

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** Both x2 files are selected. UORP shares 10 and 129 weapon records respectively. KOMP charge-only compatibility patch installed locally.
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 256](https://www.nexusmods.com/oblivionremastered/mods/256) ? [owner decisions](../../plans/66_epic65_phase1_baseline_and_catalog.md)

**Effect.** Doubles the enchantment charge pool on selected staves and enchanted weapons.

**Compatibility.** The source plugins share 139 weapon records with UORP. They also carry differing weapon fields and some English names.

**Integration and remaining work.** Use KOMP_ChargeX2.esp generated from the effective current record stack after Bashed Patch. Keep both original x2 plugins inactive. The patch changes only ANAM with a 16-bit ceiling.

**Defects and verification.** One source-covered weapon already had charge 65,535. Gameplay needs a charge-use check. [Evidence](../../testcases/reports/2026-12-10_komp_charge_x2.md)
