# Run 51 (plan 139, 0.4.1 spell light): one cast per mode from the same view, a burst of window frames after the cast key, for the
# stock-vs-proposed comparison (case S3 of testcases/TC_komp_spell_light.md). The game's own window buffer (PrintWindow) is captured,
# so the desktop HDR stays as it is. Usage: spell_frames.ps1 -Modes stock,proposed -Frames 8 -Name s3
# ASCII only (Windows PowerShell 5.1 reads a BOM-less script as ANSI). [NOT-TESTED]
param([string[]]$Modes = @('stock', 'proposed'), [int]$Frames = 8, [string]$Name = 'spell', [int]$Width = 1600)
$ErrorActionPreference = 'Stop'
$o = 'D:\work\ai_sandbox\KUMM\.work\komp-editor\spell51'
New-Item -ItemType Directory -Force $o | Out-Null
$Modes = @(($Modes -join ',') -split ',' | Where-Object { $_ })
$call = "$PSScriptRoot\call.py"
foreach ($m in $Modes) {
    $r = & python -B -I -X utf8 $call kcsspell $m 2>&1 | Select-Object -Last 1
    if ($r -notmatch '^OK') { throw "kcsspell $m -> $r" }
    Start-Sleep -Milliseconds 400
    $t0 = Get-Date
    & D:\work\ai_sandbox\ConanExiles\_config\input.ps1 -Key 0x51 -RequireWindow 'OblivionRemastered-Win64-Shipping' | Out-Null
    for ($i = 0; $i -lt $Frames; $i++) {
        $ms = [int]((Get-Date) - $t0).TotalMilliseconds
        $f = '{0}\{1}_{2}_{3:D2}_{4:D4}ms.jpg' -f $o, $Name, $m, $i, $ms
        & D:\work\ai_sandbox\ConanExiles\_config\capture-window.ps1 -Process 'OblivionRemastered-Win64-Shipping' -Width $Width -Out $f 2>&1 | Out-Null
        "$m frame $i at $ms ms"
    }
    Start-Sleep -Milliseconds 2500
}
