# NL-Tag Remover

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** NL-Tag Remover 1.3.3 (present). batch 6, `NLTagRemover.dll`; later OBSE log recheck owed
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 473](https://www.nexusmods.com/oblivionremastered/mods/473) ? [owner brief](28_oblivion_krinik_additional_mod_candidates.md)

**Effect.** Owner brief: Убирает тег [NL] из названий предметов, добавленных или изменённых ESP-плагинами. Сверить запуск с журналом OBSE.

**How it works** (23 December 2026, 1.512.105.0). Its log names the offset 0x7D7B56C and says «Tag patch applied», in the game file the text `[NL]` stands there. The code of the plugin was not read. [Game map, «The tag [NL]»](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md).

**Compatibility.** Identify the candidate file and compare the changed records, loose paths and container chunks to the active build. Use the existing catalog evidence as the starting point.

**Integration and remaining work.** Verify the exact version, dependencies and applicable localization. Record any overlap before installing.

**Defects and verification.** Record reproducible defects from the candidate check or later gameplay. Consult the current catalog evidence. [Evidence](../../games/OblivionRemastered/PACK_CANDIDATES.md)

## Verdict of the audit, epic 180, 24 December 2026: keep

It empties the text `[NL]` at 7D7B56C once at the start. Read in the open game, Full RU 0.4.5 c7, `komp_exe_live.py`: the change stands, no other library changes a place nearer than 64 bytes. No thread, no timer, nothing to do in a frame.
