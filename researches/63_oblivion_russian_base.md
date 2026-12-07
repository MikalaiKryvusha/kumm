# Research — Oblivion Remastered Russian Base

> **Created:** 2026-12-07 · **Parent:** owner-directed preparation of a minimal Russian base for later Oblivion Remastered modding and benchmarking
> **Status:** [NOT-TESTED] recon collected; archive contents and runtime compatibility still need local verification
> **Outbound:** —

## Scope and owner decisions

The current task is phase 1 only: make a Russian-language baseline with selected script injectors, the community bug patch, and the requested text/audio localization. The performance fix and benchmark runs belong to later phases.

Owner instructions recorded from chat on 2026-12-07:

- [OWNER] The initial base contains loaders, script extensions, community fixes, and Russian text/audio; gameplay, UI, and visual mods wait for a later selection. <!-- attribution-ok: his verbatim words are in plans/63 «Owner's scope» -->
- [OWNER] Install manually without mod managers. <!-- attribution-ok: his verbatim words are in plans/63 «Owner's scope» -->
- [OWNER] Use OblivionRemastered_rus_101.rar for text. <!-- attribution-ok: his verbatim words are in plans/63 «Owner's scope» -->
- [OWNER] Stage the Shimon Mood voice archive alongside the initially named SynthVoiceRu archive for comparison. <!-- attribution-ok: his verbatim words are in plans/63 «Owner's scope» -->

The RFAB 2.1 archive is an inventory reference, not a deployment bundle for this phase. Its installation sheet requires the Deluxe edition and launches through MagicLoader.exe. The RFAB team's post dates the bundle to 2025 and replied that it was not yet adapted to game update 1.2 in September 2025.

## Local recon

The target game tree already has the Deluxe plugin files. Its Plugins.txt contains only the game's current official plugins. The game has no UE4SS directory, OBSE folder, MagicLoader directory, or Paks/~mods folder. The main executable's Windows version resource is empty, so the exact runtime still needs confirmation from a loader log before asserting compatibility.

The owner's old Oblivion pack manifest is a 2025 mod list with many gameplay, UI, and visual entries. It records MagicLoader 2.4, UORP 1.0.8a, OBSE64 0.1.0, UE4SS 3.0.1.416, Simple BP Mod Loader 0.4.0, UORP-RU 1.0.3, and All Original Voices 1.0. It is an inventory to compare against, not a list to deploy wholesale.

The supplied text archive contains the Russian text pak and translated-texture pak triplets plus readme_viewer.exe. The readme says to place the archive's game folder contents under the game root and select Russian. The viewer executable is not required for installation.

## Current source findings

