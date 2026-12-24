# Launcher 0.5.0 · interruption, build resources and feedback

## 1. Scope

[Repair plan](../../../OblivionRemastered/plans/161_DONE_epic159_2_repair.md) · [review and backlog](../../plans/launcher050_backlog.md). Verify real process loss during repair, prevent duplicate backup data and reproduce the remaining two open findings. The twelve partial cases remain tracked separately.

## 2. Artifact

Local candidate 9959fdd, SHA-256 2F21D190E641625DD006C83CE27F27E8D2210906D5B97127D613FDB713A6069A. The launcher identifies itself as 0.5.0, the guide matches pack 0.4.1 and the feedback assembly identifies itself as 0.4.0. No publication or installation. A local targeted Defender scan of these bytes exited 0 with no threats reported. No external scan. No independent verdict on this candidate.

## 3. Expected and setup

Run on Windows under .work/tmp against real methods loaded from the packaged EXE. The disposable C# host calls the existing planner and installer with the same audit and progress contracts. Python stops only that host, waits for exit and checks the partial state before starting fresh recovery. No game, live files, mail client, network service or crash dialog is required. The fixture has two edited files, one missing file, an unrelated neighbour and a save. Full also has a missing edit record, a Quickbar plugin and a custom setting.

Expected: each durable mutation must correspond to the undo record. Pending repair blocks Play. Recovery must return every prior byte including receipt and settings. A clean retry must preserve each distinct edit exactly once. A second verification is read-only. Independent changes must stop rollback without overwriting the changed path.

## 4. Failing controls

- At 1e23b0d the first actual replacement followed by interruption, recovery and retry left four backups totaling 54 bytes for two edits totaling 27 bytes. See [245](../../bugs/245_DONE_komp_repair_retry.md).
- With plate-secondary.png absent, the old builder returned 0 and the resulting assembly reported Skin.On=False. See [237](../../bugs/237_DONE_komp_asset_preflight.md).
- In the embedded reporter, 0.4.1 appeared correctly but 0.5.0-RC1 produced “not installed”. See [234](../../bugs/234_DONE_komp_rc_feedback.md).

## 5. Changes and observed results

| Stop point | Profile | Result |
|---|---|---|
| All operations staged, before publishing undo | Full | No managed mutation. Recovery and retry passed. |
| First replacement | Full | Prior receipt and all edited bytes restored. A later change to just one file required 17 new backup bytes and retained both earlier versions. |
| Second replacement | Fixed | An external edit blocked recovery. Restoring the expected bytes allowed retry. A separately altered backup blocked repair with no overwrite. |
| Missing file restored | Full | Rollback removed that file and restored the two edited neighbours. |
| Quickbar update | Full | Original configuration restored exactly. Subsequent repair kept bNumbers and restored the missing default. |
| Receipt promoted | Full and Fixed | Both returned to the old receipt, then repaired successfully. |

All seven process-loss cases passed against the final EXE. Every initial retry reused both existing backups, charged zero additional backup bytes and retained exactly two complete copies. The 32-character folder prefix is a lookup hint. A full digest comparison under the writer lock decides reuse. New backups are copied into the transaction workspace and verified before promotion without overwrite. Existing historical folders are untouched. For the second distinct repair I checked the two new file timestamps against actual filesystem metadata. Every other receipt field and managed byte matched.

Build preflight reads the ten jobs from make_res.py. Isolated builds rejected missing secondary, missing icon, empty divider, corrupt wallpaper and corrupt language plate. The complete retry loaded the active skin and all ten embedded names and produced the exact final digest. Removing the primary plate left the known-good EXE unchanged.

Fourteen embedded draft checks covered RU and EN with no receipt, stable, RC1, RC.12, lowercase rc3, invalid RC0 and an arbitrary suffix. The reporter now distinguishes unknown from absent and excludes free-form input. The older collector stand passed 59 checks, including unreadable logs and omission of oversized or malformed crash data. No message was sent.

## 6. Reproduction

~~~powershell
$env:TEMP=$env:TMP=$env:TMPDIR=(Resolve-Path .work/tmp).Path
$env:KOMP_TEST_TREE='komp042'
python -B -I -X utf8 .work/komp042/github/KrinikOblivionLauncher/build.py
python -B -I -X utf8 testcases/tools/komp159_recovery.py
python -B -I -X utf8 testcases/tools/komp159_assets.py
powershell -NoProfile -File testcases/tools/komp159_feedback.ps1 -Launcher .work/komp042/github/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.5.0.exe
powershell -NoProfile -File testcases/tools/komp050_binary.ps1
python -B -I -X utf8 testcases/tools/komp159_instance.py
python -B -I -X utf8 testcases/tools/komp040_selfupdate.py
python -B -I -X utf8 testcases/tools/komp050_review.py
python -B -I -X utf8 testcases/tools/komp042_delivery.py
~~~

Local logs under .work/komp042/_work include recovery_before245.log, final245_recovery.log, preflight237_before.log, final245_build.log, feedback245.log, recovery245_review.log and recovery245_delivery.log.

## 7. Limits

The seven stops exercise the transaction, not a physical power cut or a full disk. Test-only state controls near a real installation are forbidden. The self-update and one-window checks ran against the final binary. The broader delivery and UI suites ran after the repair change and before the independent resource and feedback changes. Historical EXE transitions, physical mixed-DPI movement and other partial cases in the index remain open.
