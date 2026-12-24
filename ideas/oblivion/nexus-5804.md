# Resource HUD - MSPR

**Created:** 2026-12-10 ? **Parent:** [KOMP mod intake](README.md) ? **Status:** Resource HUD MSPR 1.0.1 (inactive). batch 4, DLL present; module log rejects local executable even though Mainspring accepts it
**Outbound:** Effect, compatibility and integration evidence for this mod.

**Source:** [Nexus Mods 5804](https://www.nexusmods.com/oblivionremastered/mods/5804) ? [owner brief](28_oblivion_krinik_additional_mod_candidates.md)

**Effect.** Owner brief: Показывает числовые показатели здоровья, магии, запаса сил и изменения здоровья, добавляет шкалу опыта и часы. В декабрьском тесте версия 1.0.1 не активировалась из-за проверки версии игры. Проверить актуальную версию и работу с Mainspring Loader.

**Compatibility.** Identify the candidate file and compare the changed records, loose paths and container chunks to the active build. Use the existing catalog evidence as the starting point.

**Integration and remaining work.** Verify the exact version, dependencies and applicable localization. Record any overlap before installing.

**Defects and verification.** Record reproducible defects from the candidate check or later gameplay. Consult the current catalog evidence. [Evidence](../../games/OblivionRemastered/PACK_CANDIDATES.md)

## Verdict of the audit, epic 180, 24 December 2026: repair the clock, later write the numbers anew

- **What works for us: nothing.** On our stand the library compares the checksum of the game file, finds another one and switches itself off at every start, 0 ms. The other two numbers it compares are equal.
- **What works for others,** by the code: everything, on the game file its author built for. Numbers under the bars, a row of experience, a clock above the compass, on by default. With 0.4.5 that is the second clock there, [bug 286](../../bugs/286_DONE_komp_two_clocks_resource_hud.md).
- **README and guide** say the panel never appears. That is true on our stand alone.
- 0.4.6: the default of its clock goes to 0 in the composer. Then, by the order of Nikolai of 10 December in plans 84 and 85, numbers that do not depend on the game file: best in KrinikOblivionHUD, which owns the compass and the clock already. After that this library leaves.
