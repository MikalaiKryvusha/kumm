# Start the installed game for Nikolai through the Play button of his launcher and leave it to him.
# Nothing is copied and nothing is given back afterwards, his saves and settings stay as he leaves them. Never use komp_run.ps1 for
# this: it puts the old saves back at the exit and his progress would be gone. Windows PowerShell 5.1, ASCII only.
# [TESTED: 2026-12-23, run 6 of testcases/reports/2026-12-23_komp_water_switch.md]
$ErrorActionPreference='Stop'
Set-Location 'D:/work/ai_sandbox/KUMM'
if(Get-Process 'OblivionRemastered-Win64*','KrinikOblivionLauncher*' -ErrorAction SilentlyContinue){throw 'the game or the launcher runs already'}
$links=@(Get-ChildItem -LiteralPath ([Environment]::GetFolderPath('Desktop')) -Filter 'Krinik Oblivion *.lnk')
if($links.Count -ne 1){throw "$($links.Count) launcher shortcuts on the desktop"}
$exe=(New-Object -ComObject WScript.Shell).CreateShortcut($links[0].FullName).TargetPath
Start-Process -FilePath $links[0].FullName -WindowStyle Hidden
Start-Sleep 4
$l=@(Get-Process | Where-Object Path -eq $exe)
if($l.Count -ne 1){throw 'launcher'}
& .work/komp112/player125/play.ps1 -ProcessId $l[0].Id -Hex '418,433,440,430,442,44c'
if($LASTEXITCODE){throw 'Play'}
for($i=0;$i -lt 60;$i++){ $game=Get-Process 'OblivionRemastered-Win64-Shipping' -ErrorAction SilentlyContinue; if($game){break}; Start-Sleep 1 }
if(!$game){throw 'no game'}
"game $($game.Id)"
