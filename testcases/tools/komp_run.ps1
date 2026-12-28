# One guarded run of the installed Krinik Oblivion Mod Pack through the launcher's Play button. [TESTED: 2026-12-22, testcases/reports/2026-12-22_komp042_game.md]
#
#   komp_run.ps1 -Name <run> [-Overlay <folder with .sav files>] [-Without <save name>,<save name>] [-Who kumm-komp042]
#
# Copies saves and settings, starts the game, waits for its exit, then puts every file back and checks the hashes.
# Files the run wrote or changed move to <Out>/<run>/after. They never stay among the owner's saves.
# -Overlay adds or replaces saves for this run only, -Without takes saves away for this run only.
# -Beside <pid> lets a launcher window stay open that was started with KRINIK_LAUNCHER_DRY=1, its buttons do nothing.
# Windows PowerShell 5.1. Run it in the background and drive the game with scene.py. ASCII only.
param(
    [Parameter(Mandatory)][ValidatePattern('^[A-Za-z0-9_]+$')][string]$Name,
    [string]$Overlay,
    [switch]$LegacyCap240,
    [string[]]$Without=@(),
    [string]$Who='kumm-komp042',
    [int[]]$Beside=@(),
    [string]$Out='D:/work/ai_sandbox/KUMM/.work/komp042/_work/runs'
)
$ErrorActionPreference='Stop'
if(Test-Path -LiteralPath 'D:/Games/Oblivion/Oblivion_Remastered/.komp/restore.pending.json'){throw 'Unresolved restore. Inspect it before starting a game.'}
Set-Location 'D:/work/ai_sandbox/KUMM'
$t="$Out/$Name"
if(Test-Path $t){throw 'This run name is taken'}
$saved=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games/Oblivion Remastered/Saved'
$lock=(node D:/work/ai_sandbox/_tools/machine-lock.mjs status) -join ' '
if($lock -notmatch "^BUSY $([regex]::Escape($Who))\b"){throw "take the machine lock as $Who first: $lock"}
. .work/komp_research/quest_actions/tools/BenchBridge.ps1
if((Get-GameBusyReason) -or (Test-Path "$script:BenchRun/game.lock") -or (Test-Path "$script:BenchRun/save-guard/pending.json") -or
   (Get-Process 'Oblivion*','CrashReportClient*','KrinikOblivionLauncher*' -ErrorAction SilentlyContinue | Where-Object {$Beside -notcontains $_.Id})){throw 'busy'}
