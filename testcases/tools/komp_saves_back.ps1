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
# An existing receipt is a request to check, never permission to replay recovery.
$receipt=Test-Path -LiteralPath "$t/verified.txt"
$manifest=Get-Item -LiteralPath "$t/hashes.json"
$manifestHash=(Get-FileHash -LiteralPath $manifest.FullName).Hash
$list=Get-Content -LiteralPath $manifest.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
# A single JSON object may have its own Count property.
if($list -isnot [array] -or $list.Length -lt 50){throw 'incomplete backup'}
# Match the guard's two file trees. Hidden entries are still files.
# Reject redirected directories before descent. Empty directories are not records.
function Get-GuardedFiles([string]$Root){
    function Walk-GuardedFolder([string]$Folder){
        foreach($item in Get-ChildItem -LiteralPath $Folder -Force -ErrorAction Stop){
            if($item.LinkType -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)){throw "redirected entry: $($item.Name)"}
            if($item.PSIsContainer){Walk-GuardedFolder $item.FullName}else{$item}
        }
    }
    foreach($part in '','SaveGames','Config','Config\Windows'){
        $path=if($part){Join-Path $Root $part}else{$Root}
        if(!(Test-Path -LiteralPath $path)){continue}
        $dir=Get-Item -LiteralPath $path -Force
        if(!$dir.PSIsContainer -or ($dir.Attributes -band [IO.FileAttributes]::ReparsePoint) -or
           (!$part -and ($dir.Attributes -band [IO.FileAttributes]::Hidden))){
            throw "invalid guarded directory: $part"
        }
        if($part -in 'SaveGames','Config\Windows'){Walk-GuardedFolder $dir.FullName}
    }
}
function Assert-ExactFiles([string]$Root){
    $base=(Get-Item -LiteralPath $Root -Force).FullName
    $seen=@{}
    foreach($item in Get-GuardedFiles $base){
        $key=$item.FullName.Substring($base.Length+1)
        if(!$known.ContainsKey($key) -or $seen.ContainsKey($key)){throw "unexpected file: $key"}
        if((Get-FileHash -LiteralPath $item.FullName).Hash -ne $known[$key]){throw "backup mismatch $key"}
        $seen[$key]=$true
    }
    if($seen.Count -ne $list.Length){throw 'incomplete file set'}
}
$known=@{}
foreach($row in $list){
    $n=$row.name
    if($row -isnot [pscustomobject] -or $n -isnot [string] -or $n -notmatch '^(SaveGames|Config\\Windows)\\[^\\]+' -or $n -match '(^|\\)\.{1,2}(\\|$)|[:/]' -or $known.ContainsKey($n)){
        throw "unexpected backup entry: $n"
    }
    if($row.hash -isnot [string] -or $row.hash -notmatch '\A[a-fA-F0-9]{64}\z'){throw "invalid digest $n"}
    $known[$n]=$row.hash
}
if($known.Count -ne $list.Length){throw 'incomplete index'}
Assert-ExactFiles "$t/backup"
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
# [TESTED: 2026-12-28 · disposable R4 roots, testcases/reports/2026-12-28_coord33.md]
# A missing leaf cannot report a hidden ancestor. Check each
# existing component of both paths before preservation and before replacement.
function Assert-RecoveryPath([string]$Root,[string]$Name){
    $path=$Root
    $parts=$Name.Split('\')
    for($i=0; $i -lt $parts.Length; $i++){
        $path=Join-Path $path $parts[$i]
        if(!(Test-Path -LiteralPath $path)){return}
        $item=Get-Item -LiteralPath $path -Force
        $parent=$i -lt ($parts.Length-1)
        if($item.LinkType -or $item.PSIsContainer -ne $parent -or
           ($item.Attributes -band ([IO.FileAttributes]::Hidden -bor [IO.FileAttributes]::ReparsePoint))){
            throw "unsafe recovery path: $path"
        }
    }
}
function Assert-RecoveryPlan {
    if((Get-FileHash -LiteralPath $manifest.FullName).Hash -ne $manifestHash -or
       (Test-Path -LiteralPath "$t/verified.txt")){throw 'recovery evidence changed'}
    if($boundary){
        $end=Get-Item -LiteralPath "$t/exit.txt"
        if($end.LastWriteTimeUtc -ne $boundary -or (Get-FileHash -LiteralPath $end.FullName).Hash -ne $exitHash){
            throw 'exit evidence changed'
        }
    }
    foreach($n in $changes.Keys){
        Assert-CurrentFile $n
        if($known.ContainsKey($n)){Assert-RecoveryPath "$t/backup" $n}
    }
}
function Assert-CurrentFile([string]$Name){
    Assert-RecoveryPath $saved $Name
    if((Get-CurrentHash $Name) -ne $changes[$Name]){throw "changed during recovery: $Name"}
    if($changes[$Name]){
        $file=Get-Item -LiteralPath "$saved/$Name" -Force
        if($file.LastWriteTimeUtc -ne $times[$Name][0] -or $file.CreationTimeUtc -ne $times[$Name][1]){
            throw "newer file during recovery: $Name"
        }
    }
}
# Inspect the whole plan before changing anything, even when the first file looks safe.
$changes=@{}
$times=@{}
if($boundary){$exitHash=(Get-FileHash -LiteralPath "$t/exit.txt").Hash}
$uncertain=@()
foreach($file in Get-GuardedFiles $saved){
    $n=$file.FullName.Substring($saved.Length+1)
    $now=Get-CurrentHash $n
    if($known[$n] -eq $now){continue}
    $changes[$n]=$now
    $times[$n]=@($file.LastWriteTimeUtc,$file.CreationTimeUtc)
    if(!$boundary -or
       $file.LastWriteTimeUtc -gt $boundary -or $file.CreationTimeUtc -gt $boundary){
        $uncertain+=$n
    }
}
foreach($n in $known.Keys){
    if(!(Test-Path -LiteralPath "$saved/$n" -PathType Leaf)){
        $changes[$n]=$null
        if(!$boundary){$uncertain+=$n}
    }
}
if($receipt){
    Assert-GameClosed
    $mark=Get-Content -LiteralPath "$t/verified.txt" -Raw
    if(!$mark -or $mark -cnotmatch ("\Averified "+$list.Count+"( by komp_saves_back\.py)?(\r?\n)?\z")){
        throw 'Invalid recovery receipt. Nothing changed.'
    }
    if($changes.Count){
        throw 'Existing receipt no longer describes the saved files. Nothing changed.'
    }
    Assert-ExactFiles "$t/backup"
    Assert-ExactFiles $saved
    "verified $($list.Count) by repeat comparison"
    exit 0
}
if($uncertain.Count){
    foreach($n in $uncertain){"uncertain: $n"}
    throw 'Missing exit evidence or newer player files. Nothing changed. Inspect the named paths first.'
}
Assert-RecoveryPlan
foreach($n in $changes.Keys){
    if($known.ContainsKey($n)){"back: $n"}else{"away: $n"}
}
if(!$Apply){'nothing was changed, -Apply does it';exit 0}
Assert-GameClosed
Assert-ExactFiles "$t/backup"
if((Test-Path -LiteralPath "$t/after") -and (Get-Item -LiteralPath "$t/after" -Force).LinkType){
    throw 'redirected preservation folder'
}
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
Assert-RecoveryPlan
Assert-ExactFiles "$t/backup"
foreach($n in $changes.Keys){
    Assert-CurrentFile $n
    if($changes[$n] -and (Get-FileHash -LiteralPath "$after/$n").Hash -ne $changes[$n]){
        throw "lost preserved file: $n"
    }
    if($known.ContainsKey($n)){
        Assert-RecoveryPath "$t/backup" $n
        $target=Join-Path $saved $n
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $target) | Out-Null
        # Publish only verified bytes, on the same volume. Never truncate a live file.
        $stage=Join-Path $saved ("recovery_" + (New-Guid))
        [IO.File]::Copy("$t/backup/$n",$stage,$false)
        try {
            if((Get-FileHash -LiteralPath $stage).Hash -ne $known[$n]){throw "changed backup: $n"}
            Assert-CurrentFile $n
            if($changes[$n]){
                [IO.File]::Replace($stage,$target,[NullString]::Value)
            }else{
                [IO.File]::Move($stage,$target)
            }
        } finally {
            if([IO.File]::Exists($stage)){[IO.File]::Delete($stage)}
        }
    }else{
        Remove-Item -LiteralPath "$saved/$n"
    }
}
Assert-GameClosed
Assert-ExactFiles "$t/backup"
Assert-ExactFiles $saved
$message="verified $($known.Count)"
$stream=[IO.File]::Open("$t/verified.txt",[IO.FileMode]::CreateNew)
try {
    $bytes=[Text.Encoding]::Unicode.GetPreamble() + [Text.Encoding]::Unicode.GetBytes($message + [Environment]::NewLine)
    $stream.Write($bytes,0,$bytes.Length)
    $stream.Flush($true)
} finally {$stream.Dispose()}
$message
