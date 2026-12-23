param([string]$File,[string]$ExpectedHash)
$ErrorActionPreference='Stop'
$exe=Get-Item -LiteralPath $File
$sha=(Get-FileHash -LiteralPath $exe.FullName).Hash.ToLowerInvariant()
if ($sha -ne $ExpectedHash){throw 'unexpected binary'}
$mp=Get-MpComputerStatus
if (!$mp.AntivirusEnabled){throw 'Defender inactive'}
$scanner=Join-Path $env:ProgramData "Microsoft/Windows Defender/Platform/$($mp.AMProductVersion)-0/MpCmdRun.exe"
$started=[DateTimeOffset]::UtcNow.ToString('u')
$raw=& $scanner -Scan -ScanType 3 -File $exe.FullName -DisableRemediation
$code=$LASTEXITCODE
$ended=[DateTimeOffset]::UtcNow.ToString('u')
$result=($raw -join [Environment]::NewLine).Replace($exe.FullName,$exe.Name)
$result
if($result -match '(?i)[a-z]:\\|users[/\\]|AppData|@' -or $result.Contains($env:COMPUTERNAME)){throw 'check private data'}
if ((Get-FileHash -LiteralPath $exe.FullName).Hash -ne $sha){throw 'bytes changed'}
if ($mp.AntivirusSignatureVersion -ne (Get-MpComputerStatus).AntivirusSignatureVersion){throw 'update during scan'}
$report=@"
Krinik Oblivion Mod Pack Launcher $($exe.VersionInfo.ProductVersion)
Local Microsoft Defender Antivirus scan / Локальная проверка Защитником Windows

File / Файл              $($exe.Name)
Bytes / Байт             $($exe.Length)
SHA-256                  $sha
Start / Начало (UTC)     $started
End / Конец (UTC)        $ended
Platform / Платформа     $($mp.AMProductVersion)
Engine / Движок          $($mp.AMEngineVersion)
Signatures / Базы        $($mp.AntivirusSignatureVersion)
Updated / Обновлены UTC  $($mp.AntivirusSignatureLastUpdated.ToUniversalTime().ToString('u'))

MpCmdRun.exe -Scan -ScanType 3 -File "$($exe.Name)" -DisableRemediation
Exit code / Код выхода   $code

Scanner output with the local path shortened to the filename
Вывод сканера с именем файла вместо полного пути

$result

The publisher recorded this local scan. Microsoft has not certified this release.
Протокол составил автор выпуска. Сертификацию Microsoft файл не проходил.

"@
$dest=Join-Path $PSScriptRoot ($exe.BaseName+'_Defender.txt')
[IO.File]::WriteAllText($dest,$report,[Text.UTF8Encoding]::new($true))
"Exit $code"
Get-Content -Encoding utf8 -LiteralPath $dest -First 12
exit $code