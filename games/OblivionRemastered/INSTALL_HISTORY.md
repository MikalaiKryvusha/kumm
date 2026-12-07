# Oblivion Remastered — Install History and Rollback

> **Created:** 2026-12-07 · **Parent:** plans/64_epic63_phase1_minimal_russian_base.md
> **Status:** 🔧 phase 1 placed by hand and launched in Russian through OBSE64 (2026-12-07 23:45); the voice package and the first controllable scene are still open; the perf-fix benchmark runs
> **Outbound:** INSTALL_HISTORY_ru.md (the owner's Russian reading copy)

`[OWNER]` asked on 2026-12-07 23:36 to record how the build was installed and how to roll it back. This file is the
English canon; the owner reads INSTALL_HISTORY_ru.md. Paths use `<game root>` (the folder with OblivionRemastered.exe)
and `<game folder>` (its parent, which holds `_downloads`, `_staging` and `_rollback`); the real local paths stay out of
this public repository.

## How the game starts

- The desktop shortcut «Oblivion Remastered — русская сборка» runs `wscript.exe <game root>/launch_obse_hidden.vbs`
  (since 2026-12-08 01:01, on the owner's word «можно что бы обсе эту консоль не показывал на запуске?»), which starts
  `OblivionRemastered/Binaries/Win64/obse64_loader.exe` from its folder with window style 0, so the loader's console
  stays hidden; the game gets a normal window. Icon from `<game root>/OblivionRemastered.exe`.
- OBSE64 is injected by its loader; UE4SS loads itself through its `dwmapi.dll` proxy in the same Win64 folder.
- MagicLoader does not have to run at every start. Run `<game root>/MagicLoader/MagicLoader.exe` once after any
  change to the json files in `Data/MagicLoader` or to Plugins.txt; it rebuilds its paks from a cache.

## What is installed (2026-12-07, by hand, no mod manager)

| Component | Version | Source | Placed into |
|---|---|---|---|
| MagicLoader 2 | 2.9b | Nexus 1966, file 20962 | `<game root>/MagicLoader/` |
| MagicLoader Russian Language Support | 1.0 | Nexus 1966, file 18318 | `Data/MagicLoader/ru.lang` |
| OBSE64 | 0.2.2 (runtime 1.512.105) | Nexus 282, file 19246 | `Binaries/Win64/` (dll, loader, readme, src) |
| Address Library for OBSE plugins | v2 all-in-one (1.512.105.0) | Nexus 4475, file 19280 | `Binaries/Win64/OBSE/Plugins/versionlib-*.bin` |
| UE4SS for Oblivion Remastered | 3.0.1.a stable | Nexus 32, file 14056 | `Binaries/Win64/dwmapi.dll`, `Binaries/Win64/ue4ss/` |
| Unofficial Oblivion Remastered Patch (UORP) | 1.0.9 | Nexus 477, file 17138 | `Data/` |
| UORP — Deluxe | 1.0.2 | Nexus 477, file 14232 | `Data/` |
| UORP-RU (Deluxe variant of its installer) | 1.0.3 | Nexus 3312, file 14576 | `Data/` + `Data/MagicLoader/` json |
| Russian text and textures, Segnetofaza | 1.0.1 | owner's archive `OblivionRemastered_rus_101.rar` | `Content/Paks/~mods/` |

`Data` = `<game root>/OblivionRemastered/Content/Dev/ObvData/Data`. Plugins.txt gained three lines after
`AltarESPLocal.esp`, in this order: `Unofficial Oblivion Remastered Patch.esp`,
`Unofficial Oblivion Remastered Patch - Deluxe.esp`, `Unofficial Oblivion Remastered Patch - RU.esp`.

MagicLoader's first run (23:36) found the Russian text pak, enabled its Russian localization and cooked
`~mods/!!!!_MagicLoader/MagicLoader_P.*` and `~mods/ÿÿÿÿ_MagicLoader/ML_LocRes_P.pak`.

Not installed in phase 1: the voice package (SynthVoiceRu is not downloaded; the Shimon Mood v1.0 archive is verified and
staged), every gameplay/UI/visual mod of the RFAB 2.1 bundle, Simple BP Mod Loader, Ultimate ASI Loader, the
performance fix.

## Chronology

| Time | Step |
|---|---|
| 23:30 | Nexus file lists read in the KUMM debug Chrome after the owner logged in; RFAB 2.1 matched Nexus for OBSE64, Address Library and UORP, MagicLoader there was 2.9 (Nexus has 2.9b). |
| 23:31–23:35 | Originals downloaded from Nexus into `<game folder>/_downloads/nexus/`, unpacked into `<game folder>/_staging/nexus/`. |
| 23:35 | Plugins.txt backed up; loaders copied file by file (an existing file stops the copy). |
| 23:36 | UORP stack, ru.lang, Plugins.txt lines and the four text paks placed; MagicLoader cooked. 228 placed + 7 generated files listed for rollback. |
| 23:37 | Rollback script dry run: 235 files, Plugins.txt restore. |
| 23:38–23:41 | `obse64_loader.exe` exits with 0xC000001D before its log. Cause: an OBSE64 assertion after `SHGetFolderPath(My Documents)` fails, because Windows Defender Controlled Folder Access blocks the loader from `%userprofile%\Documents` (Defender event 1123). Earlier copies of the game executable were blocked the same way (dozens of 1123 events), so saves would fail as well. Not a UE4SS fault: the crash stays with `dwmapi.dll` renamed. |
| 23:42 | Adding the three executables to the Controlled Folder Access allow-list was refused to the agent by the harness; the owner decides. |
| 23:43 | Desktop shortcut created. |
| 23:45 | The owner switched ransomware protection (Controlled Folder Access) off. The loader started the game: `obse64_loader.txt` read version 1.512.105.0, `obse64.txt` ended with `init complete`; UE4SS 3.0.1 found its engine addresses and started BPModLoaderMod (it created `Content/Paks/LogicMods/`). The menu shows `v1.512.105.0 (237883) … [OBSE64 0.2.2]`. |
| 23:46 | The owner chose Russian under Options → Interface → Text language; the whole interface turned Russian and the choice survived a restart. The language's own name in that list reads `<MISSING STRING TABLE ENTRY>`: an A/B launch with MagicLoader's `ML_LocRes_P.pak` disabled showed the same, so the gap is in the Segnetofaza pak, not MagicLoader. Cosmetic; the pak was put back. |
| 23:48 | Intro videos skipped: the three logo movies in `Content/Movies/Modern/` (`Altar_Menu_BGS_Logo_16x9.bk2`, `Altar_Menu_Virtuos_Logo_16x9.bk2`, `Ignite_21_9_H264.bk2`) replaced by RFAB 2.1's 480-byte stubs; the originals, checked by hash, are in the rollback folder's `originals/`. The game holds these files open while it runs. |
| 12-08 00:56 | Shortcut path with the fix: `obse64_loader.exe` → the game with OblivionPerfFix 2.0.0 (`loaded as version.dll proxy`), OBSE64 0.2.2 (`init complete`) and our UE4SS 3.0.1 (BPModLoaderMod started) together; the fix's `[mods]` list sees UE4SS, OBSE64 and the `dwmapi.dll` proxy, no fix reported `not found`. The fix and the loaders combine. |
| 12-08 00:57 | The owner chose the Shimon Mood 1.0 voice. Its five files (`Content/Paks/OblivionRemastered-Windows_P.pak`, `…_1_p.pak`, `~mods/FacialAnim_RU_P.{pak,ucas,utoc}`) collide with no game file, so nothing is backed up; they join the rollback list. |
| 12-08 01:00 | Shimon Mood 1.0 moved into `Content/Paks` (5 files, 27.1 GB) and logged for rollback; the game started through the shortcut path with the fix and OBSE64 (`init complete`). Clean-up: `_staging` removed file by file, the corrupt first Shimon zip, the duplicate text rar and the Shimon zip deleted; `_downloads/nexus` and `_downloads/perffix_2.0.0` kept as the build's source archives. |
| 12-08 01:01 | `launch_obse_hidden.vbs` added to the game root and the shortcut repointed to it (hidden loader console). Not yet launched through it: the owner was in the game. |
| 12-08 01:05–01:12 | The owner rejected Shimon («фразы … обрываются», «липсинк плохой тоже») and chose SynthVoiceRu; Shimon's five files deleted and dropped from the rollback list. |
| 12-08 01:28 | SynthVoiceRu (`1C_by_SynthVoiceRu.zip`, 4,964,194,037 bytes, 7-Zip test OK) installed: `Oblivion - Voices1.bsa`, `Oblivion - Voices2.bsa`, `DLCShiveringIsles - Voices.bsa` replaced (originals, same sizes, in the rollback folder's `originals/`), `Content/Paks/OblivionRemastered-Windows_P.pak` (2.0 GB) added; All Original Voices 1.0 (Nexus 1237, file 2995, Deluxe) `AllOriginalVoices.esp` added and appended to Plugins.txt after the UORP block. Launched through the shortcut script: the owner saw no loader console («консоль не появляется, ок»). |
| 12-08 01:45 | First Krinik batch installed by hand: 68 files (paks to `~mods`, Fix Character Glow to `LogicMods`, 7 UE4SS Lua mods, 3 OBSE plugins), 9 plugins appended to Plugins.txt, the Russian Additional Map Markers json; MagicLoader re-cooked. All in the rollback list. |
| 12-08 01:55 | Wrye Bash 315 (portable, `D:/work/ai_sandbox/_tools/wrye-bash-315`, `-o <game root>`) built `Bashed Patch, 0.esp` (1.56 MB; the agent drove it by mouse and keyboard). Its merge offer for 4 plugins was declined (UORP-RU must stay active for MagicLoader). It dropped `AltarESPLocal.esp` (no such file here; correct per the UORP-RU guide). |
| 12-08 01:59 | The game started with all three OBSE plugins loaded, but UE4SS 3.0.1.a started none of the 7 Lua mods from `enabled.txt`; they are now listed in `ue4ss/Mods/mods.txt` and take effect on the next start. |
| 12-08 02:01–02:06 | Batch 3: Centered Camera Higher + Aiming Top (1814), Player Camera Alt 2.3 (2998, UE4SS Lua, in mods.txt), Alternative Sprint Closed Palms (384), Better Infoboxes Transparent Background (222, «Less Ugly Black Infoboxes»). Batch 4, doordom's Mainspring Loader 0.6.0 (5799: `Win64/hid.dll` proxy + `Win64/MSPR/`, made for Steam build 19115871), Resource HUD 1.0.1 (5804), Enemy Threat 1.1.4 (5805), UE4SS Hook Pad 1.0.0 (`ue4ss/Mods/AAA_EOBHookPad`, first line of mods.txt: our UE4SS is 3.0.1 `Git SHA #437a8ff`, the build whose Lua-hook removal bug crashes after a save load). All logged for rollback; take effect on the next start. |
| 12-08 02:08–02:12 | Restart with batches 3–5: Mainspring `MSPR/logs/MSPR.log` says «game build supported: yes» and starts its mods; Enemy Threat draws bars over heads; Resource HUD stays off (its own exe check wants the Steam 19115871 exe). Alternative Sprint removed at the owner's word. Alchemy UI, Bow Undraw, Quickbar added at 02:10 (not yet checked in game). |
| 23:51 | The perf-fix benchmark kit 2.0.0 installed OblivionPerfFix 2.0.0 (`Binaries/Win64/version.dll` + `OblivionPerfFix.ini`; nothing was there before) and began its stock-vs-fix run. While its games run it sets our UE4SS aside as `dwmapi.dll.pre-ue4ss` / `ue4ss.pre-oblvbench` and puts it back afterwards. |

## Rollback

The rollback folder `<game folder>/_rollback/2026-12-07_phase1/` holds:

- `installed_files.txt` (228 files the install placed) and `generated_files.txt` (7 files MagicLoader wrote);
- `Plugins.txt.orig`, the game's list before the install;
- `game_root.txt`, the game root the script works in;
- `originals/`, the game files the install replaced (the three intro movies), under their game-relative paths;
- `rollback.ps1`.

The perf fix is not in these lists: the kit installed it. To take it out, delete `Binaries/Win64/version.dll`,
`OblivionPerfFix.ini` and `OblivionPerfFix.log` with the game closed.

Steps: close the game and MagicLoader; run `powershell -ExecutionPolicy Bypass -File rollback.ps1` to see what would
change (dry run), then the same command with `-Apply`. The script deletes every listed file one by one, removes the
folders that became empty, copies the originals back and restores Plugins.txt. It refuses to touch a path outside the game root and refuses to run
while the game is open. After that, delete the desktop shortcut and, if wanted, take the three executables off the
Controlled Folder Access allow-list:

```powershell
Get-Content '<game folder>\_rollback\2026-12-07_phase1\defender_allowed_apps.txt' |
    ForEach-Object { Remove-MpPreference -ControlledFolderAccessAllowedApplications $_ }
```

`defender_allowed_apps.txt` is written when the allow-list entries are added.
