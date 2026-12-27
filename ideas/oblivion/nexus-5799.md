# [Mainspring Loader MSPR](https://www.nexusmods.com/oblivionremastered/mods/5799)

> **Created:** 2026-12-20 · [KrinikOblivionSlowMotion](../../games/OblivionRemastered/mods/KrinikOblivionSlowMotion.md)
> **Status:** Installed 0.6.0 API 40. [Latest 0.6.1](https://www.nexusmods.com/oblivionremastered/mods/5799?tab=files) as of 20 December 2026. The 13 December main file also uses API 40. SDK download has API 39 headers.
> **Decided by him on 27 December 2026 17:32:** its part UE4SS Hook Pad leaves with 0.5.1, our UE4SS has the repair it stood in for. The loader stays.
> **Outbound:** No loader update requested. Local archive in the private pack's `_library/_nexus_notes/5799.md`.

## Description and compatibility

Galreonis team, uploaded by doordom. The loader hosts native DLLs and supplies the in-game Mods menu. The main 0.6.1 release changes spell reflection for Mastery 1.1.9. The Proton alternative is a separate download. Our native credit and slowdown observations use 0.6.0 only.

## [Posts](https://www.nexusmods.com/oblivionremastered/mods/5799?tab=posts)

Retrieved 2026-12-20 14:47–14:48 +03:00 via the project browser. Both pages read, 37 + 12 displayed entries, 48 distinct IDs after deduplicating the sticky entry, 21 from doordom. The page reported 47 comments, so coverage is by visible IDs only. One bug was listed separately. Visible description archived, collapsed content excluded.

- A player reported crashes with Menus Revamped. In reply 181641009 doordom indicated this crash was still under investigation in 0.6.1. No reproduction on our setup is claimed.
- In the SyncMap discussion (180652182, 181119843, 181379100), the author described support for both JSON and INI pairs and advised using a single writer when isolating a conflict. The configuration file is optional. Verify actual mappings and mods before changing the setup.
- Reports included Linux startup trouble, mixed loader configurations, controller navigation and an executable version mismatch. For conflicts compare the loaded files and matching run logs. The author distinguishes Mainspring from a mod manager and warns about other loaders competing for hid.dll.
- No confirmed remedy for the Quickbar weapon-switch blink in the visible replies. The knockout value mismatch observed locally is separate.

## The Mods page, MSPRModMenu.dll 1.1.2, verdict of the audit, epic 180, 24 December 2026: repair, two bytes

sha256 29a9d086ba6b, read without a source by `komp_dll_read.py` and measured in the open game by `komp_mspr_cost.py`, seats lua046 and lua046b.

- 🔴 **The closed page stops the game for 2 to 5 ms, twice a second at 60 frames.** Run r8a, Full RU 0.4.5 c7, hidden desktop, 24 December 04:26 to 04:28: 62 of 1853 frames took a millisecond and more, the worst 4.8 ms, all other frames 1 to 60 us. The limit for all mods together is 1 ms.
- **Why:** in play no menu of the player is up. The library then writes a line «diag: no player menu up» for its author, 10320, and for the word `live=` in that line it walks through every object of the game once in 30 frames, 11FE0 with the filter UserWidget. The answer is used in that line alone, ED1C8 has no other reader. The walk ends for good after 30 different lines of this kind, so a long evening gets rid of it and a new start brings it back.
- **The repair:** the branch at 10511, `0f 8d`, jge, becomes `90 e9`, jmp, two bytes. The author's own way out after 30 lines is then taken from the first frame on. The button of the page is found by other code, before and after it. [Bug 287](../../bugs/287_DONE_komp_mspr_walks.md). [NOT-TESTED in the game]
- The hook for messages belongs to the window of the game alone and stands only while the page is open. It hears no key of another program.
- The page is built ahead in the main menu, 444 widgets in 13 frames, the longest 2.1 ms. The list of 176 other mods is read on another thread, 8 ms.
- The loader itself, hid.dll, is not judged yet: it stands on the tick of the old core and on every call of ProcessEvent, for ten modules, five of them ours. **It carries a clock of its own,** read in the library on 24 December 2026, 0.6.0, sha256 b0fc1c781fbd: a file `MSPR/MSPR.ini` with `[FrameLog]`, `Enabled=1`, writes `MSPR/logs/frames-<start>.csv`, and its column `sdk` is the time inside the loader, frame by frame. The keys, D5A5 to D6C8: `SlowMs`, 25 by default, 0 writes every frame · `SummarySeconds`, 10 · `MaxFileMB`, 100. The pack ships no MSPR.ini, so it is off for players. One start answers the question, `testcases/tools/komp_mspr_frames.py`. [NOT-TESTED in the game]
- **Where the loader stands in our Full,** MSPR.log of run r8a, 24 December 2026, ten modules. In every call of the engine: `UObject::ProcessEvent`, `ProcessLocalScriptFunction`, every function of a blueprint, and `StaticConstructObject_Internal`, every new object. Once a frame: the tick of the old core, the point before the interface is drawn, the regeneration of health, magicka and fatigue. By an event: 14 places of a hit, a spell and a detection, the keys, saving and loading, a pair of a thing and its actor. Only the first two groups can cost in a calm scene, the column `sdk` will say how much.
- **«C++ exceptions» in its line about the session before are no fault of a mod.** Seven or eight in a whole session on the screen, runs r4a, r5a and r5b, and 3.9 in every second on the hidden desktop of the stand, look1, r2, r7a and r8a to r8c, with the same mods. Who throws them there was not looked for, a player has no hidden desktop.
