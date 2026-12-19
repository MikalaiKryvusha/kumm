# Research 65 — Krinik Oblivion Mod Pack: baseline, Conan lessons and distribution

> **Created:** 2026-12-10 · owner kickoff in chat.
> **Parent:** [KUMM master plan](../../MASTER_PLAN.md), [Oblivion baseline research](63_oblivion_russian_base.md).
> **Status:** Initial research complete. Storefront support, catalog, distribution rights and the LFS delivery path are phase 1 investigations.
> **Outbound:** Decisions and evidence for the [epic](../../plans/65_EPIC_krinik_oblivion_mod_pack.md).

## Owner's scope

> Начинаем ОГРОМНЫЙ эпик - Krinik Oblivion Mod Pack - аналогичная история как делали по Conan Exiles.
>
> Это будет сборка Криника для Обливион ремастеред. Будет умный красивый лаунчер, через который можно скачать сборку с ГХ, установить на локальную копию игры, можно обновить лаунчер, можно обновить сборку, и можно управлять модами, которые включены в сборке - можно их отключать или включать, и дано описание, что они делают.
>
> Сборка собирается в основном из готовых модов сообщества, но и возможно какие-то моды будем сами писать, локализовывать на русский язык, модифицировать, адаптирвовать, делать слои совместимости друг с другом. Сборка должна быть "под ключ", работать стабильно, без багов, без конфликтов модов. Должна быть возможность отправить автору отчет о работе сборки - очень похоже, как делали в Конане. Но в конане мы учились, а сейчас мы умеем, как нужно делать, и как не нужно делать. и в Обливионе сразу делаем как нужно делать, используем лучие практики и наработки. Макеты лаунчера рисуем в KUIPS. Создаем публичный репозиторий сборки Krinik Oblivion Mod Pack, пишем красивый ридми.
>
> За основу используем уже ту сборку, что собрали - это "ванильная пофикшенная БАЗА". Лаунчер позволяет установить как Krinik Oblivion Fixed Vanila Mod Pack - только база - UOCP, Perfomance fix, инжекторы модов - минимальная база, чтобы исправить сломанный ванильный обливион. И можно установить полный Krinik Oblivion Mod Pack - он включает и базу пофикшенную, и сборку модов.
> Так же лаунчер предлагает варианты языка установки сборки, можно ставить на английском языке, можно ставить на русском языке. Руссификаторы текста от Сегнетофазы, и два варианта руссификации голоса - храним в Гитхаб Бардж Файл Сторедж.
>
> Начинаем с эпик планирвоания, создания репозитория, изучения опыта Конана