| Component | Current source evidence | Decision for this base |
|---|---|---|
| UE4SS | The game-specific Nexus files list `3.0.1.a` as the stable default. The newer `3.0.1-1164` upload (2026-10-10) is explicitly for cases where the default fails or a selected mod needs it. | Use the stable default; no phase 1 mod requires the newer build. The later benchmark kit supplies its own runtime. |
| OBSE64 | The latest listed file is `0.2.2`, compatible with Steam runtime `1.512.105.0`; its author says it supports the latest Steam build. | Install `0.2.2` only after the actual runtime is observed as compatible. |
| Address Library for OBSE plugins | The latest all-in-one archive is v2 and includes offsets through runtime `1.512.105.0`. | Include v2 with the OBSE64 stack if the observed runtime matches. |
| MagicLoader 2 | The current file is `2.9b` (38 MB); its changelog says it fixes a remote dependency needed by new installs. The optional `Russian Language Support` file adds the `.lang` support used by custom Russian language mods. | Include `2.9b` and its Russian Language Support file; launch through MagicLoader. |
| Simple BP Mod Loader | The mod author says it has no standalone end-user value and is only needed by a compatible Blueprint mod. Its docs also describe a persistent SML save on use and conflicts with other BP loaders. | Defer until a selected mod requires it; UE4SS already supplies its own BP loader. |
| UORP and Deluxe patch | UORP 1.0.9 is for game build 235906 and later; the AFK Mods readme warns to match the game's version. The local game includes the Deluxe plugin. | Include UORP 1.0.9 plus its Deluxe patch after confirming the running game build. |
| UORP-RU | Nexus lists v1.0.3 and says it translates UORP 1.0.9; the v1.0.3 changelog says it was updated for 1.0.8a. In a sticky post, its author states UORP 1.0.9 made no translation-relevant changes, so no update was needed. It requires UORP and MagicLoader 2. | Include v1.0.3 after the UORP base and Deluxe plugins; verify its archive layout and the generated strings in-game. |
| Segnetofaza text | The author's post lists v1.0.1, 562.09 MB; it directs users to extract `~mods` under the game's Paks folder and then select Russian in settings. | Install the exact v1.0.1 archive requested by the owner and select Russian. |
| Nexus text corrections | Nexus mod 5562 v0.5 was last updated 2026-08-09. It edits Segnetofaza strings, requires MagicLoader and Russian Language Support, and is labelled alpha by its author. | Omit from the minimal baseline; it is an optional editorial layer. |
| SynthVoiceRu | Post read 2026-12-08 through the KUMM debug Chrome (Boosty renders by JavaScript; plain fetch gets an empty page). Install: (1) All Original Voices, Nexus 1237 (file 2995 for Deluxe, 2993 without Deluxe); (2) the text translation; (3) `1C_by_SynthVoiceRu.zip` (4,964,194,037 bytes; Yandex Disk `https://disk.yandex.ru/d/SGQdegQBk3FvrQ`, downloadable through the Yandex public-resource API; also Google Drive and a third mirror) unpacked into the game folder **with replacement** — no replacement means the wrong folder. Comments: many original lines and all lines new to the remaster stay unvoiced. Chosen by the owner 2026-12-08 01:11 after Shimon cut lines off; installed 01:28; **owner's verdict 01:33: «фразы теперь договаривают, озвучка норм»** — the old engine times each line by the voice BSAs, which SynthVoiceRu replaces, so Russian lines play to their end (Shimon changed only the Unreal-side audio). The author's 2025-04-25 post identifies it as a preliminary 1C voice port, incomplete and without lip-sync. It places All Original Voices before the replacement audio. The SynthVoice download page recommends a resumable download for large files and says its direct links are private to the downloader. | Keep as the originally requested voice package; download privately, inspect its replacements, and back up the original BSAs before installation. |
| Shimon Mood | Archive layout observed 2026-12-07 (10,760,590,095 bytes, 7-Zip test OK): `Content/Paks/OblivionRemastered-Windows_P.pak` (4.68 GB, 2025-05-09) and `OblivionRemastered-Windows_1_p.pak` (15 MB) — override paks for the remaster's own content, plus `Content/Paks/~mods/FacialAnim_RU_P.{pak,ucas,utoc}` (22.4 GB unpacked) — the Russian lip-sync. Unlike SynthVoiceRu it does not touch the old voice BSAs. Voices: the 1C actors (port by Shimon Mood and NGC404; some lines neural-generated since 0.3). **Owner's verdict 2026-12-08 01:05 after installing it:** «фразы говорят и обрываются, не договаривают до конца - начинаются новые фразы. плохо» · «липсинк плохой тоже». Web recon the same night: no published fix; early news quotes the team that the Russian lines are longer than the English ones and that they worked on fitting them into the English timing ([iXBT](https://ixbt.games/news/2025/05/04/dlya-remastera-tes-4-oblivion-vypustili-eshhyo-odin-port-russkoi-ozvucki-1s-s-93-tysyacami-replik.html), [Playground 1.0 file page](https://www.playground.ru/elder_scrolls_4_oblivion_remastered/file/the_elder_scrolls_4_oblivion_remastered_rusifikator_zvuka_na_baze_1s_1_0_shimon_mood_i_ngc404-1768140), [Respawn 0.3](https://respawn.media/gaming/xfg4s-remaster-oblivion-poluchil-novuiu-versiiu-russkoi-ozvuchki-ot-shimon-mood)); the game cuts each line at its English length. Open: whether the May 2025 override paks carry anything besides audio. The author's 2026-05-02 v1.0 post says lip-sync was added but is not fully polished. The 93k/94k count appears in the now-removed Steam guide under its earlier v0.1 entry; the author post does not confirm that count for v1.0. | Stage the archive separately and compare its file inventory with SynthVoiceRu; do not overlay the replacement packages. Phase 1 follows the original SynthVoiceRu request. |
| Performance fix | The author released OblivionPerfFix 2.0.0 on 2026-12-06 with its own benchmark kit. Its README says the kit downloads UE4SS and PresentMon itself. | Do not install or benchmark it during phase 1. |

### Installation constraints

- The owner requires manual file placement and manual Plugins.txt editing, with no Wrye Bash, LOOT, MO2, Vortex, or KUMM deployment.
- The UORP author strongly discourages manual installs, but the owner explicitly chose the manual route. Back up Plugins.txt and every replaced file, preserve archive hashes, and check the resulting load order.
- The UORP readme says to load the patch immediately after AltarESPLocal.esp. The RU add-on appends after the UORP and Deluxe entries.
- The voice guide requires backup of DLCShiveringIsles - Voices.bsa, Oblivion - Voices1.bsa, and Oblivion - Voices2.bsa before the SynthVoice 1C archive is overlaid.
- MagicLoader has reports that full-replacement translation paks can conflict with its generated string tables. Start with the author's ~mods placement and verify that Russian remains selectable; use the documented LogicMods placement only if the language entry is absent.
- Do not install optional gameplay, UI, graphics, map, or convenience mods from RFAB or the owner's larger pack during phase 1.

## Evidence sources

- [RFAB 2.1 installation and mod-list sheet](https://docs.google.com/spreadsheets/d/1DSGX8U-NJTOlmI6P45tGqQFQBLD4C1TKtFVwDWVRRPE/edit?gid=424486670#gid=424486670) — the owner provided screenshots of the loader, patch, and later optional-mod rows.
- [RFAB 2.1 release post](https://boosty.to/rfabteam/posts/cac96e0e-0105-4221-91ee-85b4eb8d72e4)
- [UE4SS for Oblivion Remastered](https://www.nexusmods.com/oblivionremastered/mods/32?tab=files) — stable default and newer optional build.
- [OBSE64](https://www.nexusmods.com/oblivionremastered/mods/282?tab=files) — file 0.2.2 supports runtime 1.512.105.0.
- [Address Library for OBSE Plugins](https://www.nexusmods.com/oblivionremastered/mods/4475?tab=files) — all-in-one v2 for runtime 1.512.105.0.
- [MagicLoader 2](https://www.nexusmods.com/oblivionremastered/mods/1966?tab=files) — current file 2.9b and optional Russian Language Support.
- [Simple BP Mod Loader](https://www.nexusmods.com/oblivionremastered/mods/1172?tab=docs)
- [UORP readme](https://www.afkmods.com/Unofficial%20Oblivion%20Remastered%20Patch%20Readme.html)
- [UORP version history](https://www.afkmods.com/Unofficial%20Oblivion%20Remastered%20Patch%20Version%20History.html)
- [UORP-RU](https://www.nexusmods.com/oblivionremastered/mods/3312) — v1.0.3 author notes and requirements.
- [Segnetofaza text and voice guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3468771700) — currently marked removed by Steam; the cached page showed v1.0.1 text and two voice options, but current installation facts are taken from the authors' direct posts.
- [Segnetofaza text release 1.0.1](https://boosty.to/segnetofaza/posts/0525c5bd-a60a-4ab5-8290-217451923e6f)
- [SynthVoiceRu voice post](https://boosty.to/synthvoiceru/posts/5c3776d6-319e-468d-984e-f07d2819a951)
- [Corrections for the Unofficial Russian Translation](https://www.nexusmods.com/oblivionremastered/mods/5562)
- [Shimon Mood voice post](https://boosty.to/shimonmood/posts/1f83f788-d527-49b9-a5d4-9b5c0392e14b) — v1.0 post says lip-sync was added and is not fully polished.
- [OblivionPerfFix 2.0.0 release and benchmark kit](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/releases/latest)
