# Offline tests keep the current .komp journal intact. Only the scratch folder receives a copy.
param([string]$Launcher,[string]$Bundle,[string]$Game,[string]$Scratch)
$ErrorActionPreference='Stop'
$asm=[Reflection.Assembly]::LoadFile((Resolve-Path $Launcher).Path)
$flags=[Reflection.BindingFlags]'Static,Public,NonPublic'
$instance=[Reflection.BindingFlags]'Instance,Public,NonPublic'
$find=$asm.GetType('Launcher').GetMethod('InstalledMap',$flags)
$local=$asm.GetType('BuildUpdate').GetMethod('LocalBundle',$flags)
$matched=$find.Invoke($null,@($Game,$Bundle))
"Installed $matched"
if((Split-Path $matched -Leaf) -ne 'Krinik_Oblivion_Mod_Pack_0_4_0'){throw 'wrong map'}
if(!$local.Invoke($null,@($Bundle)) -or $local.Invoke($null,@($Game))){throw 'local detection'}
"Local bundle without install.ps1 OK"
$fixture="$Scratch/$([guid]::NewGuid().ToString('N'))"
New-Item -ItemType Directory -Force "$fixture/.komp" |Out-Null
Copy-Item "$Game/.komp/installation.json" "$fixture/.komp/installation.json"
$fake="$fixture/Krinik_Oblivion_Mod_Pack_0_4_0"
New-Item -ItemType Directory -Force "$fake/pack"|Out-Null
[IO.File]::WriteAllText("$fake/pack/.krinik_unpacked",'fixture')
[IO.File]::WriteAllText("$fake/catalog.json",'{"release":"0.4.0"}')
if($find.Invoke($null,@($fixture,$fixture))){throw 'accepted mismatched catalog'}
if($find.Invoke($null,@($fixture,$Bundle)) -ne $Bundle){throw 'local fallback'}
"Wrong digest rejected, local fallback OK"
$resource=$asm.GetManifestResourceStream('res.KrinikOblivionFeedback.exe')
if(!$resource){throw 'missing feedback application'}
$bytes=[IO.BinaryReader]::new($resource).ReadBytes($resource.Length)
$resource.Dispose()
$helper=[Reflection.Assembly]::Load($bytes)
$fw=$helper.GetType('Krinik.Feedback.FeedbackWindow')
$fr=$helper.GetType('Krinik.Feedback.FeedbackReport')
$obj=[Runtime.Serialization.FormatterServices]::GetUninitializedObject($fw)
$report=[Runtime.Serialization.FormatterServices]::GetUninitializedObject($fr)
$fw.GetField('version',$instance).SetValue($obj,'0.4.0')
$fr.GetField('PackVersion',$instance).SetValue($report,'0.3.0')
$subj=$fw.GetMethod('Subject',$instance).Invoke($obj,@($report))
if($subj -notmatch '0\.3\.0$'){throw $subj}
"Subject $subj"
$fr.GetField('PackVersion',$instance).SetValue($report,$null)
$subj=$fw.GetMethod('Subject',$instance).Invoke($obj,@($report))
if($subj -match '0\.4\.0'){throw $subj}
"Without pack $subj"
$prepare=$asm.GetType('BuildUpdate').GetMethod('PrepareLocal',$flags)
$cat=Get-Content -Raw -Encoding utf8 "$Bundle/catalog.json"|ConvertFrom-Json
foreach($p in $cat.profiles){
    $u=$prepare.Invoke($null,@($Scratch,$Bundle,"$($p.id)","$($p.language)"))
    $sum=0L
    foreach($key in $p.artifacts){ $sum+=(Get-Item -LiteralPath (Join-Path $Bundle $cat.artifacts.$key.source)).Length }
    if($sum -ne $u.LocalSize -or $u.Language -ne $p.language -or $u.Target -ne $p.id){throw 'profile mismatch'}
    if($p.id -eq 'fixed' -and $p.language -eq 'en' -and $u.Need -gt 4GB){throw 'wrong budget'}
    "$($p.id) $($p.language) $sum bytes, required $($u.Need)"
}
