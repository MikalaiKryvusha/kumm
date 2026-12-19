# Bug 199: press a key sequence in the editor (physical keys to the game window), after each step read the header state through
# the remote (kcsheader) and stack a header crop into one sheet. Usage: steps.ps1 -Keys E,E,Q -Name run19a
param([string[]]$Keys, [string]$Name = 'steps')
$o = 'D:\work\ai_sandbox\KUMM\.work\komp-editor'; New-Item -ItemType Directory -Force $o | Out-Null
# powershell -File passes "E,E,Q" as one string, not an array.
$Keys = @(($Keys -join ',') -split ',' | Where-Object { $_ })
$codes = @{ E = 0x45; Q = 0x51 }
Add-Type -AssemblyName System.Drawing
$sheet = New-Object System.Drawing.Bitmap 1600, (70 * $Keys.Count)
$g = [System.Drawing.Graphics]::FromImage($sheet)
$y = 0
foreach ($k in $Keys) {
    & D:\work\ai_sandbox\ConanExiles\_config\input.ps1 -Key $codes[$k] -RequireWindow 'OblivionRemastered-Win64-Shipping' | Out-Null
    Start-Sleep -Milliseconds 1200
    $state = & python -B -I -X utf8 "$PSScriptRoot\call.py" kcsheader 2>&1 | Select-Object -Last 1
    "$k -> $($state -replace ' \| [0-5]:\[\]', '')"
    & D:\work\ai_sandbox\ConanExiles\_config\capture-window.ps1 -Process 'OblivionRemastered-Win64-Shipping' -Width 1600 -Out "$o\step.jpg" 2>&1 | Out-Null
    $i = [System.Drawing.Image]::FromFile("$o\step.jpg")
    $g.DrawImage($i, (New-Object System.Drawing.Rectangle 0, $y, 1600, 70), (New-Object System.Drawing.Rectangle 0, 0, 1600, 70), [System.Drawing.GraphicsUnit]::Pixel)
    $i.Dispose()
    $y += 70
}
$g.Dispose()
$sheet.Save("$o\$Name.jpg", [System.Drawing.Imaging.ImageFormat]::Jpeg)
"sheet $o\$Name.jpg"
