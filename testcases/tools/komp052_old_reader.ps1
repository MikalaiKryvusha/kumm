# Does a published launcher still read a pack of today? Case L11 of plans/launcher052_disk_space.md. Reads files only, opens no window.
# powershell.exe -NoProfile -ExecutionPolicy Bypass -File komp052_old_reader.ps1 -Launcher <exe> -Pack <pack folder> -List <cumulative.json>
param([Parameter(Mandatory)][string]$Launcher, [Parameter(Mandatory)][string]$Pack, [Parameter(Mandatory)][string]$List)
$ErrorActionPreference = 'Stop'
$env:KRINIK_LAUNCHER_DRY = '1'
$env:KRINIK_LAUNCHER_STATE_DIR = $env:TEMP
$app = [Reflection.Assembly]::LoadFile((Resolve-Path $Launcher).Path)
$flags = [Reflection.BindingFlags]'Public,NonPublic,Static,Instance'
function Get-Type2([string]$Name) { $app.GetType($Name, $true) }
(Get-Type2 'Ui').GetMethod('Init', $flags).Invoke($null, @()) | Out-Null
$planner = (Get-Type2 'KompPlanner').GetMethod('Load', $flags).Invoke($null, @((Resolve-Path $Pack).Path))
$profiles = $planner.GetType().GetProperty('Profiles', $flags).GetValue($planner)
$text = [IO.File]::ReadAllText((Resolve-Path $List).Path, [Text.Encoding]::UTF8)
$manifest = (Get-Type2 'Delta').GetMethod('Parse', $flags).Invoke($null, @($text))
$manifest.GetType().GetMethod('CheckRecipe', $flags).Invoke($manifest, @($planner)) | Out-Null
$files = $manifest.GetType().GetField('Files', $flags).GetValue($manifest)
$release = $planner.GetType().GetProperty('Release', $flags).GetValue($planner)
if ($profiles.Count -ne 8 -or $files.Count -lt 100) { throw "variants $($profiles.Count), files $($files.Count)" }
"PASS $($app.GetName().Version) reads $release`: $($profiles.Count) variants, $($files.Count) files in the list, operations agree"
