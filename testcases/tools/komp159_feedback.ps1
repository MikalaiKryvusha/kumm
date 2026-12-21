# Only collect synthetic receipts. Invoke the embedded Details method and never start a mail client.
param([Parameter(Mandatory=$true)][string]$Launcher)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$asm = [Reflection.Assembly]::Load([IO.File]::ReadAllBytes((Resolve-Path $Launcher).Path))
$stream = $asm.GetManifestResourceStream('res.KrinikOblivionFeedback.exe')
$buffer = New-Object IO.MemoryStream
try {
    $stream.CopyTo($buffer)
    $tool = [Reflection.Assembly]::Load($buffer.ToArray())
} finally { $stream.Dispose(); $buffer.Dispose() }
$window = $tool.GetType('Krinik.Feedback.FeedbackWindow',$true)
$record = $tool.GetType('Krinik.Feedback.FeedbackReport',$true)
$collect = $record.GetMethod('Collect',[Reflection.BindingFlags]'Static,NonPublic')
$details = $window.GetMethod('Details',[Reflection.BindingFlags]'Instance,NonPublic')
$env:KOMP_FEEDBACK_LAUNCHER = $asm.GetName().Version.ToString(3)
$base = (Resolve-Path "$PSScriptRoot/../../.work/tmp").Path
$folder = [IO.Path]::Combine($base,[Guid]::NewGuid().ToString('N'))
$journal = Join-Path $folder '.komp/installation.json'
$reporter = $tool.GetName().Version.ToString(3)
[void][IO.Directory]::CreateDirectory((Split-Path $journal))
try {
    $log = [IO.Path]::Combine($folder,'launcher.log')
    $fingerprint = 'ab' * 32
    [IO.File]::WriteAllText($log, "game: C:\Users\private_note\game`r`nGame SHA256=$fingerprint version=1.512.105.0`r`n")
    $probe = $collect.Invoke($null,[object[]]@($folder,$null,$log,$reporter))
    $clean = $record.GetField('Files','Instance,NonPublic').GetValue($probe)['pack/launcher.log']
    if ($clean.Contains('private_note') -or !$clean.Contains("Game SHA256=$fingerprint version=1.512.105.0")) {
        throw 'The diagnostic lost its runtime identity or leaked a path'
    }
    "PASS game digest survives redaction and the private path is absent"
    foreach ($case in @('absent','0.4.1','0.5.0-RC1','0.5.0-RC.12','0.5.0-rc3','0.5.0-RC0','0.5.0-private_note')) {
        if ($case -ne 'absent') {
            $doc = @{version=$case;profile='full';language='ru';directory='private_note'} | ConvertTo-Json -Compress
            [IO.File]::WriteAllText($journal,$doc)
        }
        $report = $collect.Invoke($null,[object[]]@($folder,$null,$null,$reporter))
        $summary = $record.GetField('Files','Instance,NonPublic').GetValue($report)['summary.txt']
        foreach ($english in @($true,$false)) {
            $form = $window.GetConstructors()[0].Invoke([object[]]@($folder,$null,'fixture.log',$reporter,$english,[single]1,'1.512.105.0'))
            try {
                $body = $details.Invoke($form,[object[]]@($report,'fixture.zip',$true))
                $line = ($body -split "\n")[1]
                if (($summary+$body).Contains('private_note')) { throw 'Unexpected free-form field in draft' }
                if ($case -eq 'absent') {
                    if ($line -notmatch 'not installed|не установлена') { throw $line }
                } elseif ($case -in @('0.5.0-RC0','0.5.0-private_note')) {
                    if ($line -notmatch 'unknown|неизвест') { throw $line }
                } elseif (!$line.Contains($case) -or !$summary.Contains("version: $case")) { throw "$case -> $line" }
                "PASS $case $line"
            } finally { $form.Dispose() }
        }
    }
} finally {
    if ((Resolve-Path $folder).Path.StartsWith($base+'\') -and (Split-Path $folder -Parent) -eq $base) {
        Remove-Item -LiteralPath $folder -Recurse -Force
    }
}
