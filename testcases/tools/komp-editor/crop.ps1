# Bug 199: stack header crops of several calls into one sheet. Each argument is "action|arg" for call.py, or "key:E".
# Usage: crop.ps1 -Name sel -Steps "key:E","kcssel|4 Unselect"
param([string]$Name, [string[]]$Steps)
$o = 'D:\work\ai_sandbox\KUMM\.work\komp-editor'; New-Item -ItemType Directory -Force $o | Out-Null
$Steps = @(($Steps -join ';') -split ';' | Where-Object { $_ })
Add-Type -AssemblyName System.Drawing
$sheet = New-Object System.Drawing.Bitmap 1600, (70 * $Steps.Count)
$g = [System.Drawing.Graphics]::FromImage($sheet)
$y = 0
foreach ($s in $Steps) {
    if ($s -like 'key:*') {
        $code = @{ E = 0x45; Q = 0x51 }[$s.Substring(4)]
        & D:\work\ai_sandbox\ConanExiles\_config\input.ps1 -Key $code -RequireWindow 'OblivionRemastered-Win64-Shipping' | Out-Null
        $r = 'key'
    } else {
        $a, $arg = $s -split '\|', 2
        $r = & python -B -I -X utf8 "$PSScriptRoot\call.py" $a $arg 2>&1 | Select-Object -Last 1
    }
    Start-Sleep -Milliseconds 1000
    $state = & python -B -I -X utf8 "$PSScriptRoot\call.py" kcsheader 2>&1 | Select-Object -Last 1
    "$s -> $r -> $($state -replace ' \| [0-5]:\[\]', '')"
    & D:\work\ai_sandbox\ConanExiles\_config\capture-window.ps1 -Process 'OblivionRemastered-Win64-Shipping' -Width 1600 -Out "$o\step.jpg" 2>&1 | Out-Null
    $i = [System.Drawing.Image]::FromFile("$o\step.jpg")
    $g.DrawImage($i, (New-Object System.Drawing.Rectangle 0, $y, 1600, 70), (New-Object System.Drawing.Rectangle 0, 0, 1600, 70), [System.Drawing.GraphicsUnit]::Pixel)
    $i.Dispose()
    $y += 70
}
$g.Dispose()
$sheet.Save("$o\$Name.jpg", [System.Drawing.Imaging.ImageFormat]::Jpeg)
"sheet $o\$Name.jpg"
