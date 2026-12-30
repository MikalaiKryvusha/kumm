# D20 · protected edition starts

30 December 2026 · [Release decisions](../../TC_komp060_release.md#edition-guard) · [Fixed evidence](../../reports/2026-12-30_coord49.md#fixed-editions). [TESTED: 2026-12-30 · both d20 Fixed starts, speech, named loads and System exits · testcases/reports/2026-12-30_coord49.md#fixed-editions] Only the current game operator switches, starts and decides. This is the existing fru1 title and load path for d20. It never uses Continue. Never run a Full driver on Fixed.

Spent identities include d20enfixed62a, d20rufixed62a and d20enfull61a. Keep the two Fixed System checks independent of the hero menu. In Full, opening a hero page can leave a stale visibility flag. See [the verified exit routes](ROUTE_EXIT.md) before choosing the terminal action.

## Before each switch

Work from the main KUMM directory. Read the current game and automation notes. Require a completed prior recovery, idle game and launcher, no pending recovery, a free lease and enough space for rollback plus more than 122 GiB before Play. Use new names every time. Retain the previous backup directories, both settings ZIPs, receipts and originals. Stop on any error or missing reply. Do not retry an uncertain input.

| Selection | Example unused name | Language | Voice | Files |
|---|---|---|---|---:|
| Full | d20enfull61a | en | original | 806 |
| Fixed | d20enfixed61a | en | original | 53 |
| Fixed | d20rufixed61a | ru | SynthVoiceRu | 136 |
| Return Full | use a new lease and backup | ru | SynthVoiceRu | 901 |

Use the live operator suffix. Alternative Fixed voices have 125 files for EN SynthVoiceRu and 64 for RU original. Assign the actual row to the variables, for example

```powershell
$x='testcases/tools/komp-scene/route_fixed.py'
$tool='testcases/tools/komp-scene/route_stand.py'
$run='d20enfixed61a'
$lang='en'
$edition='fixed'
$voice='original'
$cat='db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb'
$backup=".work/coord49/back_$run"
$copies=".work/coord49/pair_$run"
```

For **Fixed only** run `python -B -I -X utf8 $x reserve $run $lang --voice $voice`. It takes kumm-pack15 for KOMP_<run>, checks the original 64 (18 saves) and captures and verifies the settings. For **Full**, including the return, use the usual lease and preflight from [Full](ROUTE_STAND.md), with these commands under the same operator

```powershell
node D:/work/ai_sandbox/_tools/machine-lock.mjs take --who kumm-pack15 --what "KOMP_$run" --minutes 90
python -B -I -X utf8 testcases/tools/komp_settings_backup.py capture --who kumm-pack15
python -B -I -X utf8 testcases/tools/komp_settings_backup.py verify --who kumm-pack15
```

Independently verify the 64 originals, both receipts, current profile and all installed hashes before switching. Require both the source and destination catalog to be d20. Record the pre-switch receipt pair separately. Preview first

```powershell
$switch=@('-Pack','.work/komp051/d20','-Expect',$cat,'-Edition',$edition,'-Lang',$lang,'-Voice',$voice,'-Backup',$backup)
powershell.exe -NoProfile -NonInteractive -File testcases/tools/komp_switch.ps1 @switch
```

Read the exact changes and space required. Only on agreement run the same command once with `-Apply`. Inspect the installed count and hashes, settings verification and both receipts. For an already matching installation skip the switch. Capture fresh copies for **each** run, even on return

```powershell
$live='D:/Games/Oblivion/Oblivion_Remastered/.komp'
$sha=(Get-FileHash "$live/installation.json").Hash.ToLowerInvariant()
if ((Get-FileHash "$live/installation.copy.json").Hash -ne $sha) {throw 'different receipts'}
New-Item -ItemType Directory -Path $copies -ErrorAction Stop
Copy-Item -LiteralPath "$live/installation.json","$live/installation.copy.json" -Destination $copies -ErrorAction Stop
$b=@($run,$lang,'--voice',$voice,'--copies',$copies,'--sha',$sha)
```

## Bind and start once

Time preparation separately from the required stationary world hold. Before preparation and immediately before Play run `python -B -I -X utf8 $x window $run $lang` for Full. Fixed checks automatically. Require 65 minutes left on the 90-minute lease. This covers the 35-minute desk, channel and startup waits, both reviews and recovery with a margin. It cannot cover an indefinite process hang. Monitor the actual clock. If short before launch, do not start. If already running, prioritize System exit and verified restoration. Never renew a bound lease in place. If recovery is outstanding preserve the run, journal, originals, backups and lock, check the last witness and follow the existing save recovery procedure under the operator's control. Never repeat Play or a terminal action for recovery.

With original speech listen to a spoken line in the actual game and record its language separately. A localized title alone cannot verify speech. If no line is available, mark speech unverified.

Full EN uses the existing procedure. Use `python -B -I -X utf8 $tool template $run $lang --voice $voice`, then `python -B -I -X utf8 $tool bind @b` and `python -B -I -X utf8 $tool verify @b`. Compare all seven hashes. Set `$dir=".work/coord47/routes47/candidates/$run"`. Run `python -B -I -X utf8 "$dir/stand19.py" digest`, then the same driver with `dry`, then `prepare $run`. Use `pwsh -NoProfile -File "$dir/start19.ps1"` for protected Play. Review [load](ROUTE_LOAD.md) with `@b` and [exit](ROUTE_EXIT.md) with the actual EN arguments, explicitly including the voice. Check Steal in the current SDK log, version and Feedback.

Fixed uses `python -B -I -X utf8 $x prepare @b`. Check the digest, dry output, prepared name and guard. Both editions require guard 247b988b90a816df82a5545761763467760b93f7c06c994f8be02c8829ad3b9a. Observe the filming rules and use the hook reader before starting. Keep the supervised start process alive through cleanup with a second console ready. For Fixed only

```powershell
python -B -I -u -X utf8 $x start @b
```

Use the same variables in the second console. Review the actual title and exact slot as in [load](ROUTE_LOAD.md). Check the displayed version and language. Inspect both Cyrillic group headings and Latin controls, the opened row and dialog. A blank heading is issue 49, never evidence of a readable name. Require exact model identity, child, hash, screenshot and question. Each approval requires its own live decision. Read lines separately

```powershell
python -B -I -X utf8 $x labels @b
python -B -I -X utf8 $x approve-labels @b --decision $first
python -B -I -X utf8 $x approve-dialog @b --decision $second
```

The dialog command without approval can recover lost console output. Require one F38 submission, the live unfrozen hero, 31 seconds still, matching position and HP/MP, manual.checked and active. Fixed has no SDK load event. The recorded count is the submitted confirmation. Inspect the result and retain eligible media. Use the actual channel identity (session, pid, started) and the first unused operation number, normally 1. Follow [System](ROUTE_EXIT.md), inspecting each returned frame before the next command

```powershell
$e=$b+@('--boot',$boot,'--pid',$gamePid,'--started',$started,'--start',$N)
python -B -I -X utf8 $x page @e
python -B -I -X utf8 $x question @e --approve-page $p
python -B -I -X utf8 $x exit @e --approve-page $p --approve-question $q --approve-review $review --approve-dialog $dialog
```

Check ACK, original PID and birth, process and guard 0, restored 64, settings, receipts, hashes, crash inventory and lease state. A recovered failed entry is not a pass. Restore Full RU SynthVoiceRu under a fresh protected transaction after the series. Verify all 901 files, fresh pair, preferences, 64 originals, receiver and idle processes before releasing the return lease. No extra launch for the return.
