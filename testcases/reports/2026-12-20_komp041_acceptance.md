# KOMP 0.4.1 and Launcher 1.1.0 · local release preparation

20 December 2026, Minsk. [Owner scope](../../../OblivionRemastered/plans/144_DONE_EPIC_komp041.md) · [checklist](../TC_komp041_materials.md) · [delivery tests](2026-12-20_komp110_delivery.md).

## Installation and startup

The working 0.4.0 installation differed from the published release. I preserved local changes before using KompInstall from the 1.1.0 EXE to remove it. I installed published Full RU 0.4.0 from the release reference, verified 674 file hashes and zero stale paths, then ran the comparison. The normal update transaction applied the Full RU 0.4.1 catalogue from full05 and verified all 691 file hashes and zero stale paths. Quickbar bHideSheathed was 0. The installed 0.4.1 map, receipt, selected release objects and desktop launcher were left in place. The former 0.4.0 shortcut is backed up locally. No release or upload.

On the owner installation the 1.1.0 Play button launched OBSE64 with the developer remote present for the smoke test. [Main menu](../../.work/komp041/_work/docs041/menu041.webp) showed the pack label 0.4.1. New Game entered the opening movie, then the [character editor](../../.work/komp041/_work/docs041/new041.webp) with the Presets tab. UE4SS reported main-menu and editor readiness. MSPR reported six modules started and zero failures. Quickbar attached eight slots. Exit code 0. Full RU verified again after exit. All saves and game settings matched the initial snapshot. Four additional CrashReportClient.ini files were observed. No player saves were loaded. No broad gameplay or speech matrix was attempted.

## LTSharpe Showcase

One accepted measurement per complete Full RU release. Ryzen 7 5700G, RTX 5070 Ti, 3840 × 2160, driver 621.40, own profile, 29 recorded settings matched, Clear at 18:15, same route, identical UE4SS DLL and configuration, normal OBSE64 launch. No forced stock/fix toggle. Both runs warned that OBSE64 did not forward -FixedSeed. Each used the clock for random seeds. No CPU contention warning in the two accepted reports.

| Measurement | 0.4.0 | 0.4.1 |
|---|---:|---:|
| PerfFix | 2.0.1 | 2.0.2 |
| Stationary hold, observed seconds | 30.024 | 30.017 |
| Timed frames, excluding fades | 3,588 | 3,563 |
| Average FPS | 33.8 | 33.5 |
| 1% low FPS | 21.9 | 22.0 |
| 0.1% low FPS | 18.1 | 15.1 |
| Median frame, ms | 29.42 | 29.44 |
| P99 frame, ms | 45.62 | 45.35 |
| Worst frame, ms | 90.9 | 163.2 |
| Hitches | 2 | 4 |
| Game thread, ms | 17.34 | 17.47 |
| GPU, ms | 28.41 | 28.64 |

Average FPS fell by 0.3. The second sample had a substantially worse longest frame and two more hitches. One pair cannot establish a recurring regression or its cause. Both were GPU-limited. The scene was measured for 106.2 seconds per run. Both holds started and ended at 63301,11700,708.

[0.4.0 kit report](../../.work/komp112/lt202/kit/captures/bench/20261220-203144-komp040static/report.md) · [0.4.1 kit report](../../.work/komp112/lt202/kit/captures/bench/20261220-203848-komp041static/report.md). An earlier 0.4.0 attempt was excluded because the vendor scenario had reset to a three-second hold and reported high CPU interference. Another attempt failed before launching the game due to an inherited PowerShell module path. The [project runner](../../tools/komp_showcase.py) now derives a separate scenario, retains the vendor route, and checks the actual hold and completed route. The three-second log failed the guard.

## Combined review

One independent reviewer examined the full batch. Chrome confirmed the reported navigation issue on a local copy with heading IDs removed. The English text fragment matched the top language link, leaving the intended heading 3,348 CSS pixels down a 600-pixel viewport. Using RU and EN for the top links put both release headings in view at about 297 pixels. I reran the local link and asset checks, then tested the RemoteLLM routing function and mobile Chrome at 390 pixels. The static previews use the private kuips route. Do not publish those private addresses. No second reviewer was called.

## Version and publication evidence

All ten Full RU version files matched the ledger, including build numbers and timestamps. Full EN has nine records without the Russian localization. Fixed retains its original payload without these version files. Seven startup stamps were confirmed in UE4SS.log and SlowMotion in MSPR.log. QuestCompatibility and RussianLocalisation were verified from their files. CharacterSaver is 0.9.0, all other records are 1.0.0. SlowMotion is build 2, the other nine are build 1.

The final bilingual PDF has 31 pages. The guide and README lists were checked against one another for 126 rows in each language. The PDF had 457 link rectangles without unresolved destinations in the local check. The new Russian menu capture was incorporated after the game smoke run. The EXE was rebuilt with that guide, and the same binary was placed on the owner machine. The Play smoke used the preceding guide resource. The final EXE was inspected for version, four release URLs and embedded PDF checksum. Browser previews decoded the three approved GIFs in each language, including the same Presets recording. Local validation did not check external badge servers or future GitHub rendering.

- Launcher 1.1.0, versioned and compatibility copies, SHA-256 `ed2babe9a43bbdb5b38820819cd716de63abf64629ccf09cc3235a7589824a7d`.
- Guide and embedded resource, SHA-256 `bc99eed37de45b62e04340ac096c50cbfcfc92634aed2a1ddcb375de4deef97d`.
- The four download buttons in README and the combined notes include the filename and digest. At release, complete the [VirusTotal procedure](../../researches/oblivion/KOMP_RELEASE_VERIFICATION.md) and check the live downloads and links. Any new binary requires regenerated checksums.
