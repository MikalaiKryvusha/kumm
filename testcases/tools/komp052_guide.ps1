param([string]$Launcher,[string]$Root,[string]$State,[string]$Cases,[string]$GuideHash,[string]$Carried)
# Called by komp052_guide.py, which says what the cases are for. ASCII only: Windows PowerShell 5.1 reads a file without a mark as ANSI.
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Windows.Forms,System.Drawing
$asm=[Reflection.Assembly]::LoadFile($Launcher)
$flags=[Reflection.BindingFlags]'Static,Public,NonPublic'
$obj=[Reflection.BindingFlags]'Instance,Public,NonPublic'
$asm.GetType('Ui').GetMethod('Init',$flags).Invoke($null,@())
$t=$asm.GetType('Launcher')
$l=[Activator]::CreateInstance($t)
# The launcher keeps its log in the folder for temporary files, its state somewhere else
$log=Join-Path $env:TEMP 'KrinikOblivionLauncher.log'
$name={param($v) "Krinik_Oblivion_Mod_Pack_${v}_guide.pdf"}
function Set-Game($copy) { $t.GetField('game',$obj).SetValue($l,$copy) }
function Get-Copy([string]$version) {
    $asm.GetType('Games').GetMethod('Describe',$flags).Invoke($null,@([string](Join-Path $Root "game-$version"),$null))
}
function Get-Shown { $t.GetMethod('PackShown',$obj).Invoke($l,@()) }
function Invoke-Guide {
    $button=$t.GetField('guide',$obj).GetValue($l)
    if(!$button.Enabled){throw 'the button is off'}
    [void]$button.GetType().GetMethod('OnClick',$obj).Invoke($button,@([EventArgs]::Empty))
    $line=Get-Content -Encoding utf8 -LiteralPath $log -Tail 1
    if($line -notmatch '((https://|[A-Za-z]:[\\/]).*)$'){throw "no target in: $line"}
    $Matches[1]
}
$failed=0
function Test-Case([string]$id,[string]$what,[scriptblock]$body) {
    if($Cases.Split(',') -notcontains $id){return}
    try { $seen=& $body; "ok   $id $what : $seen" }
    catch { $script:failed++; "FAIL $id $what : $($_.Exception.Message)" }
}
$online='https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/blob/main/docs/guide/'
Test-Case 'G1' "$Carried installed, the embedded guide" {
    $copy=Get-Copy $Carried
    if($copy.Kind.ToString() -ne 'Krinik'){throw "the made-up game counts as $($copy.Kind)"}
    Set-Game $copy
    $target=Invoke-Guide
    if($target -ne (Join-Path $State (& $name $Carried))){throw "opens $target"}
    if((Get-FileHash -LiteralPath $target).Hash -ne $GuideHash){throw 'other bytes than the guide of the repository'}
    'shown '+(Get-Shown)+', '+(Split-Path -Leaf $target)+' equal by hash'
}
Test-Case 'G2' '0.4.2 installed, the page of its own guide' {
    Set-Game (Get-Copy '0.4.2')
    $target=Invoke-Guide
    if($target -ne $online+(& $name '0.4.2')){throw "opens $target"}
    'shown '+(Get-Shown)+', '+$target
}
Test-Case 'G3' 'no pack, the feed offers 0.4.2' {
    # A game without a receipt, and an answer of the feed with one release for this very game
    $copy=Get-Copy '0.4.2'
    $copy.GetType().GetField('Kind',$obj).SetValue($copy,[Enum]::Parse($copy.Kind.GetType(),'Clean'))
    $answer=[Activator]::CreateInstance($asm.GetType('Feed+Answer'))
    $release=[Activator]::CreateInstance($asm.GetType('Feed+Release'))
    $release.Tag='v0.4.2'; $release.GameVersion='1.512.105.0'; $release.GameFingerprint='a'*64
    $release.Number=$asm.GetType('Feed').GetMethod('ParseVersion',$flags).Invoke($null,@('0.4.2'))
    $answer.Builds.Add($release)
    foreach($f in 'Fingerprint'){ $field=$copy.GetType().GetField($f,$obj); if($field){$field.SetValue($copy,'a'*64)} }
    $t.GetField('feed',$obj).SetValue($l,$answer)
    Set-Game $copy
    $offer=$t.GetMethod('BuildRelease',$obj).Invoke($l,@())
    if(!$offer){throw 'the stand gives no offer'}
    $target=Invoke-Guide
    $t.GetField('feed',$obj).SetValue($l,$null)
    if($target -ne $online+(& $name '0.4.2')){throw "opens $target"}
    $target
}
Test-Case 'G4' 'no game and no network' {
    Set-Game $null
    $t.GetField('feed',$obj).SetValue($l,$null)
    $target=Invoke-Guide
    if((Get-FileHash -LiteralPath $target).Hash -ne $GuideHash){throw "opens $target"}
    'shown '+(Get-Shown)+', the embedded guide'
}
Test-Case 'G5' 'a newer guide in the root of the game wins' {
    $copy=Get-Copy $Carried
    $own=Join-Path (Join-Path $Root "game-$Carried") (& $name $Carried)
    [IO.File]::WriteAllText($own,'%PDF-1.7 newer')
    Set-Game $copy
    $target=Invoke-Guide
    if($target -ne $own){throw "opens $target"}
    'the file of the pack'
}
Test-Case 'G6' 'the guide the pack brings wins over every other one' {
    $copy=Get-Copy $Carried
    $folder=Join-Path (Join-Path $Root "game-$Carried") 'KrinikOblivionModPack'
    [void](New-Item -ItemType Directory -Force $folder)
    $own=Join-Path $folder (& $name $Carried)
    [IO.File]::WriteAllText($own,'%PDF-1.7 of the pack')
    Set-Game $copy
    $target=Invoke-Guide
    if($target -eq $own){throw 'opens the file of the pack itself, a viewer would hold it'}
    if([IO.File]::ReadAllText($target) -ne '%PDF-1.7 of the pack'){throw "opens $target"}
    # A viewer that shares nothing: the pack can still move its file, and a second press opens the same copy
    $viewer=[IO.File]::Open($target,'Open','Read','None')
    try{
        [IO.File]::Move($own,"$own.moved")
        [IO.File]::Move("$own.moved",$own)
        if((Invoke-Guide) -notin $target,$own){throw 'a second press opens something else'}
    }finally{$viewer.Dispose()}
    # A file that is no PDF is passed over, the guide in the root of G5 comes next
    [IO.File]::WriteAllText($own,'<html>')
    $target=Invoke-Guide
    if($target -eq $own -or [IO.File]::ReadAllText($target) -ne '%PDF-1.7 newer'){throw "opens $target for a file that is no PDF"}
    'a copy of the file in KrinikOblivionModPack, and a broken file there is passed over'
}
$l.Form.Dispose()
exit $failed
