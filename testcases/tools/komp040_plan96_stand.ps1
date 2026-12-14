# Windows PowerShell, private stand. This script never passes the real game path to Apply.
param([string]$Game="D:/Games/Oblivion/Oblivion_Remastered",
      [ValidateSet('plan96','balance111','inventory116')][string]$Trial='plan96')
$ErrorActionPreference='Stop'
$root=(Resolve-Path "$PSScriptRoot/../..").Path
$p=(Resolve-Path "$root/../OblivionRemastered").Path
$work=(Resolve-Path "$root/.work/komp_research/plan96").Path
$g=(New-Item -ItemType Directory -Path (Join-Path $work ("fixture-"+[guid]::NewGuid().ToString("N")))).FullName
$env:KRINIK_LAUNCHER_STATE_DIR="$g/state"
$env:TEMP=$env:TMP=$work
$exe="$p/github/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.4.0.exe"
$asm=[Reflection.Assembly]::LoadFile($exe)
$load=$asm.GetType('KompPlanner').GetMethod('Load')
if(!(Test-Path -LiteralPath "$Game/.komp/installation.json")){throw 'Missing original sources'}
$bundle="$p/_work/$Trial/Krinik_Oblivion_Mod_Pack_0_4_0"
$old="$p/releases/0.3.0/Krinik_Oblivion_Mod_Pack_0_3_0"
$expected=@{}
foreach($dir in @($bundle,$old)){
 $catalog=Get-Content -Raw -Encoding utf8 -LiteralPath "$dir/catalog.json" | ConvertFrom-Json
 foreach($item in $catalog.artifacts.PSObject.Properties.Value){
  if($item.original){$expected[$item.path]=$item.original}
 }
}
foreach($rel in @($expected.Keys)+@("OblivionRemastered.exe","OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe","OblivionRemastered/Content/Dev/ObvData/Data/AltarDeluxe.esp")){
 $src=if($expected[$rel]){"$Game/.komp/originals/$rel"}else{"$Game/$rel"}
 $dst=[IO.Path]::GetFullPath("$g/$rel")
 if(!$dst.StartsWith($g+'\')){throw 'Path outside fixture'}
 [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($dst))|Out-Null
 [IO.File]::Copy($src,$dst)
 if($expected[$rel] -and (Get-FileHash -LiteralPath $dst).Hash -ne $expected[$rel]){throw $rel}
}
Write-Output "stand $g"
$steps=@('old fixed en','new fixed en','new full en','new full ru','new fixed ru','new clean ru')
if($Trial -eq 'inventory116'){
 $steps=@('old fixed en','new fixed en','new clean en','old fixed ru','new fixed ru','new clean ru',
          'old full en','new full en','new clean en','old full ru','new full ru','new clean ru')
}
foreach($step in $steps){
 $which,$target,$language=$step.Split(' ')
 $dir=if($which -eq 'old'){$old}else{$bundle}
 $planner=$load.Invoke($null,@($dir))
 $state=$planner.Inspect($g,$false,$false)
 $intent=if($target -eq 'clean'){'remove'}else{'install'}
 $plan=$planner.Plan($state,$intent,$target,$language)
 if(!$plan.Applicable){$plan.Operations | Where-Object Kind -eq 'conflict' | Format-List;throw $step}
 $apply=$asm.GetType('KompInstall').GetConstructors()[0].Invoke(@($planner))
 if($intent -eq 'install' -and $which -eq 'new'){
  $u=$asm.GetType('BuildUpdate').GetMethod('PrepareLocal').Invoke($null,@($g,$dir,$target,$language))
  $job=[Activator]::CreateInstance($asm.GetType('Job'))
  $why=$u.Run($job,[Func[bool]]{$false},[Action[bool]]{param($enabled)},'Install',$null)
  if($why){throw $why}
  $result=$planner.Inspect($g,$false,$false)
 }else{
  $result=$apply.Apply($state,$intent,$plan,$null)
 }
 Write-Output "$(Get-Date -Format T) $step start=$($state.Status) result=$($result.Status) files=$($result.Installed.Files.Count) entry=$($result.Installed.Launch.Entry)"
 if($target -ne 'clean' -and ($result.Status -ne 'installed' -or $result.Installed.Profile -ne $target -or $result.Installed.Language -ne $language)){throw $step}
 if($target -eq 'clean' -and $result.Status -ne 'ready'){throw $step}
}
foreach($rel in $expected.Keys){if((Get-FileHash -LiteralPath "$g/$rel").Hash -ne $expected[$rel]){throw $rel}}
if(Test-Path -LiteralPath "$g/.komp/installation.json"){throw "journal survived"}
"PASS restored $($expected.Count) originals"
