# Bug 199: guarded start of the owner's Full RU through the desktop launcher's Play, with a fresh save backup.
# The remote's actions.lua must already be assembled with the probes (assemble.py). Waits for the game to exit, so run it
# in the background: the bench lock is held while the game runs. Pattern: .work/komp112/water272/photo-start.ps1.
param([string]$Backup = 'backup2')
$ErrorActionPreference = 'Stop'
Set-Location 'D:\work\ai_sandbox\KUMM'
$t = '.work/komp-editor'; New-Item -ItemType Directory -Force $t | Out-Null
$g = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games/Oblivion Remastered/Saved'
# The machine is shared with KAGO: the game runs only under the machine lock (HOUSE_RULES, critical routes); exit 3 = taken by another.
if (Get-Process 'Oblivion*', 'CrashReportClient*' -ErrorAction SilentlyContinue) { throw 'a game or a crash window is already open' }
& node D:/work/ai_sandbox/_tools/machine-lock.mjs take --who kumm --what 'KOMP character editor run' --minutes 60
if ($LASTEXITCODE) { throw "machine lock not taken (exit $LASTEXITCODE)" }
try {
    $b = "$t/$Backup"
    if (Test-Path $b) { throw "$Backup already exists" }
    New-Item -ItemType Directory -Path $b | Out-Null
    $list = foreach ($leaf in 'SaveGames', 'Config/Windows') {
        foreach ($f in Get-ChildItem "$g/$leaf" -File -Recurse) {
            $n = $f.FullName.Substring($g.Length + 1)
            New-Item -ItemType Directory -Force -Path (Split-Path "$b/$n") | Out-Null
            Copy-Item -LiteralPath $f.FullName -Destination "$b/$n"
            $h = (Get-FileHash -LiteralPath $f.FullName).Hash
            if ($h -ne (Get-FileHash -LiteralPath "$b/$n").Hash) { throw $n }
            [pscustomobject]@{ name = $n; hash = $h }
        }
    }
    $list | ConvertTo-Json | Set-Content "$t/$Backup.hashes.json" -Encoding UTF8
    "backed up $($list.Count)"
    if ($list.Count -lt 58) { throw 'incomplete' }
    $lnk = Join-Path ([Environment]::GetFolderPath('Desktop')) 'Krinik Oblivion 0.4.0.lnk'
    $exe = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk).TargetPath
    if ($exe -ne 'D:\Games\Oblivion\Oblivion_Remastered\KrinikOblivionLauncher_0.4.0.exe') { throw $exe }
    Start-Process -FilePath $lnk -WindowStyle Hidden
    # 2026-12-20 01:46: a fixed 3 s wait missed a slow launcher start (no launcher process yet, no game); wait up to 20 s.
    for ($i = 0; $i -lt 40; $i++) { $l = Get-Process | Where-Object Path -eq $exe; if (@($l).Count -eq 1) { break }; Start-Sleep -Milliseconds 500 }
    if (@($l).Count -ne 1) { throw "launcher not found in 20 s ($(@($l).Count) processes)" }
    Start-Sleep 2
    & "$PSScriptRoot/play.ps1" -ProcessId $l.Id -Hex '418,433,440,430,442,44c'
    if ($LASTEXITCODE) { throw 'Play' }
    for ($i = 0; $i -lt 60; $i++) { $game = Get-Process 'OblivionRemastered-Win64-Shipping' -ErrorAction SilentlyContinue; if ($game) { break }; Start-Sleep 1 }
    if (!$game) { throw 'no game' }
    $game.Id | Set-Content "$t/game.txt" -Encoding ascii
    "game $($game.Id) at $(Get-Date -Format 'HH:mm:ss')"
    $null = $game.Handle; $game.WaitForExit()
    "exit $($game.ExitCode) at $(Get-Date -Format 'HH:mm:ss')" | Tee-Object "$t/exit.txt"
} finally { & node D:/work/ai_sandbox/_tools/machine-lock.mjs release --who kumm | Out-Null }
