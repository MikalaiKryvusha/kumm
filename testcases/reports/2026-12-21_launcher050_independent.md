> Compare pack with pack and launcher with launcher.

REFUTED for the initial local candidate. Independent static review, 21 December 2026. The quote is from AGENT_GUIDE.md. Line numbers refer to fddf361 with BuildInfo.g.cs and pack/CUMULATIVE.md modified at entry. Later edits by the primary agent require fresh checks.

| Claim | Observation |
|---|---|
| Independent versions | BuildInfo.g.cs:10–11 and build.py:46–59 select 0.5.0 for the launcher and 0.4.1 for the guide. Feed.Parse and Delivery.Decide compare separate series. The initial post-install handoff breaks that separation. |
| One update action | Widgets:466–477 suppresses the pack button when both exist. Launcher:1342–1348 rechecks click eligibility. Delivery:13–14 initially treats a tag without a usable EXE as an update. A subsequent working-tree edit checks the executable. |
| Base and patch | Updates:269–276 and Delivery:36–98 check base identity and declared assets. Publisher coverage is incomplete below. |
| Recovery | Install:624–657 records undo before mutations and checks displaced bytes. Low-space recovery requires additional disk space. |
| Costs | The evidence supports measured network budgets. It does not bound total disk reads. |

## Findings and retests

1. **P1. Rollback may itself run out of space.** KrinikOblivionInstall.cs:362–384, 641–642, 787–814 and KrinikOblivionUpdates.cs:737,1279. Remove a large managed file on a nearly full test volume, then deny replacement of the journal after the file moved to .previous. Uninstall has no preflight. For an update choose a removed file larger than the fixed 2 GiB reserve and remaining free space. Undo copies .previous to .undo before restoring. This fails for lack of space and keeps the game blocked by undo.json on retry. Reuse the validated same-volume previous file with move or replacement, or ensure recovery space before mutation. Interrupt recovery after each move and verify original hashes, journal and Play after a second recovery.
2. **P1. An unrelated older EXE can take over after a pack install.** KrinikOblivionLauncher.cs:1457–1459, KrinikOblivionUpdates.cs:1235–1237,1309–1316,1348, KrinikOblivionDelta.cs:135–159. Start 0.5.0 outside the target. Leave the correct catalog and an older KrinikOblivionLauncher.exe inside the target bundle. Selective installation extends it, selects only catalog and payload, then starts the existing EXE. The primary agent removed this handoff during review. Confirm the same PID and 0.5.0 window survive with the new receipt and no child process.
3. **P1. The publisher accepts an incomplete recipe.** pack/cumulative.py:15–46,50–75,100–134. Remove one payload row unique to one profile from the target inventory while keeping the original catalog and group bytes. Stage checks the remaining units but never reads the catalog. Delivery.Resolve iterates only declared rows. KrinikOblivionDelta.cs:152–156 then rejects that profile. Validate catalog identity and all referenced paths, sizes and digests for every profile before creating output. Include standalone and patch fixtures. testcases/tools/komp042_sources.py:32–40 checks missing catalog, a different failure. Also reject duplicate legacy markers on standalone notes at cumulative.py:87–97.
4. **P2. Repeated reads scale with the installed pack.** KrinikOblivionUpdates.cs:1115,1126 and KrinikOblivionInstall.cs:527,565,593,655,671,448–470. For an upgrade keeping a large file, both planning passes hash it, keep hashes it, and two full post-apply inspections hash it again. KrinikOblivionDelta.cs:488 counts only source scans. Instrument total bytes read by file and phase on a warm Full RU upgrade and a tiny settings change. Reuse the verified final inspection where safe. Preserve concurrent modification detection.
5. **P2. Missing installed payload has no direct repair path.** KrinikOblivionLauncher.cs:1299, KrinikOblivionInstall.cs:443–450,537, KrinikOblivionUpdates.cs:1112. Delete one managed file with no stock original, retain its verified source and retry. Same-profile settings returns immediately. Same-version inspection reports incomplete. A later upgrade retaining that path reports conflict. Clarify the repair criterion in plan 154. For recovery of missing managed files, distinguish absence from changed user bytes and test both. Uninstall followed by reinstall is a separate workflow.

