# Bug 199: 60 fps header video while one physical key is pressed N times (1.5 s apart). Usage: keyvideo.ps1 -Key Q -Presses 5 -Out <dir>
param([string]$Key = 'E', [int]$Presses = 5, [string]$Out)
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$code = @{ E = 0x45; Q = 0x51 }[$Key]
$ffArgs = @('-y', '-f', 'gdigrab', '-framerate', '60', '-offset_x', '0', '-offset_y', '0', '-video_size', '3840x180', '-draw_mouse', '0', '-t', '10', '-i', 'desktop', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '12', "$Out\k.mp4")
$ff = Start-Process -FilePath ffmpeg -ArgumentList $ffArgs -PassThru -WindowStyle Hidden -RedirectStandardError "$Out\ffmpeg.log"
$t0 = Get-Date
Start-Sleep -Milliseconds 1500
for ($i = 0; $i -lt $Presses; $i++) {
    & D:\work\ai_sandbox\ConanExiles\_config\input.ps1 -Key $code -RequireWindow 'OblivionRemastered-Win64-Shipping' | Out-Null
    "$Key $i at {0:N2} s" -f ((Get-Date) - $t0).TotalSeconds
    Start-Sleep -Milliseconds 1500
}
$ff.WaitForExit()
"recorded"
