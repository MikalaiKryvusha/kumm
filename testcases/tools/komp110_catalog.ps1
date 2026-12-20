# Load both shipped parsers through .NET Framework. No installation or release requests.
param([Parameter(Mandatory=$true)][string]$Candidate)
$ErrorActionPreference='Stop'
$base=(Resolve-Path "$PSScriptRoot/../..").Path
$src=(Resolve-Path -LiteralPath $Candidate).Path
$env:KRINIK_LAUNCHER_DRY='1'
$env:KRINIK_LAUNCHER_STATE_DIR=(Resolve-Path "$base/.work/tmp").Path
$flags=[Reflection.BindingFlags]'Static,Instance,Public,NonPublic'
foreach($exe in "$base/../OblivionRemastered/releases/0.4.0-rc1/KrinikOblivionLauncher_0.4.0.exe","$base/.work/komp041/github/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_1.1.0.exe"){
    $assembly=[Reflection.Assembly]::LoadFile((Resolve-Path -LiteralPath $exe).Path)
    $planner=$assembly.GetType('KompPlanner')
    $map=$planner.GetMethod('Load',$flags).Invoke($null,[object[]]@($src))
    $profiles=$planner.GetProperty('Profiles',$flags).GetValue($map,$null)
    $version=$assembly.GetName().Version
    $expected=if($version.Major -eq 0){4}else{8}
    if($profiles.Length -ne $expected){throw "Wrong number of profiles for $version"}
    $names=@($profiles | ForEach-Object {"$($_.Id)/$($_.Language)/$($_.Voice)"})
    if(($names | Sort-Object -Unique).Count -ne $expected){throw 'Duplicate profiles'}
    Write-Output "$version $expected profiles $names"
}
