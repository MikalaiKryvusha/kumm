# Plan 68 — KOMP launcher and pack 0.1.0

> **Parent:** [Epic 65, First official delivery](65_EPIC_krinik_oblivion_mod_pack.md#first-official-delivery) · [Windows prototype](67_epic65_phase1_komp_launcher_development_entry.md).
> **Status:** In progress. Strict independent review for each finished code change in this chat `[OWNER]` 2026-12-10 21:00 +03:00. Autonomous work with voice calls for owner decisions `[OWNER]` 2026-12-10 20:59 +03:00.

## Goal vector and acceptance

- **Achieve.** The player can install and remove KOMP 0.1.0 through Launcher 0.1.0. On the Windows stand the final profiles, installed file hashes and plugin order match the catalog. Removal restores the original hashes and preserves foreign files and saves.
- **Maintain.** Both editions offer Russian with text and voices and English with stock text and voices. The run checks Russian menus, subtitles and spoken dialogue and compares stock voice hashes after switching to English or removing the pack. A playable pack reaches the menu, enters the game, saves and reloads on a supported game copy.
- **Avoid.** A wrong game build, edited destination, invalid payload or interrupted operation cannot leave a partial pack presented as installed. The native stand observes each refusal and recovery. The release inventory traces each dependency to its selected archive and distribution evidence.

The [parent epic](65_EPIC_krinik_oblivion_mod_pack.md#first-official-delivery) sets the work order. The lighting intake below belongs to the Full MVP milestone.

## Work

- [x] Build and run the read-only prototype on the existing Windows stand.
- [x] Apply a confirmed plan under a per-game file lock. Check the planned inputs and payload before changing game files. Keep the original files and recover an interrupted operation. The eighth independent review found no remaining defects in the reviewed launcher code.
- [x] Connect the native window to apply, remove and recover. Run the packaged app with four combinations on synthetic data. On the isolated game copy, apply Full RU, reduce to Fixed RU, switch to Full EN and remove. Confirm the original plugins and three voice archives by hash.
- [ ] Reconcile and verify the [approved 0.1.0 inventory](../games/OblivionRemastered/PACK_BASELINE.md#approved-inventory-for-010) in the game. The existing pre-lighting candidate passed the file path. [Startup crash investigation](../bugs/165_DONE_komp_010_startup_game_thread_stack_overflow.md) identified a recursive display callback on the stand.
- [ ] Add all seven entries in the author's Rabbit's Real Lights series to the Full build. `[OWNER]` 2026-12-10 21:52 +03:00. Pin the six place plugins and settle the engine-settings delivery for Real Lights and Landscapes before re-cutting the Full manifest. [Author's files](https://www.nexusmods.com/oblivionremastered/users/39671525?tab=user+files).
- [ ] Re-cut the candidate pack after the lighting intake. The current two local archives have been built and read back. The public release follows gameplay acceptance and authorization.