## Coverage and limits

Whole-tree static review by module and call chain, including unchanged modules. Deep inspection focused on data movement and release decisions. The continuation below completes source coverage across all 14 launcher files. Runtime behavior remains unverified by this reviewer.

| File under KrinikOblivionLauncher | Coverage |
|---|---|
| BuildInfo.g.cs | Versions and metadata |
| build.py | Source set, compiler, resource and guide selection |
| make_res.py | Conversion and copy inputs |
| KrinikOblivionVersion.cs | RC order, invalid suffixes, equality, nulls |
| KrinikOblivionDelivery.cs | Priority, availability, combined transport |
| KrinikOblivionUpdates.cs | Feed, pagination, self-update, transfer, retry, offline pins, swap and archive paths |
| KrinikOblivionDelta.cs | Selection, source reuse, cache, hard links, space, assembly and cleanup |
| KrinikOblivionGames.cs | Discovery, fingerprint, journal, launch entry |
| KrinikOblivionInstall.cs | Catalog, receipt, comparison, locks, originals, settings, commit and undo |
| KrinikOblivionSettingsEdits.cs | Schema, history, Boolean edits, preservation |
| KrinikOblivionLauncher.cs | Startup, state, actions, dialogs, launch, guide, feedback, handoff and rendering entry points |
| KrinikOblivionSetup.cs | Profile, voice, folder and submit flows |
| KrinikOblivionWidgets.cs | Update plate, accessibility, notes, overlays and control inventory |
| KrinikOblivionText.cs | Bilingual message table, interpolation, units and language state |

Related paths inspected include pack/cumulative.py, CUMULATIVE.md, make_manifest.py, build-manager.py, version_label.py, legacy build-local-full.py and build-fixed.py, legacy catalog source conventions, feedback/ManagerEntry.cs, FeedbackWindow.cs and FeedbackReport.cs, feedback.manifest and the reporter EXE configuration. Legacy archives and binary resources were outside this source review.

Read against plans 154–158, testcases/reports/2026-12-21_komp042_local.md, review050_full_ru.log, review050_komp040_selfupdate.log, review050_komp042_{delivery,legacy,model,sources,ui}.log and review050_komp110_settings.log. Cross-checked assertions in komp042_sources, delivery, model, legacy and komp040_transfer. Reported fixture results are inherited evidence. No product or test execution, network, game writes, binary inspection or visual acceptance. No evidence of fabricated results. Re-run the listed counterexamples and original matrix on the corrected candidate before acceptance.

## Continuation of the same review

The initial candidate remains the subject. Later fixes have no independent retest in this report. Source coverage spans all 9,910 lines of the 14 launcher files as enumerated below, including static traversal of original files and inspection of executable statements by section. The count excludes generated resources. No claim is made about visual fidelity, live font availability, performance measurements, actual process timing or the behavior of any external program.

- BuildInfo.g.cs 1–24, build.py 1–78, make_res.py 1–54. Assembly identity, discovery, compiler options, tool paths, resources, guide and feedback inputs. The ignored res directory is a generated prerequisite. The checked working tree had the expected source filenames for the active skin. A standalone checkout needs the external art inputs named by make_res.py.
- KrinikOblivionLauncher.cs 1–3509. Includes startup, report and crash routes, async search and refresh, snapshot hooks, font loading, text measurement, shadows, image slicing, custom controls, placement and monitor changes, both layouts, title, version, backdrop caches, frame and native region lifetime.
- KrinikOblivionWidgets.cs 1–1341 and KrinikOblivionSetup.cs 1–570. Includes status wrapping and glyph caching, update layout and notes, input filters, game copy selection, modal focus, overlaid lists, profile rows, About dismissal and links.
- KrinikOblivionText.cs 1–416, KrinikOblivionVersion.cs 1–67 and KrinikOblivionGames.cs 1–485. Includes shared locale state, all messages, version ordering, search budgets, exclusions, Steam VDF, receipt and Play.
- KrinikOblivionDelivery.cs 1–102, KrinikOblivionDelta.cs 1–716, KrinikOblivionUpdates.cs 1–1551, KrinikOblivionInstall.cs 1–892, KrinikOblivionSettingsEdits.cs 1–105. Includes progress sampling, file identity, cache and seed management, ZIP stream, retry and cleanup, updates, installer and settings transactions.
- Additional code traced through feedback/ManagerEntry.cs 1–89, FeedbackReport.cs 1–206 and FeedbackWindow.cs 1–387. Includes single-instance behavior, ownership, environment, diagnostic collection and filtering, receipt fields, archive verification, email draft paths, fallback and native resource cleanup. Pack scripts inspected include build-fixed.py 1–115, build-local-full.py 1–187, build-manager.py 1–68, cumulative.py 1–156, make_manifest.py 1–357 and version_label.py 1–36. The separate historical .NET launcher project, game mods, binary art and external toolchain are outside this review.

