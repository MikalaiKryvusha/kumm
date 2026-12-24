# Oblivion Damage Formula And Magicka Cost Skills Scaling Uncapper (OBSE)

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** SkillScalarUncapper.dll 1.3.1 remains loaded in OBSE. Startup evidence in batch 8. Gameplay above 100 remains to verify.
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 1846](https://www.nexusmods.com/oblivionremastered/mods/1846) ? [owner decisions](../../plans/66_epic65_phase1_baseline_and_catalog.md)

**Effect.** Allows skills above 100 to keep affecting weapon damage and spell costs.

**Compatibility.** Magic Skill Leveling Fixed provides a dedicated configuration for it. Attribute scaling is handled by the separate native plugin.

**Integration and remaining work.** Keep the installed OBSE 1.3.1 file 8078 and measure weapon damage and fixed-spell cost at effective skills 100 and 110.

**Defects and verification.** OBSE confirms the DLL loaded. Formula behavior above 100 still needs a game check. [Evidence](../../testcases/reports/2026-12-10_komp_batch8.md)

## Verdict of the audit, epic 180, 24 December 2026: keep

One hook at 68A9BD0, the price of a spell by the skill, without the limit of 100. Read in the open game, Full RU 0.4.5 c7, `komp_exe_live.py`: the change stands, no other library changes a place nearer than 64 bytes. No thread, no timer, nothing to do in a frame.
