# Two living windows of launcher 0.5.4 for the owner: petals, then leaves in front, both right before a storm, buttons without effect.
$exe='D:/work/ai_sandbox/KUMM/.work/launcher054/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.5.4.exe'
foreach($w in @(@('petals','2027-04-20;5;storm'),@('leaves','2026-10-20;5;storm'))){
  $env:KRINIK_LAUNCHER_DRY='1'
  $env:KRINIK_LAUNCHER_STATE_DIR="D:/work/ai_sandbox/KUMM/.work/tmp/st_$($w[0])"
  $env:KRINIK_LAUNCHER_SNOW=$w[1]
  $p=Start-Process -FilePath $exe -PassThru
  Start-Sleep 4
  $p.Refresh()
  "$($w[0]) $($p.Id) $($p.MainWindowTitle) responding $($p.Responding) exited $($p.HasExited)"
}
