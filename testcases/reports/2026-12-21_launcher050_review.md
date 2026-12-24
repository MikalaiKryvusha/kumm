# Launcher 0.5.0 · local review and retest, 21 December 2026

[Plan and decisions](../../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md) · [independent review](2026-12-21_launcher050_independent.md) · [sources](../../../OblivionRemastered/researches/154_launcher_compatibility.md) · [previous rehearsal](2026-12-21_komp042_local.md).

The reviewer examined all 14 active launcher source files, including unchanged modules, and traced the feedback and publishing integrations. The initial candidate was REFUTED. The primary agent performed corrections and local retests. No second independent verdict. No deployment, publication, upload, tag or desktop shortcut change.

[Candidate](../../.work/komp042/github/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.5.0.exe) · local commit e14bdcc on the existing 0.4.2 worktree · SHA-256 E144E0AF0F3A21F5B0EB4A68BA2911D41477A2C689BC6EDF3A9A7C86E0529787. Assembly 0.5.0.0, product 0.5.0. Embedded guide matches pack 0.4.1 byte for byte. Local Defender custom scan exited 0 with no threats reported for this file. No external scan or public delivery test.

## Findings and disposition

| Review item | Control, change and actual result |
|---|---|
| Additional offer defect | I accepted a bare launcher tag as a positive fixture. The original decision failed the new empty-assets case. The corrected decision and stale click path require a newer launcher tag and a unique usable selected file. Invalid name, duplicate, missing, starter, zero or malformed size, empty digest or URL prevent both offers. A corrected release restores the launcher action. The existing generic alias remains supported. The feed identifies the asset. Downloaded bytes are verified separately. |
| 1 · rollback | The original implementation tried to allocate a second copy even with a verified previous file. A directory occupying the scratch destination reproduced that dependency. Same-volume restore passed replacement, removal, partial rollback and retry without the copy. I did not fill a physical volume. |
| 2 · handoff | The dry window logged an attempted start from Krinik_Stand. The corrected installation and upgrade handlers keep the same form and never dispatch the inert file. |
| 3 · publisher | The original stage accepted a manifest missing a required payload. Checking the actual catalog against paths, hashes and lengths now rejects incomplete bases and patches before output. Duplicate legacy markers fail on either. The real replay still produced 23 assets, 61,793,943 B and 93 inherited units. |
| 4 · disk reads | I removed one redundant full post-commit inspection by returning the already verified result. Further reads in planning and under lock remain. No whole-operation I/O budget claim. |
| 5 · repair | Reproduced missing file rejection with current and newer recipes. Restore absent pack-only files after receipt validation. Changed user bytes remain protected in both cases. Applying unchanged settings on a disposable game asked once and restored the missing file. |
| 6 · receipt | An object and an overflowing number raised exceptions. A fraction was incorrectly accepted. Each invalid installation is now isolated from the second valid copy. |
| 7 · feedback | The old binary labelled the reporter 0.4.0 as launcher. On the new embedded reporter RU and EN drafts distinguish launcher 0.5.0, tool 0.4.0 and pack 0.4.1. The test supplies the child environment and calls Details directly. No email. |
| 8 · progress | Capture the denominator once. A concurrent 100,000 stage-change run passed. I did not measure the original race frequency. |
| 11 · missing catalog | Corrected the bilingual resource to identify catalog.json. I checked the compiled text separately. |
| 9, 10, 12, 13 · open | Keyboard selection, copy list scroll offset, legacy 0.1.0 export compatibility and repeated font allocation remain review findings. No changes to these paths in this pass. |

## Functional evidence

Use the [previous reproduction commands](2026-12-21_komp042_local.md#reproduction) with the same KOMP_TEST_TREE and a new stage output. The historical worktree name does not select the executable. Run these additional checks from KUMM with TEMP, TMP and TMPDIR under .work/tmp.

~~~powershell
python -B -I -X utf8 testcases/tools/komp050_review.py
powershell -NoProfile -File testcases/tools/komp050_binary.ps1
~~~

All eight simulated profiles passed clean installation, offline reuse and 0.5.1 to 0.5.3 with no intermediate request. Missing base asset, corrected retry, both feed orders, two pages, future schema and legacy tagged readers passed. Both self-update asset names worked. Checksum failure and premature exit retained or restored the original stand executable. Settings passed 29 checks, variants passed 64 transitions. The isolated review suite passed 11 targeted checks, 37 existing checks and the settings window repair. The two-language UI suite passed at 96, 120, 144, 192, 288 and 384 simulated DPI. About dismissal captured 142 samples, first restored at 11 ms. Only one physical display was available.

| Historical replay on disposable games | Selected hashes | Transferred bytes | Resume offset |
|---|---:|---:|---:|
| Full RU | 645 | 5,872,279 | 2,254,592 |
| Full EN | 617 | 5,871,931 | 2,254,592 |
| Fixed RU | 61 | 663,979 | — |
| Fixed EN | 46 | 663,979 | — |

Cold Fixed EN used 202,866,579 B, voice switch 616 B, offline return and removal 0 B. All seven originals matched. The Full tests verified the previous installation while disconnected, removed ten obsolete paths and retained three unrelated files. These are isolated loopback results against actual catalog data. Logs are local under .work/komp042/_work/final050_*.log.

## Test incident

[Bug 217](../../bugs/217_DONE_komp_test_window.md). I let a .NET exception dialog reach the owner's desktop. The process was Review050.exe, PID 16880. I closed the dialog. The test combined snapshot auto-close with a live Apply action. The private desktop control captured closure from MetalWindow.OnLoad before confirmation. The exception itself did not recur, so its original throw site remains unconfirmed. Both interactive checks now require a private desktop and the repair case clears snapshot mode. I observed one prompt and installed status in repeated runs.
