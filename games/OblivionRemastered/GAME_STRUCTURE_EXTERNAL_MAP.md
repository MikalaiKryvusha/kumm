# Oblivion Remastered — External Structure Map

30 December 2026 · [Fixed d20 switch](../../testcases/reports/2026-12-30_coord49.md#fixed-editions). The 0.6.0 launcher can share a payload of at least 64 MiB if it has no original and its path excludes _MagicLoader/. Check the volumes and actual hard-link support. Count retained originals and temporary copies separately. A failed link falls back to copying. Keep 120 GiB free during a switch and more than 122 GiB before Play.

30 December 2026 · [Operational map](ROUTES.md) and [d19 installed run](../../testcases/reports/2026-12-30_coord46.md#english-text-with-synthvoiceru). After the d19 EN check the developer test main returned to d19 RU SynthVoiceRu. A language switch rewrote timestamps in both receipt copies. Read fresh copies and compare the payload and settings independently.

29 December 2026 · [Full d17](../../testcases/reports/2026-12-29_coord43.md#build-and-installation). In Win64 the Outer Suburbs 4497 companion is MSPR/mods/KrinikAnvilDock.dll plus MSPR/mods/KrinikAnvilDock/version.json. Neither belongs to Fixed. Keep these installed during cleanup. The earlier coord42 standalone library is a different binary. The [subsequent protected run](../../testcases/reports/2026-12-29_coord43.md#installed-door-run) passed the hearth exit and a dry walk. Re-entry and the second door are open.

Verify [KRINIK's working installation](../../GOAL.md#who-komp-is-for) against [current state](../../STATUS.md) under [rule 62](../../HOUSE_RULES_REFERENCE.md#rule-62). Older installation observations below are historical.

2026-12-21 · [Current installation](../../STATUS.md#where-we-are-now). [Immediate poison application](../../testcases/reports/2026-12-21_komp_poison255.md). MoreQuickKeys removed in 0.4.1 and excluded going forward.

2026-12-20 14:42 +03:00 · The historical Full RU development receipt starts with 301d8508050a. [KrinikOblivionSlowMotion](mods/KrinikOblivionSlowMotion.md) replaces KillSlowMotion in both Full languages. Relative to Binaries/Win64 the files are MSPR/mods/KrinikOblivionSlowMotion.dll and MSPR/mods/KrinikOblivionSlowMotion/version.json. Do not use the older single-script installer. [Test evidence and outstanding release checks](../../testcases/reports/2026-12-20_komp_slow_motion.md).

[TES and Unreal instance lifecycle, Mainspring, save and HUD checks](../../../OblivionRemastered/researches/132_instances.md) · [Reproducible health proof](../../testcases/reports/2026-12-15_komp040_actor216.md)

> **Created:** 2026-12-07
> **Parent:** KUMM game dossier; paired with GAME_ARCHITECTURE_INTERNAL_MAP.md
> **Status:** 2026-12-19 16:02 Minsk. Owner test main Full RU 0.4.0-rc1 with OblivionPerfFix 2.0.2, receipt recipe a3419a2087bf (674 files, [report](../../testcases/reports/2026-12-19_komp_perf202.md)). Its catalogue is `<game root>/Krinik_Oblivion_Mod_Pack_0_4_0/catalog.json`; the launcher cache `%LOCALAPPDATA%\KOMP\Releases\catalogs` does not hold it, yet the desktop launcher 0.4.0 opened with «Играть» (window capture 16:01). Of the 0.5.0 changes only two are installed: the main-menu logo (16:21, `testcases/tools/komp_logo_install.py`) and the one-second Kill Slow Motion (19:30, `testcases/tools/komp_kill_install.py`, recipe 8bf4413f1431, [report](../../testcases/reports/2026-12-19_komp_kill050_install.md)); each installer changes catalogue, payload, receipt and the file together, or the launcher loses «Играть». Against the published 0.4.0 Full RU (647 files) the install carries 31 more files (Character Saver, Russian Names, MoreQuickKeys LogicMods, KrinikFourRings, DynamicMagicCrafting, HouseBasements, UnlimitedRingsRedux, UnlimitedShopInvestmentsUORP, Frostcrag access, MagicSkillLevelingFixed) and 20 different ones, UE4SS among them (`python -I -X utf8 testcases/tools/komp_compare_install.py`, 16:03). [komp040_main131.py](../../testcases/tools/komp040_main131.py) looks only under `_work/menu125-<pin>` and does not cover this receipt. <!-- verbatim-ok: the launcher button label -->
> **Outbound:** —

At the 0.4.0 checkpoint the only game installation was `D:\Games\Oblivion\Oblivion_Remastered`. Check `.komp/installation.json` before testing. Its recipeId identifies the catalogue under `../OblivionRemastered/_work/menu125-<first 12 hex digits>/Krinik_Oblivion_Mod_Pack_0_4_0`. Keep the actual Play runtime for tests. The desktop shortcut targets KrinikOblivionLauncher_0.4.0.exe. Full now includes the OBSE64 KrinikFourRings module, the UE4SS loader and its own notice. KompScene is a developer tool outside the delivery. MoreQuickKeys_P lives in Content/Paks/LogicMods/MoreQuickKeys_P. [DisplayDateTimeLocation](../../bugs/181_DONE_komp_clock_widget.md) remains in ~mods. [Launch prerequisites](../../bugs/187_komp_benchmark_startup.md).

This map names where files and runtime evidence live. The actual owner-local root is kept out of this public map; use <game root> for the directory that contains OblivionRemastered.exe.

The [public Krinik Oblivion Mod Pack repository](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack) starts with its release-facing README.
The [pack epic](../../plans/65_EPIC_krinik_oblivion_mod_pack.md) and [December install history](INSTALL_HISTORY.md) lead to the working evidence for the baseline and catalog.
The [candidate catalog](PACK_CANDIDATES.md) reconciles the historical library and December evidence by Nexus ID. [Baseline fingerprints and checks](PACK_BASELINE.md) and [distribution evidence](PACK_DISTRIBUTION.md) track exact archive variants and what the launcher can retrieve.

## 1. Game root

- <game root>/OblivionRemastered.exe — game launcher.
- <game root>/MagicLoader/ — MagicLoader.exe and libraries; installed in phase 1.
- <game root>/Engine/ — Unreal Engine binaries and runtime files.
- <game root>/OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe — UE5 shipping executable.
- <game root>/OblivionRemastered/Binaries/Win64/ue4ss/ — UE4SS runtime, Mods, and UE4SS.log.
- <game root>/OblivionRemastered/Binaries/Win64/OBSE/ — OBSE64 plugins and Address Library.
- <game root>/OblivionRemastered/Content/Movies/Modern/ — films, Bink 2. `Intro_21_9.bk2` 3480 frames, 116 s, `Outro_21_9.bk2` 1740 frames, 58 s, both without a sound track of their own (header field 9 is 0). Their sound comes from the voice paks: 205096107 and 248543775, 115.5 and 58.0 s, so a voice pack changes the films too. [Heard in a recording](../../testcases/TC_komp043.md), V8, 23 December 2026.
- <game root>/OblivionRemastered/Content/Paks/~mods/ — user-installed text and texture paks.
  - The game asks for an asset by its number, a hash of the package name, and `retoc-5.8 to-zen` counts it from the name inside of the `.uasset`, not from the folder the file lies in. A moved file keeps its old number and is never asked for, tried on 24 December 2026, [bug 294](../../bugs/294_DONE_komp_orc_and_daedroth_eyes.md). `retoc list` shows the folder, so a listing looks right all the same. Compare the numbers: `komp_never_asked.py`.
- <game root>/OblivionRemastered/Content/Paks/~mods/KOMP_SKIN_PATCH/ — the local Realistic body-only container and unchanged Young face container. Reproducible builder: `tools/build-oblivion-skin-patch.py`. [Startup check](../../testcases/reports/2026-12-10_komp_skin_patch.md).
- <game root>/OblivionRemastered/Content/Paks/~mods/!!!!_MagicLoader/ and ~mods/ÿÿÿÿ_MagicLoader/ — MagicLoader 2.9b output (MagicLoader_P.* and the string-table pak ML_LocRes_P.pak), observed 2026-12-07. A cook rewrites `MagicLoader_P.ucas/.utoc` with new bytes even on identical inputs; `ML_LocRes_P.pak` is byte-stable (2026-12-11).
- Game text: `OblivionRemastered/Content/Localization/Game/<lang>/Game.locres` lives in the legacy `Paks/OblivionRemastered-Windows.pak`, so `repak list` finds it and `retoc list` on the `.utoc` does not. Segnetofaza's Russian replaces it from `~mods/SFRusTranslation_P.pak`. Namespaces: `ST_ResponseTexts` (dialogue, keys `LOC_RT_<topic>_<formid>_<plugin>_RESPn`), `ST_FullNames`, `ST_AltarDynamicTexts` (settings UI). Read with `ConanExiles/_config/devkit/locres.py` (2026-12-11).
- Text language setting: main menu «Настройки» → «Интерфейс» → «Язык текста» (EN «Options» → «Interface» → «Text Language»); Segnetofaza's option reads «Русский (v1.0.1)». During play the same settings sit under the header tab «Настройки» / «System» (keys `LOC_AD_Settings_SettingCategory_Interfaces`, `LOC_AD_Settings_SettingTitle_TextLanguage`; the tab was observed in the game 2026-12-08).
- <game root>/OblivionRemastered/Content/Dev/ObvData/Data/ — official and mod .esm/.esp files, Plugins.txt, and MagicLoader configs.
- The same Data folder contains Oblivion - Voices1.bsa, Oblivion - Voices2.bsa, and DLCShiveringIsles - Voices.bsa. Preserve these before any voice replacement.
- `Oblivion - Sounds.bsa` (330 MB) and `DLCShiveringIsles - Sounds.bsa` in the same folder hold the single sounds of 2006 as wav under `sound/fx`: ambient, regions, spells, steps, the crowd of the Arena. BSA of version 103, read by `testcases/tools/komp-film4/mix.py`. Read from the files on 27 December 2026, 1.512.105.0. What the remaster itself plays is not checked here.

Plugins.txt line `AltarESPLocal.esp`: the game's own list carries it, but this copy has no such file in Data. The UORP-RU guide lists it «[Если у вас есть этот файл, он есть не у всех]», and Wrye Bash drops the line for a missing file; since 2026-12-08 01:58 the line is gone (the backup `Plugins.txt.before-wryebash` still has it). Wrye Bash 315 also asks «Активировать Bashed Patch, 0.esp?» on close; answer Да, or the patch stays out of Plugins.txt.

Observed before phase 1: the official Deluxe plugin files and Plugins.txt exist; Plugins.txt contains only official game entries. No ue4ss, OBSE, MagicLoader, or Paks/~mods folders are present yet.

## 2. Player data and logs

| Location | Contents | Handling |
|---|---|---|
| Documents/My Games/Oblivion Remastered/Saved/SaveGames | game saves | Preserve existing saves; do not clean them as part of this phase. |
| Documents/My Games/Oblivion Remastered/Saved/Config/Windows/GameUserSettings.ini | game settings | The text language is not here, it is the pair `culture=` in SaveGames/Save_Settings.sav (2026-12-22). |
| Documents/My Games/Oblivion Remastered/Saved/Config/Windows/Engine.ini | the player's engine settings | On 2026-12-20 it held no shadow or hair variable; line 89 lists the `HairStrands` plugin content path. The KOMP launcher does not read or write it. The pack ships no copy of this file; the mod `KrinikOblivionTweaks` writes its own lines into it and leaves the player's other lines untouched (Nikolai 2026-12-20 12:38–12:39, plan 139; research 139, Delivery). |
| Binaries/Win64: ue4ss/Mods/KrinikOblivionGraphics/levels.txt · ue4ss/Mods/KrinikOblivionCamera/camera_distance.txt, up to 0.5.0 in KrinikOblivionTweaks · MSPR/config/*.ini without an owner in the receipt · OblivionPerfFixCustom.ini | the player's settings inside the folder of the game | No receipt owns them, so neither the switch of a pack nor the guard of a run brings them back. Seen 27 December 2026 on d5 and d6. Before a switch or a run: `.work/coord28/prefs.py keep`, behind it `back`. The camera of 0.6.0 takes the old distance over once and leaves the old file |
| OblivionRemastered/Binaries/Win64/ue4ss/UE4SS.log | UE4SS initialization and mod log | Read after launch; no gameplay mods are planned in phase 1. |
| Documents/My Games/Oblivion Remastered/OBSE/Logs/obse64_loader.txt | OBSE64 loader log (from its readme and strings) | A missing fresh log after a launch means the loader died before logging: read Defender event 1123 (Controlled Folder Access), EXPERIENCE EXP-0632. |
| MagicLoader/Log.txt | stays empty for `mlcli.exe`; the CLI prints its log to stdout | Capture mlcli output; `mlcli.exe --help` does not print help, it cooks. |

## 3. Installed package sources

| Package | Destination |
|---|---|
| UE4SS for Oblivion Remastered | OblivionRemastered/Binaries/Win64/ue4ss/ |
| OBSE64 and Address Library | OblivionRemastered/Binaries/Win64/ and its OBSE/Plugins/ folder |
| Unofficial Oblivion Remastered Patch and its Deluxe/Russian plugins | OblivionRemastered/Content/Dev/ObvData/Data/ and Plugins.txt |
| Segnetofaza Russian text and textures | OblivionRemastered/Content/Paks/~mods/ |
| Voice package | original voice archives in OblivionRemastered/Content/Dev/ObvData/Data/; preserve the original three BSA files before replacement |
| OblivionPerfFix 2.0.0 benchmark kit (KUMM `.work/perffix_bench_2.0.0/`, ignored) | installs `Binaries/Win64/version.dll` + `OblivionPerfFix.ini`; while its own games run it swaps our UE4SS for its 4.0.0 (`dwmapi.dll.pre-ue4ss`, `ue4ss.pre-oblvbench`) and puts ours back; reports under its `captures\bench\`. This copy needs `OBLIVION_GAME_DIR` + a direct launch (upstream PR #69); our scenario copy hovers 30 s before the flight (`settle` 30) |
| Shimon Mood comparison archive | owner's Oblivion download staging folder; it remains separate from the installed voice package |

The outer game path contains additional owner files that are not part of this map. Do not copy or clean them as part of mod installation.

21 December 2026 · [Full Graphics](../../testcases/reports/2026-12-21_komp_fps259.md). Developer remote on the guarded hill save, player (72545, -103108, 1200), 32-second stationary hold. [Level transitions](../../../OblivionRemastered/researches/166_quality.html) use the desktop DT_Modern_Settings_GraphicsQuality commands. Extracted Base, Default and Windows Scalability files are in .work/sprintfov.
