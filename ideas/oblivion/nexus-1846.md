# Oblivion Damage Formula And Magicka Cost Skills Scaling Uncapper (OBSE)

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** SkillScalarUncapper.dll 1.3.1 remains loaded in OBSE. Startup evidence in batch 8. Gameplay above 100 remains to verify.
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 1846](https://www.nexusmods.com/oblivionremastered/mods/1846) ? [owner decisions](../../plans/66_epic65_phase1_baseline_and_catalog.md)

**Effect.** Allows skills above 100 to keep affecting weapon damage and spell costs.

**Compatibility.** Magic Skill Leveling Fixed provides a dedicated configuration for it. Attribute scaling is handled by the separate native plugin.

**Integration and remaining work.** Keep the installed OBSE 1.3.1 file 8078 and measure weapon damage and fixed-spell cost at effective skills 100 and 110.

**Defects and verification.** OBSE confirms the DLL loaded. Formula behavior above 100 still needs a game check. [Evidence](../../testcases/reports/2026-12-10_komp_batch8.md)
