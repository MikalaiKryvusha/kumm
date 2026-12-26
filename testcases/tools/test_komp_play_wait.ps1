# Exercise only the Play retry section of the real runner. Do not start a launcher or touch saves.
$ErrorActionPreference='Stop'
$file=Join-Path $PSScriptRoot 'komp_run.ps1'
$raw=Get-Content -Raw -Encoding utf8 -LiteralPath $file
$start=$raw.IndexOf('$until=[Diagnostics.Stopwatch]::StartNew()')
$end=$raw.IndexOf('"Play acknowledged after')
if($start -lt 0 -or $end -le $start){throw 'Missing guarded Play step'}
$test=[scriptblock]::Create($raw.Substring($start,$end-$start).Replace('[Diagnostics.Stopwatch]::StartNew()','$clock'))

function Test-PlaySequence([string]$Name,[int[]]$Codes,[int]$Expected,[string]$Failure,[bool]$Exited=$false){
    $clock=[pscustomobject]@{Elapsed=[pscustomobject]@{TotalSeconds=0}}
    $l=@([pscustomobject]@{Id=125;HasExited=$Exited})
    $state=[pscustomobject]@{Calls=0}
    function powershell.exe {
        if($state.Calls -ge $Codes.Count){throw 'Extra attempted click'}
        Set-Variable -Name LASTEXITCODE -Value $Codes[$state.Calls] -Scope 1
        $state.Calls++
    }
    function Start-Sleep { $clock.Elapsed.TotalSeconds+=15 }
    $observed=''
    try { & $test } catch { $observed=$_.Exception.Message }
    if($state.Calls -ne $Expected -or $Failure -ne $observed){throw "$Name calls $($state.Calls) error $observed"}
    "PASS $Name"
}
Test-PlaySequence 'immediate' @(0) 1 ''
Test-PlaySequence 'delayed' @(3,3,0) 3 ''
Test-PlaySequence 'helper error' @(1) 1 'Play failed with exit 1'
Test-PlaySequence 'deadline' @(3,3,3,3) 4 'Play did not appear within 45 seconds'
Test-PlaySequence 'exited' @() 0 'Launcher exited before Play' $true
