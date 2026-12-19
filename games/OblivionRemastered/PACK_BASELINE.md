# KOMP — Fixed Vanila baseline candidates

> **Parent:** [Phase 1](../../plans/66_epic65_phase1_baseline_and_catalog.md).
> **Status:** December installation observed. The 0.1.0 inventory is approved. The isolated installer run passed for EN and RU. Prison dialogue and subtitles were verified in RU and EN. The test character saved and reloaded. Deluxe dialogue and a fresh language preference remain open.

## Approved inventory for 0.1.0

On 11 December Nikolai selected the actual 10 December installation as the Full 0.1.0 release target. The [Full inventory](FULL_010_INVENTORY.md) records 80 source projects for RU and 73 for EN, including the observed limitations. The two-mod Full profile in the first implementation below is the historical starting point. Fixed retains its approved composition.

The Deluxe Fixed Vanila profile uses UORP 1.0.9, UORP Deluxe 1.0.2 and OblivionPerfFix 2.0.0. The Full profile adds the approved Timescale 10 and No Hit Marker 1.0.1. Both profiles offer both languages. Russian installs Segnetofaza 1.0.1, SynthVoiceRu and its required All Original Voices Deluxe plugin. English uses stock text and voices. The 2026-12-11 Russian scope also includes the Deluxe translation of UORP, MagicLoader 2 and its Russian Language Support. This dependency serves the text introduced by the patch. The complete local ZIP implements this decision and passed both installation paths. [Research and compatibility checks](../../researches/oblivion/72_komp_fixed_vanilla_russian.md). `[OWNER]` 2026-12-10 21:13–21:15 +03:00 · [Interview #053, Q1](../../interviews/interview_053_komp_010_baseline.md#q1-что-входит-в-исправленную-ваниль-010) · [Full profile approvals](../../plans/66_epic65_phase1_baseline_and_catalog.md).

The [installation history](INSTALL_HISTORY.md) documents a locally run Deluxe instance that reported runtime `1.512.105.0`, build `237883`. The executable version resources were empty when re-read. Nikolai confirmed that the launcher must identify the game build and select a compatible pack. The probe checks the launcher, shipping executable and game data directory, then resolves the shipping executable's SHA-256 through its supplied catalog. The current local fingerprint and Deluxe presence are in the private `.work/komp-native/observed-game.json`. The product support matrix follows the clean-copy verification.

| Candidate | Observed version and purpose |
|---|---|
| UORP | 1.0.9. The base community correction plugin. |
| UORP Deluxe | 1.0.2. Additional fixes for the Deluxe official plugin. Select by edition. |
| OblivionPerfFix | 2.0.0. Performance correction measured separately on the local copy. [Nexus 5709](https://www.nexusmods.com/oblivionremastered/mods/5709) and the [pinned upstream release](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/releases/tag/v2.0.0) identify the same project. |
| MagicLoader | 2.9b. Supplies the loader and cooks the generated content. Test the files it generates for the chosen profile. |
| OBSE64 | 0.2.2. Script extender for the observed runtime. |
| OBSE Address Library | v2, including runtime 1.512.105.0. Select with the supported OBSE plugins; check exact runtime match. |
| UE4SS | 3.0.1.a stable. Runtime for the approved mods that require it. |
| Russian text and textures | Segnetofaza 1.0.1, with MagicLoader Russian Language Support 1.0 and UORP-RU 1.0.3 for the matching edition. |
| Russian release sequence and voice default | Nikolai updated interview #043, Q1 on 2026-12-10 at 21:14–21:15. Russian text and SynthVoiceRu ship together once verified. The author's dependency is All Original Voices 1.0 (file 2995 for Deluxe; file 2993 is the standard candidate). |

Inspect the required archives, obtain per-component inclusion decisions, and capture file hashes, plugin order, and test evidence before describing this as a reproducible baseline. Keep raw copies and original voice backups on the local stand. Full-only gameplay, interface, and rebalancing candidates belong to the full-profile catalog.

## Archive fingerprints from December

Read-only SHA-256 of retained original archives. The listing omits local download name suffixes. Steam is the published PerfFix target. The author labels the Game Pass variant experimental. Runtime reported by the game and Steam build ID are different identifiers.

| Component | Observed archive version and source file ID | Bytes | SHA-256 |
|---|---|---:|---|
| MagicLoader | 2.9b · Nexus 1966/20962 | 39861809 | `f4fc3b55c1ed905b962ca22ef1e9a7d3138533ca9788682aa34866e293c4b4e5` |
| MagicLoader Russian Language Support | 1.0 · Nexus 1966/18318 | 277 | `0d80e9071a736aa1555a0ad6cf404b9c7a18ae763a8e72dba61c5ec23b70c7b3` |
| OBSE64 | 0.2.2 · Nexus 282/19246 | 239141 | `264d9f2d75d55ed7d47002bdeb66c4e1d596c0e7246bb0cf34245f8ce9ce590c` |
| OBSE Address Library | 2 · Nexus 4475/19280 | 7014823 | `64cdba60ff6797de5b41212837adbc4d3ea49c99bed16cbb54a65220c3cd5929` |
| UE4SS stable | 3.0.1.a · Nexus 32/14056 | 27824660 | `8d805afdb4c8293432b87c5bd1a10ed9d80a3e576c8dd4a38ae22ca0050a86a9` |
| UORP | 1.0.9 · Nexus 477/17138 | 1121889 | `966ff69c7da2136f754333daba3407b24ac6635e806bcaaf6ae90dda8d5cfb2d` |
| UORP Deluxe | 1.0.2 · Nexus 477/14232 | 10358 | `656feaab3b89694203462269ca796530e7fcac49bab1ae4920348cd005fec0aa` |
| UORP-RU | 1.0.3 · Nexus 3312/14576 | 253283 | `cc047bf53bccdbc544acd8654eba86829568c7c2cb601bbe0bb338620e478a8b` |
| All Original Voices Deluxe | 1.0 · Nexus 1237/2995 | 784480 | `b38c1ed45fda90fd6e6ca1331dc2fda417be94b1e033dece186b56d25459edef` |
| OblivionPerfFix Steam proxy | 2.0.0 · `OblivionPerfFix-2.0.0.zip` | 1283812 | `62e1cbe5eab58b3589e6a9f7bc33e3bc345755cf05ce2a4e8cce735db8fc9bd8` |
| OblivionPerfFix OBSE alternative | 2.0.0 · `OblivionPerfFix-2.0.0-OBSE.zip` | 1283932 | `ccbbeeea30b5e31895f6b0119ad04660017f67c6cb9304f4f4db03fee01c4210` |

Both PerfFix hashes match upstream `SHA256SUMS.txt`. December observed the Steam proxy at `Binaries/Win64/version.dll` alongside OBSE and UE4SS. Its OBSE variant is an alternative distribution and has not been run here. `OblivionPerfFix-2.0.0-Benchmark.zip` is a test tool. The text and voice archive fingerprints remain to be recovered.

## First clean-copy matrix

| Candidate | Integration and first observable check | Release decision |
|---|---|---|
| UORP 1.0.9 | Place its plugin and companion assets in game Data. Keep its plugin immediately after the official list as present on the test copy. Start a new character, save, reopen and load. Treat mid-playthrough uninstallation separately per the [author readme](https://www.afkmods.com/Unofficial%20Oblivion%20Remastered%20Patch%20Readme.html). | Pending |
| UORP Deluxe 1.0.2 | Require the official Deluxe plugin and load after base UORP. Exclude from the standard edition case. | Pending |
| OblivionPerfFix 2.0.0 | Verify game fingerprint before using the December-tested Steam proxy. It owns `Binaries/Win64/version.dll` and conflicts with any other owner of that path. Read its log, then compare the same stock/fixed route. | Pending |
| MagicLoader 2.9b | Keep helper executables under `MagicLoader/`. Rebuild its output from the selected JSON inputs. Check that running twice yields the same managed files or an explained variation. | Pending |
| OBSE64 0.2.2 | Select the loader and DLL for the observed runtime. `init complete` in the loader log and a reload after restarting the game are required. | Pending |
| OBSE Address Library v2 | Put the matching `versionlib-1-512-105-0.bin` in `OBSE/Plugins`. It supplies addresses to compatible DLL mods that need it. Verify the archive layout and require it whenever an enabled plugin declares the dependency. | Pending |
| UE4SS 3.0.1.a | Own `dwmapi.dll` and the `ue4ss/` tree. Use `mods.txt` for enabled Lua modules in this version. Record loader startup; gameplay Lua additions stay in the full profile decisions. | Pending |
| Segnetofaza 1.0.1 | Test the exact text/texture variant on Russian. Confirm text in the menu, subtitles and language persistence after restart. The known missing translation for the language selector label gets a separate observation. | Author requested this translation. Exact archive hash is pending. |
| MagicLoader Russian Language Support 1.0 | Add the `ru.lang` input only on Russian installations. Require MagicLoader and verify it resolves the Russian profile when cooking the selected files. | Pending |
| UORP-RU 1.0.3 | Match the edition, put its plugin after base and Deluxe when present, and verify paired MagicLoader JSON input. Inspect its overlap with the unmodified UORP plugin and translated strings. | Pending |
| All Original Voices 1.0 | Select Deluxe file 2995 for Russian. Activate `AllOriginalVoices.esp`. Inspect shared NPC fields with UORP and confirm both patch corrections and voice selection survive. A read-only rescan of the current installed pair counted 226 shared `NPC_` records. Recompute on the exact clean-copy inputs. | Required by the [SynthVoiceRu install instructions](https://boosty.to/synthvoiceru/posts/5c3776d6-319e-468d-984e-f07d2819a951). |
| SynthVoiceRu | Keep the three original voice BSAs recoverable. Verify dialogue language and duration, load and revert. | Required for Russian in 0.1.0. Use the author's link. |

For the first Russian profile, prove Russian menus, subtitles and spoken dialogue after restart. Compare the original voice archives before installation and after switching to English or removing the pack. Check that the English profile references no Russian archives.

The December Bashed Patch covered a much larger load order. Build any new compatibility artifact against the chosen files and verify that it preserves the intended winners. Generated files and optional benchmark tools are tracked as evidence in the catalog.
