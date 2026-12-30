# PERF · one matched foreground pair

[NOT-TESTED] live. **A1 = published 0.5.0, B1 = d20, then stop.** Full RU SynthVoiceRu, Steam 1.512.105.0. Use the same main Windows account, installed game and settings. Budget 28–35 minutes including two protected save checks, switches and recovery. The two 111 s flights take about 13 minutes including startup, based on the 371–388 s A5 runs on 27 December. No competing game, recording, voice, build or profiler.

## Prepare once from KUMM PowerShell 7

Start only after verified return to d20 Full RU with both receipt copies, launcher and game closed, guards clear, and at least 120 GiB free plus working space on D and F. Use a new tag. If already holding the correct exclusive lease, verify its remaining time instead of taking it again. The initial $cur is for the protected pair20 receipt. After a language switch replace only $cur with the independently verified digest returned by that transaction. Never trust an unchecked live file. Keep $rb and $hb as the retained d20 target pair.

~~~powershell
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
$tag = 'p60a'
$who = 'kumm-pack15'
$env:KOMP_LOCK_WHO = $who
$env:KOMP_TRIAL = $null
$env:TEMP = $env:TMP = (Resolve-Path .work/tmp).Path
$env:OBLIVION_GAME_DIR = 'D:/Games/Oblivion/Oblivion_Remastered'
$series = "F:/ai_sandbox/KUMM_TEMP/$tag"
$kit = "$series/kit"
$t = 'testcases/tools'
$A = 'F:/ai_sandbox/KUMM_TEMP/stand48_d20_hx4jyc3s/Krinik_Oblivion_Mod_Pack_0_5_0'
$B = (Resolve-Path .work/komp051/d20).Path
$ra = '.work/coord21/back_own1/installation.json'
$rb = '.work/coord47/pair20/installation.json'
$ca = 'b27f6a4bcaabb3b549e92d6960a0ecccfa873ba3272de68b451e9b4aefe04238'
$cb = 'db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb'
$ha = '77f54061a7a879629082ee1b32e9c1e21fca290c9ed74d4b233d1fb96c247781'
$hb = 'ca0c82373de1be77af9b3bf7b1e08bc9d2baaaa00aec7a371087a5f067d7c825'
$cur = $hb
$lock = 'D:/work/ai_sandbox/_tools/machine-lock.mjs'
node $lock take --who $who --what "KOMP_$tag" --minutes 60
python -B -I -X utf8 "$t/komp_settings_backup.py" capture --who $who
python -B -I -X utf8 "$t/komp_settings_backup.py" verify --who $who
New-Item -ItemType Directory -Path $series
Copy-Item .work/owner_settings/OblivionRemastered/*.zip $series
$zip = '.work/perf210/OblivionPerfFix-2.1.0-Benchmark.zip'
if ((Get-FileHash $zip).Hash -ne '878a3cc04915a90b42889c251383961cc3c47d7a8beea03fcb3971b2fc79de20') { throw 'kit changed' }
Expand-Archive -LiteralPath $zip -DestinationPath $kit
Copy-Item .work/perf210/before.ini $series
$deps = (Resolve-Path .work/perffix_bench_2.0.0/third_party).Path
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$kit/tools/Setup-Bench.ps1" -Offline -UE4SSZip "$deps/UE4SS_v4.0.0.zip" -PresentMonExe "$deps/PresentMon-2.6.0-x64.exe"
python -B -X utf8 "$t/komp_perffix_bench.py" patch $kit
python -B -X utf8 tools/komp_showcase.py $kit --prepare
~~~

## Run these blocks for a1 and then b1

Inspect every result. Keep the same PowerShell session and carry the returned $cur forward. The checked restore transaction handles the downgrade and return. Offline validation matched the 861 and 901 destinations, configuration history, game fingerprint, original ownership and changed payload paths. Preserve the two backup folders. Stop on any mismatch.

~~~powershell
$leg = 'a1'   # Change only this line to b1 for the second half.
$id = "$tag$leg"
if ($leg -eq 'a1') {
    $from, $to, $old, $new, $saved, $target = $B, $A, $cb, $ca, $ra, $ha
} elseif ($leg -eq 'b1') {
    $from, $to, $old, $new, $saved, $target = $A, $B, $ca, $cb, $rb, $hb
} else { throw 'one pair only' }
$change = python -B -I -X utf8 "$t/komp_restore.py" $to $saved "$series/back$id" --current-pack $from --current-catalogue $old --target-catalogue $new --current-receipt $cur --target-receipt $target
$change
$cur = ($change | ConvertFrom-Json).receipt
if ($cur -notmatch '^[a-f0-9]{64}$') { throw 'no receipt' }
$pair = New-Item -ItemType Directory -Path "$series/pair$id"
foreach ($file in 'installation.json','installation.copy.json') {
    Copy-Item -LiteralPath "$env:OBLIVION_GAME_DIR/.komp/$file" -Destination $pair.FullName
    if ((Get-FileHash "$pair/$file").Hash -ne $cur) { throw 'receipt mismatch' }
}
python -B -I -X utf8 "$t/komp_settings_backup.py" capture --who $who
python -B -I -X utf8 "$t/komp_settings_backup.py" verify --who $who
~~~

**Flight.** One visible Full client via OBSE64 with the installed Lua mods. Only the now side, same 3840 × 2160, driver, GPU power, profile, no frame generation or override. Rumare, Clear at 18.25. Verify the derived hold ≥30 s after loading, before movement. Require one arrival, no restarts, focus loss or interference warnings. Retain the Full FixedSeed caveat. The wrapper may retry an invalid leg internally. Read only the single kept folder.

~~~powershell
python -B -X utf8 "$t/komp_perffix_bench.py" fly $kit $who full $id --sides now --rounds 1
$run = Get-Content "$series/$id/flights.json" -Raw | ConvertFrom-Json
$kept = @($run.flights | Where-Object kept)
if ($kept.Count -ne 1 -or $run.recipe -ne $new -or $run.hidden -or (Get-Item "$series/$id/changed.txt").Length) { throw 'unmatched run' }
$flight = $kept[0].folder
python -B -X utf8 tools/komp_showcase.py $kit --check "$flight/bench.log"
$scene = (Get-Content "$flight/result.json" -Raw | ConvertFrom-Json).sessions[0].scenes[0]
$scene | Select-Object id,seconds,fps,low1,avgMs,p50Ms,p95Ms,p99Ms,hitches,over50,privateGB,availMinMB,notForegroundPct,otherCoresMax
$busy = @(Import-Csv "$flight/perf-frames.csv" | Where-Object { $_.MsCPUBusy -notin 'NA','' -and [double]$_.CPUStartQPCTimeInMs -ge $scene.m0Ms -and [double]$_.CPUStartQPCTimeInMs -le $scene.m1Ms } | ForEach-Object { [double]$_.MsCPUBusy } | Sort-Object)
if ($scene.notForegroundPct -ne 0 -or !$busy.Count) { throw 'no measured CPU intervals' }
($busy[[int][math]::Floor(($busy.Count-1)/2)] + $busy[[int][math]::Floor($busy.Count/2)]) / 2
python -B -I -X utf8 "$t/komp_settings_backup.py" verify --who $who
~~~

**Save size.** The flight creates no comparable gameplay save. After it closes, use the same named disposable seed through guarded Play. Overlay quicksave.sav must be 375987 bytes, SHA256 93afe9e9d08da08251a8b070c6770948baf346b220000baee7cb860f30b7e433. Verify the backup, actual test slot, position and 32 s hold. Never save an unknown character. No FPS from this desktop.

~~~powershell
$save = "save$id"
$guard = ".work/sliders8/runs/$save"
$env:KOMP_CALM = '1'
python -B -X utf8 .work/pack15/stand.py open $save clean ru
Get-Content ".work/pack15/${save}_guard.log" -Tail 8
Get-Content ".work/pack15/${save}_open.out" -Tail 15
~~~

Request one quicksave. Check the reply and one new nonzero file stable for three seconds. Never repeat an uncertain request.

~~~powershell
$sent = [DateTime]::UtcNow
python -B -X utf8 "$t/komp_hidden.py" --join $who "$series/$save.log" python -B -X utf8 "$t/komp-scene/scene.py" quicksave
Get-Content "$series/$save.log"
Start-Sleep -Seconds 10
Get-ChildItem "$([Environment]::GetFolderPath('MyDocuments'))/My Games/Oblivion Remastered/Saved/SaveGames" -Filter 'quicksave*.sav' | Where-Object LastWriteTimeUtc -gt $sent | Select-Object Name,Length,LastWriteTimeUtc
~~~

Close even if the save check failed. Require exit 0 and verified originals before proceeding. The difference is growth in bytes.

~~~powershell
python -B -X utf8 .work/pack15/stand.py close $save
$env:KOMP_CALM = $null
Get-Content "$guard/exit.txt","$guard/verified.txt"
$written = @(Get-ChildItem "$guard/after/SaveGames" -Filter 'quicksave*.sav' | Where-Object LastWriteTimeUtc -gt $sent)
$written | Select-Object Name,Length,LastWriteTimeUtc
if ($written.Count -ne 1 -or (Get-FileHash $written[0].FullName).Hash -eq (Get-FileHash .work/save276/overlay_clean/quicksave.sav).Hash) { throw 'no unique new save' }
$written[0].Length - 375987
python -B -I -X utf8 "$t/komp_settings_backup.py" verify --who $who
~~~

## Decision

After both closures, from KUMM, use the same series path and the original tag. The reader needs both receipt pairs, the kept flight folders under kit/captures/bench, each changed.txt, the two save request logs and the two private guard folders. An incomplete pair stops before producing the table.

~~~powershell
python -B -I -X utf8 testcases/tools/komp-scene/perf_pair.py $series
~~~

Offline controls: test_perf_pair.py reads the old 12 December stock/fix flight reports, both PresentMon intervals (6357 and 7584 frames) and a closed save archive. The hidden runs test the parser only. Synthetic metadata exercises the current pair checks. No A1/B1 comparison is claimed here.

Compare B1 with A1. Check median MsCPUBusy from the CSV, hitches and over50 separately per Rule 7. Record FPS, 1% low, p50/p95/p99 frame times, end privateGB, minimum available memory and save growth. Proposed investigation thresholds are a loss over 5% in FPS or 1% low, an increase over 5% in p50/p95, private memory up over 5% or 256 MiB, or a save larger by over 5% or 64 KiB. Any CPU median or hitch regression still needs review. A single pair cannot establish repeatability. Do not schedule a second pair automatically.

End on verified B1 with original saves and settings, both matching receipts and no pending recovery. Retain the refreshed B1 receipt pair for later bindings. On interruption inspect recovery before restoring d20 with a fresh backup name. A crash or failed restoration blocks acceptance. Release the lease only after verification.

Basis: house rules 7, 11, 47, 63 and TC_komp060_release. The coord41 world96 check concerns static script records. route_timing.py measures desk delays only. Neither measures frames. The kit, patch anchors and receipt metadata were checked offline.
