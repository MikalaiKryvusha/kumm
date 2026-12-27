# KOMP — Baseline distribution evidence

> **Parent:** [Phase 1](../../plans/66_epic65_phase1_baseline_and_catalog.md) · [archive fingerprints](PACK_BASELINE.md#archive-fingerprints-from-december).
> **Status:** Historical source and delivery notes for the 0.1.0 baseline.

| Component | Source evidence | Acquisition path to validate |
|---|---|---|
| OblivionPerfFix 2.0.0 | [Release](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/releases/tag/v2.0.0) publishes distinct Steam, Game Pass and OBSE archives with digests. The [tagged source license](https://github.com/LTSharpe/OblivionRemasteredPerformanceFix/blob/v2.0.0/LICENSE) is MIT with retention of the notice. The two retained install archives match the published hashes. | Resolve the exact asset for the supported executable. Verify SHA-256 from the pinned release before extraction. Keep the upstream notice for any copy of MIT-covered material. |
| UORP 1.0.9 | The [authors' readme](https://www.afkmods.com/Unofficial%20Oblivion%20Remastered%20Patch%20Readme.html) describes the original package. | Track the Deluxe and Russian archives separately. |
| OBSE64 0.2.2 | The [project page](https://www.nexusmods.com/oblivionremastered/mods/282?BH=0), the archive readme and the [tagged source](https://github.com/ianpatt/obse64/tree/v0.2.2) identify the loader. | Verify compatibility with the supported game executable. |
| Address Library v2, UE4SS stable, MagicLoader 2.9b and Russian Language Support | Source identities and local fingerprints are in the baseline. | Start with the pinned upstream file entries. Confirm the access path on a regular player account before promising unattended acquisition. |
| Segnetofaza text, UORP-RU and All Original Voices Deluxe | [Russian base research](../../researches/oblivion/63_oblivion_russian_base.md) records the release posts and installation layers. | Record the release and checksum of each file. |
| SynthVoiceRu and All Original Voices Deluxe | [SynthVoiceRu instructions](https://boosty.to/synthvoiceru/posts/5c3776d6-319e-468d-984e-f07d2819a951) call for All Original Voices, the text translation and the 1C voice archive. [Voice evidence](../../researches/oblivion/63_oblivion_russian_base.md) records prior local results. | The 0.1.0 Russian profiles reference the sources. The pinned voice ZIP SHA-256 is `3170d7582416105f0350cc9584b5d05fdafaff31a99052a0295e4b58e21670c5`. It supplies three replacement voice BSAs and one voice PAK. All Original Voices Deluxe is file 2995 and supplies `AllOriginalVoices.esp`. Neither source asks for a loader. |
| Shimon Mood | [Voice evidence](../../researches/oblivion/63_oblivion_russian_base.md) records local dialogue cutoffs and the subsequent withdrawal. | Outside the 0.1.0 Russian profile. |
| Loud Nirnroot Range ×4 | The [Nexus author](https://www.nexusmods.com/oblivionremastered/mods/5797) asks for the experimental UE4SS build. The author publicly tested ×8, while ×4 is the requested variant. | Retrieve the unmodified ×4 file from the author. Check it on the supported KOMP loader and game combination before approving it for the full profile. |

## Delivery checks still open

The [distribution research](../../researches/oblivion/65_krinik_oblivion_mod_pack.md#industry-sources-and-implications) records GitHub's per-object and included-bandwidth constraints. The local SynthVoiceRu archive measured 4,964,194,037 bytes and the Shimon archive measured 10,760,590,095 bytes. Both exceed the 2 GB Free/Pro per-object cap recorded there. LFS delivery needs chunking and a bandwidth estimate. A synthetic fixture can test chunk integrity and reassembly independently of those decisions.

The local record comparison found 226 shared NPCs between UORP and All Original Voices. UORP retains the Remastered voice faction for all 226. All Original Voices removes it for 225 and also changes non-voice fields relative to UORP, including AI packages. The 0.1.0 candidate loads All Original Voices before the fixes to preserve those fixes. Russian dialogue coverage remains partial. [Nexus discussion](https://www.nexusmods.com/oblivionremastered/mods/1237?tab=posts).

The community Russian guide advises keeping the original `AltarDeluxe.bsa` and `AltarESPMain.bsa` for the Deluxe lines when installing Shimon Mood. The SynthVoiceRu archive and the KOMP candidate have no replacement for either archive. The stand retains both byte-for-byte, as well as the two corresponding ESP files. The distinct `AltarESPLocal.esp` entry was absent on disk. Its removal from the stand's list left the startup stack unchanged. [Localization guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3468771700) · [Crash control](../../bugs/165_DONE_komp_010_startup_game_thread_stack_overflow.md#control).

## Fixed Vanilla delivery check, 2026-12-11

Both packages retain the original compressed bytes and internal documentation. The Fixed candidate includes them as 7z files, plus the original PerfFix release archive and the MIT notice from its tag. The local offline kit additionally contains the author archives supplied on this machine. The player never selects an archive in the normal installation path. [Windows acceptance](../../testcases/reports/2026-12-11_komp_fixed_one_click.md).

## 0.1.0 public delivery check, 11 December 2026

The [source map](FULL_010_SOURCE_MAP.json) records archive entries matching 461 of the 470 files in the agreed Full snapshot. The nine other paths are UE4SS configuration, two generated ESPs and six rebuilt texture-container files. Seven of the nine were rehashed against retained local builder output. The release builder also corrects the lighting script after reading the snapshot.

Both Full languages contain Oblivicon Armor 1.02 (Nexus file 17854) and Weapons 1.04 (17446). Each original archive supplies three matching cooked files. Nexus returned `directDownloadEnabled: false` for both when queried by the original archive MD5 through its public GraphQL API. Its ordinary free-account download flow requires the site to issue a per-file key. All 96 Nexus-identified archives in the wider intake query returned the same direct-download flag; the intake count includes alternatives.

[Oblivicon on Nexus](https://www.nexusmods.com/oblivionremastered/mods/4077) · [Armor at source](https://www.nexusmods.com/oblivionremastered/mods/4077?tab=files&file_id=17854) · [Weapons at source](https://www.nexusmods.com/oblivionremastered/mods/4077?tab=files&file_id=17446) · [Nexus API documentation](https://github.com/Nexus-Mods/node-nexus-api/blob/master/docs/classes/_nexus_.nexus.md) · [Nexus GraphQL](https://graphql.nexusmods.com/#query-fileHashes)

The SynthVoiceRu author-listed Google mirror returned HTTP 206 with a ZIP signature and the expected 4,964,194,037-byte total. The author-listed Yandex metadata matched the full SHA-256. Neither archive was mirrored. The separately published launcher was downloaded anonymously and matched the release digest. [Launcher 0.1.0](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/launcher-v0.1.0) · [Smoke and archive report](../../testcases/reports/2026-12-11_komp_010_release_smoke.md).