### Additional findings

6. **P1. One damaged installation record can abort discovery.** KrinikOblivionInstall.cs:81–82,261,266–267, KrinikOblivionGames.cs:155–166,200–203, KrinikOblivionLauncher.cs:60,379,894–898. Put an object in files[0].bytes or an out-of-range numeric value in shippingSize. Convert.ToInt64 can raise InvalidCastException or OverflowException outside both catch filters. The constructor or unguarded worker can fail before the player can choose another game. Normalize invalid numeric fields to InvalidDataException. Test a remembered copy, two discovered copies and a valid retry.
7. **P2. Feedback identifies the wrong launcher.** pack/build-manager.py:32 fixes the reporter version at 0.4.0. feedback/ManagerEntry.cs:68,76–78 passes it into FeedbackWindow.cs:196, which labels it Launcher when invoked through KrinikOblivionLauncher.cs:568–572. With launcher 0.5.0 and pack 0.4.1 the draft reports launcher 0.4.0. Pass a distinct launcher version and retain the reporter identity in the archive. Assert Details in RU and EN without opening or sending mail.
8. **P2. Progress division can race a stage change.** KrinikOblivionUpdates.cs:34–46 reads Total twice. Between the positive check and division the worker can enter Install with total zero at line 1123. KrinikOblivionLauncher.cs:805 samples even for Install. Snapshot the denominator once. Test a timer read straddling a positive-to-zero transition. Static interleaving only, frequency unknown.
9. **P2. Keyboard cannot select setup choices.** KrinikOblivionSetup.cs:275–302,328–353,384,411–440 makes the shared controls nonselectable and activates by mouse or BM_CLICK. KrinikOblivionWidgets.cs:1120–1128 cycles only selectable controls. Tab through setup without a mouse and attempt to switch edition, text or voice. Add keyboard equivalents and visible focus. KrinikOblivionLauncher.cs:2223 suppresses button focus cues in the active skin.
10. **P2. Reopening the copy picker can hide the chosen installation.** KrinikOblivionLauncher.cs:947–954 resets Selected to zero while KrinikOblivionWidgets.cs:929–955 retains the old pixel offset. With ten copies, scroll to the last row, cancel and reopen. The first copy is selected offscreen. Reset scroll and selection together, and keep selection visible across DPI changes. Verify the destination after pressing OK.
11. **P3. Incorrect recovery guidance.** KrinikOblivionText.cs:218 names install.ps1. KrinikOblivionUpdates.cs:1091,1431 actually requires catalog.json. Extraction may already have removed the temporary path by the time the player reads this message. Test a missing catalog in both languages.
12. **P3. Legacy publisher regression outside the current pack.** pack/build-fixed.py:45–49,98 passes payload/plugins-fixed-en.txt to make_manifest.py:219–230, while fixed-0.1.0/catalog.json:132,139 uses names relative to payload. The small-file guard rejects these objects. Exercise the historical export with --check-only and preserve the modern unreferenced-object check.
13. **P3. Redundant font creation.** KrinikOblivionLauncher.cs:2774–2776 resets every column font before the active skin overrides sizes at 2820,2836,2849. Each changed size creates another Font at 2989. Repeating Relayout at constant DPI recreates fonts without a layout change. Assign the final role size once. Measure allocations over repeated relayout and check the same bounds and rendering.
