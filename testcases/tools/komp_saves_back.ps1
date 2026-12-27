# Puts the saves and settings of the owner back when a guarded run could not do it itself: the computer went down in the middle, 27 December 2026 14:41.
#
#   komp_saves_back.ps1 -Run <folder of the run with backup and hashes.json> [-Apply]
#
# Without -Apply it only says what it would do. The rules are those of the end of komp_run.ps1: what the run has written or changed goes to <run>/after, every file of
# the backup comes back, every hash is compared. The game has to be closed. A file newer than the run is refused: somebody has played since. ASCII only.
param([Parameter(Mandatory)][string]$Run, [switch]$Apply)
$ErrorActionPreference='Stop'
$t=(Resolve-Path $Run).Path
$saved=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games\Oblivion Remastered\Saved'
if(Get-Process 'Oblivion*' -ErrorAction SilentlyContinue){throw 'The game is running'}
if(Test-Path "$t/verified.txt"){"this run has put everything back already: $(Get-Content "$t/verified.txt")";exit 0}
$list=Get-Content -Raw -Encoding UTF8 "$t/hashes.json" | ConvertFrom-Json
if($list.Count -lt 50){throw 'incomplete backup'}
foreach($row in $list){ if((Get-FileHash -LiteralPath "$t/backup/$($row.name)").Hash -ne $row.hash){throw "backup mismatch $($row.name)"} }
"backup of $($list.Count) files is whole"
$known=@{}; foreach($row in $list){$known[$row.name]=$true}
$boot=(Get-CimInstance Win32_OperatingSystem).LastBootUpTime
$there=@(foreach($leaf in 'SaveGames','Config/Windows'){ Get-ChildItem "$saved/$leaf" -File -Recurse })
$late=@($there | Where-Object {$_.LastWriteTime -gt $boot -and $boot -gt (Get-Item "$t/hashes.json").LastWriteTime})
if($late){throw "written after the restart of the computer, look first: $($late.Name -join ', ')"}
function Keep([string]$n){New-Item -ItemType Directory -Force -Path (Split-Path "$t/after/$n") | Out-Null; Copy-Item -LiteralPath "$saved/$n" -Destination "$t/after/$n" -Force}
foreach($f in $there){
    $n=$f.FullName.Substring($saved.Length+1)
    if(!$known[$n]){ "away: $n"; if($Apply){Keep $n; Remove-Item -LiteralPath $f.FullName} }
}
foreach($row in $list){
    $n=$row.name
    $now=if(Test-Path -LiteralPath "$saved/$n"){(Get-FileHash -LiteralPath "$saved/$n").Hash}
    if($now -eq $row.hash){continue}
    "back: $n"
    if($Apply){
        if($now){Keep $n}
        Copy-Item -LiteralPath "$t/backup/$n" -Destination "$saved/$n" -Force
        if((Get-FileHash -LiteralPath "$saved/$n").Hash -ne $row.hash){throw "not the file of the backup: $n"}
    }
}
if($Apply){"verified $($list.Count)" | Tee-Object "$t/verified.txt"}else{'nothing was changed, -Apply does it'}
