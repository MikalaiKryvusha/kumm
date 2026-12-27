# Restore saves and settings after an interrupted komp_run.ps1. See TC_quality_m_051.md.
# Dry run by default. A reboot or a missing exit receipt cannot establish when play stopped.
# Keep each displaced version under its own after directory before removing or replacing it.
param([Parameter(Mandatory)][string]$Run, [switch]$Apply)
$ErrorActionPreference='Stop'
$t=(Resolve-Path -LiteralPath $Run).Path
$saved=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'My Games\Oblivion Remastered\Saved'
function Assert-GameClosed {
    if(Get-Process 'Oblivion*' -ErrorAction SilentlyContinue){throw 'The game is running'}
}
Assert-GameClosed
if(Test-Path -LiteralPath "$t/verified.txt"){"this run has put everything back already: $(Get-Content -LiteralPath "$t/verified.txt")";exit 0}
$manifest=Get-Item -LiteralPath "$t/hashes.json"
$list=Get-Content -LiteralPath $manifest.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
if($list.Count -lt 50){throw 'incomplete backup'}
$known=@{}
foreach($row in $list){
    $n=$row.name
    if($n -notmatch '^(SaveGames|Config\\Windows)\\[^\\]+' -or $n -match '(^|\\)\.{1,2}(\\|$)|[:/]' -or $known.ContainsKey($n)){
        throw "unexpected backup entry: $n"
    }
    if((Get-FileHash -LiteralPath "$t/backup/$n").Hash -ne $row.hash){throw "backup mismatch $n"}
    $known[$n]=$row.hash
}
"backup of $($list.Count) files is whole"
$boundary=$null
if(Test-Path -LiteralPath "$t/exit.txt" -PathType Leaf){
    $exitFile=Get-Item -LiteralPath "$t/exit.txt"
    if($exitFile.LastWriteTimeUtc -ge $manifest.LastWriteTimeUtc -and
       $exitFile.LastWriteTimeUtc -le (Get-Date).ToUniversalTime() -and
       (Get-Content -LiteralPath $exitFile.FullName -Raw) -match '^exit -?\d+\s*$'){
        $boundary=$exitFile.LastWriteTimeUtc
    }
}
function Get-CurrentHash([string]$Name){
    if(Test-Path -LiteralPath "$saved/$Name"){return (Get-FileHash -LiteralPath "$saved/$Name").Hash}
}
# Inspect the whole plan before changing anything, even when the first file looks safe.
$changes=@{}
$uncertain=@()
foreach($leaf in 'SaveGames','Config/Windows'){
    foreach($file in Get-ChildItem -LiteralPath "$saved/$leaf" -File -Recurse){
        $n=$file.FullName.Substring($saved.Length+1)
        $now=Get-CurrentHash $n
        if($known[$n] -eq $now){continue}
        $changes[$n]=$now
        if(!$boundary -or $file.LastWriteTimeUtc -gt $boundary -or $file.CreationTimeUtc -gt $boundary){
            $uncertain+=$n
        }
    }
}
foreach($n in $known.Keys){
    if(!(Test-Path -LiteralPath "$saved/$n")){
        $changes[$n]=$null
        if(!$boundary){$uncertain+=$n}
    }
}
if($uncertain.Count){
    foreach($n in $uncertain){"uncertain: $n"}
    throw 'Missing exit evidence or newer player files. Nothing changed. Inspect the named paths first.'
}
foreach($n in $changes.Keys){
    if($known.ContainsKey($n)){"back: $n"}else{"away: $n"}
}
if(!$Apply){'nothing was changed, -Apply does it';exit 0}
Assert-GameClosed
$after=Join-Path "$t/after" (New-Guid)
foreach($n in $changes.Keys){
    if(!$changes[$n]){continue}
    $copy=Join-Path $after $n
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $copy) | Out-Null
    if(Test-Path -LiteralPath $copy){throw "already preserved: $copy"}
    Copy-Item -LiteralPath "$saved/$n" -Destination $copy
    if((Get-FileHash -LiteralPath $copy).Hash -ne $changes[$n]){throw "copy changed: $n"}
    "kept: $copy"
}
Assert-GameClosed
foreach($n in $changes.Keys){
    if((Get-CurrentHash $n) -ne $changes[$n]){throw "changed during recovery: $n"}
    if($known.ContainsKey($n)){
        $target=Join-Path $saved $n
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $target) | Out-Null
        Copy-Item -LiteralPath "$t/backup/$n" -Destination $target -Force
    }else{
        Remove-Item -LiteralPath "$saved/$n"
    }
}
foreach($n in $known.Keys){
    if((Get-CurrentHash $n) -ne $known[$n]){throw "not the file of the backup: $n"}
}
"verified $($list.Count)" | Tee-Object "$t/verified.txt"
