# Inspect the built launcher and its embedded feedback tool without starting a mail client.
param([string]$Version = '0.5.0', [string]$Pack = '0.4.1')
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$root = (Resolve-Path "$PSScriptRoot/../../.work/komp042/github").Path
$file = "$root/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_$Version.exe"
$assembly = [Reflection.Assembly]::Load([IO.File]::ReadAllBytes($file))
$running = $assembly.GetName().Version.ToString(3)
if ($running -ne $Version -or [Diagnostics.FileVersionInfo]::GetVersionInfo($file).ProductVersion -ne $Version) { throw 'Launcher identity' }
$guide = $assembly.GetManifestResourceStream('res.guide.pdf')
try {
    if ((Get-FileHash -InputStream $guide).Hash -ne (Get-FileHash "$root/docs/guide/Krinik_Oblivion_Mod_Pack_$($Pack)_guide.pdf").Hash) { throw 'Guide mismatch' }
} finally { $guide.Dispose() }
$stream = $assembly.GetManifestResourceStream('res.KrinikOblivionFeedback.exe')
$buffer = New-Object IO.MemoryStream
try {
    $stream.CopyTo($buffer)
    $feedback = [Reflection.Assembly]::Load($buffer.ToArray())
} finally { $stream.Dispose(); $buffer.Dispose() }
$tool = $feedback.GetName().Version.ToString(3)
$window = $feedback.GetType('Krinik.Feedback.FeedbackWindow',$true)
$record = $feedback.GetType('Krinik.Feedback.FeedbackReport',$true)
$report = [Activator]::CreateInstance($record,$true)
$record.GetField('PackVersion','NonPublic,Instance').SetValue($report,$Pack)
$old = $env:KOMP_FEEDBACK_LAUNCHER
try {
    $env:KOMP_FEEDBACK_LAUNCHER = $running
    foreach ($en in @($true,$false)) {
        foreach ($fromLauncher in @($true,$false)) {
            $log = if ($fromLauncher) { 'fixture.log' } else { $null }
            $dialog = $window.GetConstructors()[0].Invoke([object[]]@($null,$null,$log,$tool,$en,[single]1,'1.512.105.0'))
            try {
                $body = $window.GetMethod('Details',[Reflection.BindingFlags]'NonPublic,Instance').Invoke($dialog,[object[]]@($report,'fixture.zip',$true))
                $versionLine = ($body -split "\n")[3]
                $expected = if ($fromLauncher) { $running } else { $tool }
                if (!$versionLine.EndsWith(" $expected") -or !$body.Contains("Mod Pack $Pack") -or !$body.Contains('1.512.105.0')) { throw $body }
                "PASS $versionLine"
            } finally { $dialog.Dispose() }
        }
    }
} finally { $env:KOMP_FEEDBACK_LAUNCHER = $old }
"PASS launcher $running, guide $Pack, reporter $tool, SHA256 $((Get-FileHash $file).Hash)"
