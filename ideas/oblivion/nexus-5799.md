# [Mainspring Loader MSPR](https://www.nexusmods.com/oblivionremastered/mods/5799)

> **Created:** 2026-12-20 · [KrinikOblivionSlowMotion](../../games/OblivionRemastered/mods/KrinikOblivionSlowMotion.md)
> **Status:** Installed 0.6.0 API 40. [Latest 0.6.1](https://www.nexusmods.com/oblivionremastered/mods/5799?tab=files) as of 20 December 2026. The 13 December main file also uses API 40. SDK download has API 39 headers.
> **Outbound:** No loader update requested. Local archive in the private pack's `_library/_nexus_notes/5799.md`.

## Description and compatibility

Galreonis team, uploaded by doordom. The loader hosts native DLLs and supplies the in-game Mods menu. The main 0.6.1 release changes spell reflection for Mastery 1.1.9. The Proton alternative is a separate download. Our native credit and slowdown observations use 0.6.0 only.

## [Posts](https://www.nexusmods.com/oblivionremastered/mods/5799?tab=posts)

Retrieved 2026-12-20 14:47–14:48 +03:00 via the project browser. Both pages read, 37 + 12 displayed entries, 48 distinct IDs after deduplicating the sticky entry, 21 from doordom. The page reported 47 comments, so coverage is by visible IDs only. One bug was listed separately. Visible description archived, collapsed content excluded.

- A player reported crashes with Menus Revamped. In reply 181641009 doordom indicated this crash was still under investigation in 0.6.1. No reproduction on our setup is claimed.
- In the SyncMap discussion (180652182, 181119843, 181379100), the author described support for both JSON and INI pairs and advised using a single writer when isolating a conflict. The configuration file is optional. Verify actual mappings and mods before changing the setup.
- Reports included Linux startup trouble, mixed loader configurations, controller navigation and an executable version mismatch. For conflicts compare the loaded files and matching run logs. The author distinguishes Mainspring from a mod manager and warns about other loaders competing for hid.dll.
- No confirmed remedy for the Quickbar weapon-switch blink in the visible replies. The knockout value mismatch observed locally is separate.

## The Mods page, MSPRModMenu.dll 1.1.2, verdict of the audit, epic 180, 24 December 2026: keep

sha256 29a9d086ba6b, read without a source by `komp_dll_read.py`, seats lua046 and lua046b.

- The hook for messages belongs to the window of the game alone and stands only while the page is open. It hears no key of another program.
- One handler in every frame, 137E0, also with the page closed. It takes its own time in every frame and writes a line for a slow one. In the log of run r7a, 24 December 03:50: page closed, ours 0 ms in each of the slow frames, 1 ms once in the main menu.
- The page is built ahead in the main menu, 444 widgets in 13 frames, the longest 2.1 ms. Not during play.
- The list of 176 other mods is read on another thread, 8 ms.
- **The average in the game:** `komp_mspr_cost.py <pid>`. [NOT-TESTED in the game]
- The loader itself, hid.dll, is not judged yet: it stands on the tick of the old core and on every call of ProcessEvent, for ten modules, five of them ours.
