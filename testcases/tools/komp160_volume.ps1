# A single new virtual disk. No disk number, drive letter or existing image is accepted from callers.
[CmdletBinding()]
param([switch]$ProbeOnly)
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$base = (Resolve-Path "$PSScriptRoot/../../.work/tmp").Path
$token = [guid]::NewGuid().ToString('N')
$work = Join-Path $base "volume_$token"
$null = New-Item -ItemType Directory -Path $work
$path = Join-Path $work 'isolated.vhdx'
$create = Join-Path $work 'create.txt'
$size = 192MB
if ([IO.DriveInfo]::new([IO.Path]::GetPathRoot($work)).AvailableFreeSpace -lt 2GB) { throw 'Insufficient host workspace' }
if (Test-Path -LiteralPath $path) { throw 'Image must be new' }
try {
    # Diskpart only creates a new file. All storage cmdlets below take the object from this image.
    [IO.File]::WriteAllText($create,('create vdisk file="' + $path + '" maximum=192 type=expandable' + [Environment]::NewLine),[Text.Encoding]::ASCII)
    & "$env:SystemRoot\System32\diskpart.exe" /s $create | Out-Null
    if ($LASTEXITCODE -ne 0 -or !(Test-Path -LiteralPath $path -PathType Leaf)) { throw "Image creation failed: $LASTEXITCODE" }
    try {
        $image = Mount-DiskImage -ImagePath $path -NoDriveLetter -PassThru
        $disk = $image | Get-Disk
        if ($image.ImagePath -ne $path -or !$image.Attached -or $image.Size -ne $size -or
            @($disk).Count -ne 1 -or $disk.Size -ne $size -or $disk.BusType -ne 'File Backed Virtual' -or
            $disk.IsBoot -or $disk.IsSystem -or $disk.PartitionStyle -ne 'RAW' -or
            $image.DevicePath -ne "\\.\PhysicalDrive$($disk.Number)") {
            throw "Unexpected image or device: $($image.DevicePath), $($disk.BusType), $($disk.Size), $($disk.PartitionStyle)"
        }
        Write-Output "New isolated VHDX: $($disk.BusType), $($disk.Size) bytes, $($disk.PartitionStyle)"
        if (!$ProbeOnly) {
            $initialized = $disk | Initialize-Disk -PartitionStyle GPT -PassThru
            $partition = $initialized | New-Partition -UseMaximumSize
            $same = Get-DiskImage -ImagePath $path | Get-Disk
            if ($same.Path -ne $disk.Path -or $same.Number -ne $partition.DiskNumber -or
                $same.Size -ne $size -or $same.BusType -ne 'File Backed Virtual' -or $same.IsBoot -or $same.IsSystem -or
                $partition.IsBoot -or $partition.IsSystem -or $partition.Size -gt $size -or $partition.DriveLetter -match '[A-Z]') {
                throw 'The new image partition could not be verified'
            }
            $label = "KOMP_$($token.Substring(0,12))"
            $null = Format-Volume -Partition $partition -FileSystem NTFS -NewFileSystemLabel $label -Confirm:$false
            $partition | Add-PartitionAccessPath -AssignDriveLetter
            $volume = $partition | Get-Volume
            if ($volume.FileSystemLabel -ne $label -or $volume.Size -gt $size -or $volume.DriveLetter -notmatch '^[A-Z]$') {
                throw 'Expected an isolated labeled NTFS volume'
            }
            $root = "$($volume.DriveLetter):\"
            $proof = Join-Path $root "fixture_$token"
            $null = New-Item -ItemType Directory -Path $proof
            [IO.File]::WriteAllText((Join-Path $proof 'volume-owner'),$token)
            python -B -I -X utf8 "$PSScriptRoot/komp160_pressure.py" $proof $token
            if ($LASTEXITCODE -ne 0) { throw "Volume checks failed: $LASTEXITCODE" }
        }
    } finally {
        if ((Get-DiskImage -ImagePath $path).Attached) { Dismount-DiskImage -ImagePath $path | Out-Null }
        if ((Get-DiskImage -ImagePath $path).Attached) { throw 'Temporary disk still attached' }
        Write-Output 'Temporary image detached.'
    }
} finally {
    if ((Test-Path -LiteralPath $path) -and !(Get-DiskImage -ImagePath $path).Attached) {
        Remove-Item -LiteralPath $path
    }
    if (Test-Path -LiteralPath $create) { Remove-Item -LiteralPath $create }
    if (!(Test-Path -LiteralPath $path)) { Remove-Item -LiteralPath $work }
}
