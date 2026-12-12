# Arena Alive

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** Reviewed 2026-12-12, not installed. Nikolai asked whether it conflicts.
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 5809](https://www.nexusmods.com/oblivionremastered/mods/5809) ? [owner brief](28_oblivion_krinik_additional_mod_candidates.md)

**Effect.** Owner brief: Расширяет зрительские бои на арене Имперского города, добавляет разные составы бойцов и серии со ставками. Требует UE4SS, TesSyncMapInjector и MagicLoader. Проверить порядок плагинов с UORP и Deluxe, а также сохранение и загрузку во время серии.

**Compatibility.** Identify the candidate file and compare the changed records, loose paths and container chunks to the active build. Use the existing catalog evidence as the starting point.

**Integration and remaining work.** Verify the exact version, dependencies and applicable localization. Record any overlap before installing.

**Defects and verification.** Record reproducible defects from the candidate check or later gameplay. Consult the current catalog evidence. [Evidence](../../games/OblivionRemastered/PACK_CANDIDATES.md)

Nexus file 24326 and Arena Infinitum share only the identical ArenaCombatantsHolding cell record (0018AE56) by master and FormID. No shared quest ID. The author warns that pending matches can block betting. Test both orders and reload before proposing inclusion. [Report](../../../OblivionRemastered/researches/92_mod_report.md).
