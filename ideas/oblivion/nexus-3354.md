# KillSlowMotion

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** The owner selected kill slow motion. Retained two-second file 11496. Pair compatibility work with 1201 is pending.
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 3354](https://www.nexusmods.com/oblivionremastered/mods/3354) ? [owner decisions](../../plans/66_epic65_phase1_baseline_and_catalog.md)

**Effect.** Slows the game for two seconds after a player kill in the selected variant.

**Compatibility.** Competes for global time dilation with the wheel. The original also loops on a controller lookup at startup.

**Integration and remaining work.** Use 11496 as the source, remove the busy wait and share slowdown state with the wheel. Test nested triggers.

**Defects and verification.** The source shows both hazards. Runtime admission is pending. [Evidence](../../testcases/reports/2026-12-10_komp_batch7.md)