The [owner's additional list](../../ideas/oblivion/28_oblivion_krinik_additional_mod_candidates.md) supplements the older Krinik inventory. The verbatim first commit, `5eefed0d`, also records that Nikolai discusses and decides on every mod, and that the agent researches its capabilities and integration effort. The KUMM engine roadmap supplies tooling and prior art. The public pack and launcher are the deliverables of this epic.

## Local evidence

| Source observed | What it establishes | Consequence for Oblivion |
|---|---|---|
| [December install history](../../games/OblivionRemastered/INSTALL_HISTORY.md) and private `oblivion-remastered-modpack` snapshot `ae99a5d` | MagicLoader 2.9b, OBSE64 0.2.2, UE4SS 3.0.1.a, UORP 1.0.9 and language overlays were used. OblivionPerfFix 2.0.0 was measured. About 40 full-pack mods were staged in six batches. The snapshot contains `Plugins.txt`, the installed-file list and loader configuration. | Reconcile the original archives, installed files and experiment history. The upstream patch in the kickoff is called UOCP there, while the actual installed project is [Unofficial Oblivion Remastered Patch, UORP](https://www.afkmods.com/Unofficial%20Oblivion%20Remastered%20Patch%20Readme.html). |
| [June 2025 inventory notes and December research](63_oblivion_russian_base.md) | The early list and the December installation represent different sets and versions. The latest assembled game includes experiments beyond the fixed base. | Enumerate a single candidate catalog with source/status evidence, then derive the minimum fixed profile and additional full-profile modules from recorded owner decisions. |
| EXP-0634 in [EXPERIENCE](../../EXPERIENCE.md) and [Oblivion game map](../../games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md) | UE4SS Lua modules only started from the observed `mods.txt` path. Wrye Bash produced a Bashed Patch on the active plugin set, with selected merges declined so MagicLoader could still see UORP-RU. | Validate load order and activation by actual logs. A plugin switch must preserve the correct patch and required plugins for the resulting profile, or the launcher must reject the switch and explain why. |
| [Conan launcher epic 57](../../plans/57_EPIC_conan_launcher_self_sufficient.md) and [discovery research](../conan-launcher-self-sufficient/README.md) | Conan matched a discovered game version to a release, supported manual discovery and displayed transfer progress. Its stand produced states through the actual player path and isolated user state. | Reuse the player journeys, test mechanics and game/version gates. Prove them with Oblivion-specific roots, layouts, loaders and stores. |
| [Conan delta recon](../conan-launcher-delta-update/README.md), plan 57 phase 6 and EXP-0594–0596 | RC1 → RC2 originally downloaded 12.8 GB despite only 37.3 MB of actual changes. Many repacked paks differed byte-for-byte. The later per-file manifest stood on a real HTTP fixture. A hard-linked staging file written in place can also change the live install. | Preserve byte stability, use a hashed asset inventory and measure bytes transferred from day one. Stage separately and test interruption, restore and content identity. Keep a complete install path. |
| Conan source `_config/player-report/collect_report.ps1`, `_config/public_release/make_public_tree.py`, [EXP-0633](../../EXPERIENCE.md) | Real logs may include identifiers and local paths. The collector filters and rescans the archive, and public Conan was assembled as a deliberate export. | Keep an allowlisted report and a public-safe tree. Provide an in-launcher review before the player submits. Start public Git history with reviewed public content. |
| [KUIPS authoring documentation](https://github.com/MikalaiKryvusha/KUIPS), local `../KUIPS/README.md`, Conan `_config/launcher/design/mockups.html` | KUIPS already has a mockup, screenshot and approval flow. | Use KUIPS for Oblivion launcher flows and state previews. Reuse scenarios such as game not found, disk full and interrupted update. |

Two known Russian voice candidates come from the earlier work: SynthVoiceRu + All Original Voices (4,964,194,037-byte archive, accepted locally) and Shimon Mood (10,760,590,095-byte archive, rejected locally for cut lines and lip sync). These are the candidates to identify and re-evaluate. The new two-voice requirement does not by itself choose an exact second package or a default. See [research 63](63_oblivion_russian_base.md) for the author sources and observed behaviour. Segnetofaza's text is a separate overlay.

## Industry sources and implications

| Source | Finding | Implication |
|---|---|---|
| [GitHub Releases limits](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), [draft publication](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository), [immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases) | Release assets are individually under 2 GiB, with up to 1,000 per release. Drafts allow assets to be assembled before publication. Immutable releases lock assets and tags, with a release attestation. | Use GitHub release metadata for discovery, with exact asset sizes and digests before a release becomes visible to the launcher. Keep launcher and pack versions independent. |
| [Git LFS file caps](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage), [billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) | Free and Pro list 2 GB per file and 10 GiB of included storage and download bandwidth. Even the Enterprise Cloud per-file cap is 5 GB. Download bandwidth counts against the owner. | Shimon's measured archive exceeds every single-file cap, and both exceed Free/Pro. Prove chunks strictly below the applicable limit using substitute data, pinned revisions and digests. Measure anonymous download, resume, extraction space and bandwidth cost. Treat the budget and redistribution status as open. |
| [Nexus Mods Collections guidelines](https://help.nexusmods.com/article/115-donation-points-faq) | Nexus distinguishes referencing mods from redistributing their files and points to their authors' rights and permission settings. | Keep source, license/permission, exact archive ID and permitted delivery route in the manifest inputs. A mod with an origin-only delivery route needs a supported acquisition flow or a documented release blocker. This review also applies to the voice assets and modified upstream files. |
| [UORP official readme](https://www.afkmods.com/Unofficial%20Oblivion%20Remastered%20Patch%20Readme.html), [Wrye Bash Remastered support](https://github.com/wrye-bash/wrye-bash/issues/699), [Wrye Bash general readme](https://wrye-bash.github.io/docs/Wrye%20Bash%20General%20Readme.html) | UORP load order and Deluxe variants are explicit. Wrye Bash combines supported changes. There can still be intentional record overrides and overlapping assets. | Use xEdit and file/config ownership analysis together. Record who wins and why. Build a reproducible baseline and validate save/load, not just startup. |
| [The Update Framework security properties](https://theupdateframework.io/docs/security/) and [GitHub release attestations](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases) | An asset hash protects against corruption relative to trusted metadata. Authenticity and replay/rollback need separate guarantees. | Compare signing and feed options before implementing self-update. Test a corrupt asset, incompatible game or launcher, replayed metadata and interruption before file replacement. |

## Launcher development entry

Nikolai asked to start development planning after the Ivory visual corrections. He also specified removal to two target states: a clean game or the Fixed Vanila profile. The immediate engineering slice is the first Windows window plus a read-only operation planner. Plan 66 owns the evidence for the real baseline.

| Evidence | What the first test uses |
|---|---|
| Conan `KrinikConanGames.cs:161–198` and `KrinikConanLauncher.cs:476–552` distinguish discovery, installation ownership and availability of a compatible release. An unpacked bundle alone is weak evidence of installation. | Use separate game identification and KOMP installation records. Keep fixture and observed game versions traceable to their sources. |
| Conan `KrinikConanVersion.cs` and its version-order cases provide numeric RC and stable release ordering. `KrinikConanDelta.cs` compares hashes and stages changed content before application. | Reuse the version cases and staged-plan shape. Keep file application and self-update reserved for their own acceptance cases. |
| `Deploy-ModPack.ps1:117–130` records created and replaced paths and preserves the first backup. [Oblivion's install history](../../games/OblivionRemastered/INSTALL_HISTORY.md) shows `Plugins.txt` backups and original voice archives saved before replacement. | Keep one model of desired state for Full → Fixed and both transitions to Clean. Make the original state and each profile's streamed file set explicit. |
| [Microsoft WebView2 runtime distribution](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/distribution) requires the runtime on the client and describes detection, online provisioning and offline installation. [Microsoft guidance for secure WebView2 apps](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/security) describes restricting navigation and validating messages before invoking native functionality. | Try the Ivory HTML in a standalone Windows shell. In the probe, allow local bundled UI, validate the UI-to-host commands, handle external links explicitly, and observe runtime presence or absence. Set the shipping host only after the native run. |

The KOMP checkout now builds a read-only Windows prototype. The [native run](../../testcases/reports/2026-12-10_komp-native-readonly.md) observed the calculated operations on controlled targets. The game archive library and workspace for inspecting the real baseline stay in OblivionRemastered. See [plan 67](../../plans/67_epic65_phase1_komp_launcher_development_entry.md).

## GitHub storefront reference

The [public Conan README](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack#readme) leads with project artwork, language navigation, a release action, a cover and screenshots. Its About box identifies the game and has discovery topics. The public KOMP repository already contains launcher source, the selected Ivory design and the approved 4K artwork. GitHub lists no KOMP releases as of 2026-12-10. The art master is 8,289,166 bytes.

| Reference element | KOMP MVP |
|---|---|
| Cover | Use the approved Cyrodiil illustration. Publish a smaller WebP crop for the README and link it to the full illustration. |
| Project entry and language navigation | Put the game and development status at the top. Provide Russian and English README entry points. |
| Release action | Point to Releases and state that the first release is in development. |
| Screenshots | Show the profile and language dialog captured from the Windows prototype on synthetic data. Label the prototype. |
| Player guide and version badges | Revisit with the first published, tested build, using the release's real data. |
| About | Keep the current game description and add game and modding topics. |

[GitHub README documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) describes branch-aware relative links and images. [GitHub preview documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) recommends a 1280 × 640 image under 1 MB for its separate sharing preview. Use an image with the same composition if the repository's settings are available in the authenticated browser. The README can be checked independently on the public landing page.

## Findings and unresolved decisions

1. First prove one reproducible fixed baseline on an isolated clean copy. Then add localizations and approved full-profile modules. Reuse the Conan test scenarios and release sequencing, and verify every Oblivion-specific assumption.
2. The catalog should capture version, source, effect, dependencies, exact files, conflict and save impact, localization, integration work, distribution permission and Nikolai's decision. A past local install proves historical use.
3. The next phase can build candidate cards and use test fixtures while owner decisions are pending. Nikolai decides inclusion per mod. [The baseline dossier](../../games/OblivionRemastered/PACK_BASELINE.md) records SynthVoiceRu as the default. The second voice, supported launch builds and stores, and any paid LFS delivery still need evidence. No billing change is required for planning.
4. Anti-patterns to guard against: making the working repo public, building the feed from an unfinished release, repacking all content on every edit, accepting a partially extracted bundle, assuming that a green test launched the intended binary, sending raw logs, and letting a switch leave a dependency or compatibility patch behind.
