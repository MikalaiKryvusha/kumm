# Faster Sleep and Wait – OBSE

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** Faster Sleep and Wait 1.0.4 (loaded). batch 1, `FasterSleepWait.dll`; one of three OBSE plugins in 01:59 run
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 1659](https://www.nexusmods.com/oblivionremastered/mods/1659) ? [owner brief](28_oblivion_krinik_additional_mod_candidates.md)

**Effect.** Owner brief: Ускоряет сон и ожидание. Сверить запуск с журналом OBSE.

**Compatibility.** Identify the candidate file and compare the changed records, loose paths and container chunks to the active build. Use the existing catalog evidence as the starting point.

**Integration and remaining work.** Verify the exact version, dependencies and applicable localization. Record any overlap before installing.

**Defects and verification.** Record reproducible defects from the candidate check or later gameplay. Consult the current catalog evidence. [Evidence](../../games/OblivionRemastered/PACK_CANDIDATES.md)

## Verdict of the audit, epic 180, 24 December 2026: keep

One hook at 6794350, the step of the time while the hero sleeps or waits. Read in the open game, Full RU 0.4.5 c7, `komp_exe_live.py`: the change stands, no other library changes a place nearer than 64 bytes. No thread, no timer, nothing to do in a frame.
