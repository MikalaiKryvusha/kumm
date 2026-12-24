# Launcher state and file selection · 2026-12-13

**Mechanism.** A second code path made its own decision without consulting the game receipt, selected folder, release identity or actual operation phase. See [the audit](2026-12-13_SUMMARY.md) and [the incident inventory](../../../OblivionRemastered/bugs/08_DONE_launcher_state_and_recovery.md). Quotes refer to the unmodified github tree at 31e99df.

| ID and impact | Baseline source and exact fragment | Failure and acceptance check |
|---|---|---|
| A1 · high | KrinikOblivionSetup.cs 81 `RemoveRequested?.Invoke();` | Browse from installed A to installed B, then remove. Original dispatch kept A. A confirmation must name B. Cancel leaves both. Yes removes only B. |
| A2 · high | KrinikOblivionGames.cs 149–155 `c.Kind = CopyKind.Krinik;` | Old receipt survives staged file moves. A pending undo must disable Play even on an initial installation. Rollback must work without the package catalogue and ownership of the operation lock must exclude launch. |
| A3 · high | KrinikOblivionLauncher.cs 1045 `string exe = game.Exe;` | A missing loader silently picked the default executable. Refuse when the declared file is missing. Preserve valid alternative loaders, legacy journals and explicit bootstrap. |
| A4 · high | KrinikOblivionUpdates.cs 391 `ASSET = "KrinikOblivionLauncher.exe"` | Versioned launcher asset was ignored. The reviewer reproduced rejection by 0.3.0 and 0.4.0. Select only the matching version or the old exact alias. Preserve the digest check. Older clients need a byte-identical unversioned asset. |
| A5 · medium | KrinikOblivionDelta.cs 228 `Path.Combine(dir, "install.ps1")` | A valid external KOMP payload was ignored. A one-file fixture must produce one seed and zero fetches. Keep content verification. |
| A6 · medium | KrinikOblivionLauncher.cs 223 `newest == null ? "нет"` | Empty baseline read as a legacy marker and first crash missed. New baseline, first crash and repeat must yield 0,1,1 cumulative callbacks. Do not send history. |
| A7 · medium | KrinikOblivionLauncher.cs 987 `Name = "Conan Exiles " + GameVersionText(c)` | Two copies were named after the wrong game. Use Oblivion Remastered and the actual copy version. |
| A8 · medium | KrinikOblivionLauncher.cs 854 `Ui.T("st.removed")` | The displayed number counted staging and commit steps as removed files. Retain the progress bar and elapsed time, omit the fictitious file count. |
| A9 · high | KrinikOblivionInstall.cs 410 `game.Status == "outdated"` | A missing pack-only file made the recommended uninstall inaccessible. Only a matching receipt may clean up an incomplete install. Externally modified files remain conflicts. |

**Reproduction.** Run `python -I -X utf8 testcases/tools/komp040_launcher.py --ui` from KUMM with the game closed. The pre-edit fixture run failed external payload reuse, incomplete removal and pending classification. The first UI harness assumed an invisible parent had visible children. Read actual form state and callback arguments instead. Direct launcher verification and manual release testing remain separate.

**TWINS.** Searched `Conan|CopyKind|RemoveRequested|PlayEntry|Komp.Pending|ReadJournal|LocalBundle|IsBundle|ASSET|OfferCrashReport|st.removed`. The table covers the nine active failures. The old report.2 label only appeared under the snapshot flag. The regular button and crash prompt both dispatch to the shared feedback application. The obsolete external uninstaller was dead code and was removed. Neither is counted as a separate user defect.

## Post-audit regression found during integration

**A10 · high.** Before 1bd65ac the two calls `Delta.DeleteDir(BundleDir)` and `Directory.GetDirectories(gameDir, "Krinik_*" + STAGING)` in Updates and Delta discarded unrelated files. Reproduced on disposable copies first. TWINS: both ZIP and manifest promotion now share CommitBundle. The independent recheck confirmed all three sentinels. An additional pending-swap record closes the previous two-move gap on retry. The full test and limitations are in [bug 08](../../../OblivionRemastered/bugs/08_DONE_launcher_state_and_recovery.md).
