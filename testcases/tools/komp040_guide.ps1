param([string]$Launcher,[string]$Game,[string]$Scratch,[switch]$OpenPdf)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Windows.Forms,System.Drawing,System.IO.Compression.FileSystem
$env:KRINIK_LAUNCHER_DRY=if($OpenPdf){'0'}else{'1'}
$folder=New-Item -ItemType Directory -Path "$Scratch/$([guid]::NewGuid().ToString('N'))"
$env:TEMP=$env:TMP=$env:KRINIK_LAUNCHER_STATE_DIR=$folder.FullName
$asm=[Reflection.Assembly]::LoadFile((Resolve-Path $Launcher).Path)
# A new PDF next to the executable can mask an outdated offline resource.
# Check the exact bytes that ship, before opening the guide in any state.
$guidePath=Join-Path $PSScriptRoot '../../../OblivionRemastered/github/docs/guide/Krinik_Oblivion_Mod_Pack_0.4.0_guide.pdf'
$expectedHash=(Get-FileHash -LiteralPath $guidePath -Algorithm SHA256).Hash
$embedded=$asm.GetManifestResourceStream('res.guide.pdf')
if(!$embedded){throw 'Missing res.guide.pdf'}
try {
 if((Get-FileHash -InputStream $embedded -Algorithm SHA256).Hash -ne $expectedHash){throw 'Stale embedded guide'}
} finally {$embedded.Dispose()}
$flags=[Reflection.BindingFlags]'Static,Public,NonPublic'
$obj=[Reflection.BindingFlags]'Instance,Public,NonPublic'
$asm.GetType('Ui').GetMethod('Init',$flags).Invoke($null,@())
$t=$asm.GetType('Launcher')
$l=[Activator]::CreateInstance($t)
$gameField=$t.GetField('game',$obj)
$copy=$asm.GetType('Games').GetMethod('Describe',$flags).Invoke($null,@($Game,$null))
if($copy.Kind.ToString() -ne 'Krinik'){throw 'expected installed'}
$gameField.SetValue($l,$copy)
function Invoke-GuideControl([string]$pattern) {
 $btn=$t.GetField('guide',$obj).GetValue($l)
 if(!$btn.Enabled){throw 'guide disabled'}
 $btn.GetType().GetMethod('OnClick',$obj).Invoke($btn,@([EventArgs]::Empty))
 $line=Get-Content -Encoding utf8 -LiteralPath "$folder/KrinikOblivionLauncher.log" -Tail 1
 $line
 if($line -notmatch $pattern){throw $pattern}
}
Invoke-GuideControl ' [A-Z]:[\\/].*0\.4\.0_guide\.pdf$'
$file="$folder/Krinik_Oblivion_Mod_Pack_0.4.0_guide.pdf"
if(!(Test-Path $file)){throw 'no pdf'}
if((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -ne $expectedHash){throw 'Wrong extracted guide'}
if($OpenPdf){$l.Form.Dispose();return}
$gameField.SetValue($l,$null)
Invoke-GuideControl ' [A-Z]:[\\/].*0\.4\.0_guide\.pdf$'
Rename-Item -LiteralPath $file -NewName 'Krinik_Oblivion_Mod_Pack_0.3.0_guide.pdf'
Invoke-GuideControl 'https://github.com/.+/blob/main/docs/guide/Krinik_Oblivion_Mod_Pack_0\.4\.0_guide\.pdf$'
$gameField.SetValue($l,$copy)
$copy.BuildVersion='0.1.0'
Invoke-GuideControl 'KOMP-0\.1\.0-(RU|EN)\.pdf$'
$copy.BuildVersion='0.4.0'
$asm.GetType('KrinikOblivionLauncher').GetMethod('Open',$flags).Invoke($null,@('file:///test.exe'))
if((Get-Content "$folder/KrinikOblivionLauncher.log" -Tail 1) -notmatch '/releases/latest$'){throw 'link filter'}
$exe=$t.GetMethod('FeedbackProgram',$obj).Invoke($l,@())
"Helper $exe"
$helper=[Reflection.Assembly]::LoadFile($exe)
$fw=$helper.GetType('Krinik.Feedback.FeedbackWindow')
$fr=$helper.GetType('Krinik.Feedback.FeedbackReport')
$report=$fr.GetMethod('Collect',$flags).Invoke($null,@($Game,$null,$null,'0.4.0'))
$zip="$folder/KOMP-feedback-archive.zip"
$fr.GetMethod('Save',$obj).Invoke($report,@($zip,'Check feedback'))
$reader=[IO.Compression.ZipFile]::OpenRead($zip)
if(!$reader.GetEntry('feedback.txt')){throw 'missing comment'}
$reader.Dispose()
foreach ($en in @($false,$true)){
 foreach ($z in @(0.75,1,1.125,2.25,3)){
  $f=$fw.GetConstructors()[0].Invoke(@($Game,'',$null,'0.4.0',$en,[single]$z,'1.512.105.0'))
  try{
   if(!$f.Region -or $f.Region.IsVisible(0,0) -or !$f.Region.IsVisible([int]($f.Width/2),[int]($f.Height/2))){throw 'frame region'}
   foreach($attached in @($true,$false)){
    $msg=$fw.GetMethod('Details',$obj).Invoke($f,@($report,$zip,$attached))
    if(!$msg.Contains('KOMP-feedback-archive.zip') -or $msg.Contains($folder.FullName)){throw $msg}
    if(($msg -match 'desktop|рабочем столе') -eq $attached){throw $msg}
    if($z -eq 1){$msg.Split([char]10)[-1]}
   }
   if(!$en -and $z -le 1){
    $bmp=[Drawing.Bitmap]::new($f.Width,$f.Height)
    $f.DrawToBitmap($bmp,$f.ClientRectangle)
    $canvas=[Drawing.Bitmap]::new($f.Width,$f.Height)
    $g=[Drawing.Graphics]::FromImage($canvas)
    $g.Clear([Drawing.Color]::FromArgb(34,40,47))
    $g.Clip=$f.Region
    $g.DrawImageUnscaled($bmp,0,0)
    $canvas.Save("$folder/feedback_$($f.Width).png")
    $g.Dispose();$canvas.Dispose();$bmp.Dispose()
   }
  }finally{$f.Dispose()}
 }
}
$l.Form.Dispose()
"PASS $folder"