# The shortcut carries the number of the launcher, so it is found by its name without the number. One has to lie there, not two.
# KOMP_LAUNCHER names another launcher in the folder of the game: a pack with instructions of its own (0.5.0, -notimeout) wants the launcher it was installed with.
if($env:KOMP_LAUNCHER){$link=$exe=(Resolve-Path -LiteralPath $env:KOMP_LAUNCHER).Path}
else{
    $links=@(Get-ChildItem -LiteralPath ([Environment]::GetFolderPath('Desktop')) -Filter 'Krinik Oblivion *.lnk')
    if($links.Count -ne 1){throw "$($links.Count) launcher shortcuts on the desktop"}
    $link=$links[0].FullName
    $exe=(New-Object -ComObject WScript.Shell).CreateShortcut($link).TargetPath
}
if($exe -notmatch '^D:\\Games\\Oblivion\\Oblivion_Remastered\\KrinikOblivionLauncher_\d+\.\d+\.\d+\.exe$' -or !(Test-Path -LiteralPath $exe)){throw $exe}
if($Overlay -and !(Get-ChildItem -LiteralPath $Overlay -File -Filter *.sav)){throw 'empty overlay'}
$b="$t/backup"
New-Item -ItemType Directory -Path $b | Out-Null
$leaves='SaveGames','Config/Windows'
$armed=$false
Lock-Game "KOMP_$Name"
try {
    $list=@(foreach($leaf in $leaves){
        foreach($f in Get-ChildItem "$saved/$leaf" -File -Recurse){
            $n=$f.FullName.Substring($saved.Length+1)
            New-Item -ItemType Directory -Force -Path (Split-Path "$b/$n") | Out-Null
            Copy-Item -LiteralPath $f.FullName -Destination "$b/$n"
            $h=(Get-FileHash -LiteralPath $f.FullName).Hash
            if($h -ne (Get-FileHash -LiteralPath "$b/$n").Hash){throw $n}
            [pscustomobject]@{name=$n;hash=$h}
        }
    })
    $list | ConvertTo-Json | Set-Content "$t/hashes.json" -Encoding UTF8
    "backed up $($list.Count)"
    if($list.Count -lt 50){throw 'incomplete'}
    $armed=$true
    if($LegacyCap240){
        # G16: the native game also reads its INI, independently of Save_Settings.sav.
        $relative='Config/Windows/GameUserSettings.ini'
        $file=Join-Path $saved $relative
        if(!(Test-Path -LiteralPath "$b/$relative") -or !(Test-Path -LiteralPath "$Overlay/Save_Settings.sav")){throw 'G16 needs both files'}
        $content=[IO.File]::ReadAllText($file)
        if([regex]::Matches($content,'(?m)^FrameRateLimit=[0-9.]+(?=\r?$)').Count -ne 1){throw 'unknown FPS setting'}
        [IO.File]::WriteAllText($file,($content -replace '(?m)^FrameRateLimit=[0-9.]+(?=\r?$)','FrameRateLimit=240.000000'))
    }
    foreach($n in $Without){Remove-Item -LiteralPath "$saved/SaveGames/$n"}
    if($Overlay){foreach($f in Get-ChildItem -LiteralPath $Overlay -File -Filter *.sav){Copy-Item -LiteralPath $f.FullName -Destination "$saved/SaveGames/$($f.Name)" -Force}}
    Start-Process -FilePath $link -WindowStyle Hidden
    Start-Sleep 4
    $l=@(Get-Process | Where-Object Path -eq $exe)
    if($l.Count -ne 1){throw 'launcher'}
    # Guide and Feedback may appear before Play while the launcher reads the installation.
    # Only exit 3 guarantees that no click was sent. Never resend a successful click.
    $until=[Diagnostics.Stopwatch]::StartNew()
    do {
        if($l[0].HasExited){throw 'Launcher exited before Play'}
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File .work/komp112/player125/play.ps1 -ProcessId $l[0].Id -Hex '418,433,440,430,442,44c'
        $result=$LASTEXITCODE
        if($result -eq 0){break}
        if($result -ne 3){throw "Play failed with exit $result"}
        if($until.Elapsed.TotalSeconds -ge 45){throw 'Play did not appear within 45 seconds'}
        Start-Sleep -Milliseconds 500
    } while($true)
    "Play acknowledged after $($until.ElapsedMilliseconds) ms"
    for($i=0;$i -lt 60;$i++){ $game=Get-Process 'OblivionRemastered-Win64-Shipping' -ErrorAction SilentlyContinue; if($game){break}; Start-Sleep 1 }
    if(!$game){throw 'no game'}
    $game.Id | Set-Content "$t/game.txt" -Encoding ascii
    "game $($game.Id)"
    $null=$game.Handle; $game.WaitForExit()
    "exit $($game.ExitCode)" | Tee-Object "$t/exit.txt"
} finally {
    Unlock-Game
    if($armed -and !(Get-Process 'OblivionRemastered-Win64-Shipping' -ErrorAction SilentlyContinue)){
        function Keep([string]$n){New-Item -ItemType Directory -Force -Path (Split-Path "$t/after/$n") | Out-Null; Copy-Item -LiteralPath "$saved/$n" -Destination "$t/after/$n"}
        $known=@{}; foreach($row in $list){$known[$row.name]=$true}
        foreach($leaf in $leaves){
            foreach($f in Get-ChildItem "$saved/$leaf" -File -Recurse){
                $n=$f.FullName.Substring($saved.Length+1)
                if(!$known[$n]){Keep $n; Remove-Item -LiteralPath $f.FullName; "moved $n"}
            }
        }
        foreach($row in $list){
            $n=$row.name
            if((Get-FileHash -LiteralPath "$b/$n").Hash -ne $row.hash){throw "backup mismatch $n"}
            $now=if(Test-Path -LiteralPath "$saved/$n"){(Get-FileHash -LiteralPath "$saved/$n").Hash}
            if($now -ne $row.hash){
                if($now){Keep $n}
                Copy-Item -LiteralPath "$b/$n" -Destination "$saved/$n" -Force
                if((Get-FileHash -LiteralPath "$saved/$n").Hash -ne $row.hash){throw $n}
                "restored $n"
            }
        }
        "verified $($list.Count)" | Tee-Object "$t/verified.txt"
        $logs="$t/logs"; New-Item -ItemType Directory -Path $logs | Out-Null
        foreach($f in 'ue4ss/UE4SS.log','MSPR/logs/MSPR.log'){
            $p="D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/$f"
            if(Test-Path $p){Copy-Item -LiteralPath $p -Destination $logs}
        }
    }
}
