param([string]$Device = '\\.\DISPLAY1')
# display_modes.ps1 -- list the display modes Windows offers right now (EnumDisplaySettings), largest first. Read-only.
# ASCII-ONLY (Windows PowerShell 5.1 reads a BOM-less .ps1 as ANSI).
# Run from PowerShell: the device name changes after every driver restart -- take it from [System.Windows.Forms.Screen]::AllScreens
# (\\.\DISPLAY1 answers 0 modes on this machine). Git Bash eats one backslash of '\\.\DISPLAYn' -- do not call it from Bash.
# [TESTED: 2026-12-05 · \\.\DISPLAY53 968 modes, 5760x3240 and 3840x2160 up to 144 Hz after the 4096 mode was removed · testcases/reports/2026-12-05_vivisector-fc3-crashes.md run 8]
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class DispModes {
  [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Ansi)]
  public struct DEVMODE {
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string dmDeviceName;
    public short dmSpecVersion, dmDriverVersion, dmSize, dmDriverExtra;
    public int dmFields, dmPositionX, dmPositionY, dmDisplayOrientation, dmDisplayFixedOutput;
    public short dmColor, dmDuplex, dmYResolution, dmTTOption, dmCollate;
    [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)] public string dmFormName;
    public short dmLogPixels;
    public int dmBitsPerPel, dmPelsWidth, dmPelsHeight, dmDisplayFlags, dmDisplayFrequency;
    public int dmICMMethod, dmICMIntent, dmMediaType, dmDitherType, dmReserved1, dmReserved2, dmPanningWidth, dmPanningHeight;
  }
  [DllImport("user32.dll", CharSet = CharSet.Ansi)] public static extern bool EnumDisplaySettings(string dev, int mode, ref DEVMODE dm);
}
'@
$dm = New-Object DispModes+DEVMODE
$dm.dmSize = [Runtime.InteropServices.Marshal]::SizeOf($dm)
$seen = @{}
for ($i = 0; [DispModes]::EnumDisplaySettings($Device, $i, [ref]$dm); $i++) {
  $key = '{0}x{1}' -f $dm.dmPelsWidth, $dm.dmPelsHeight
  if (-not $seen.ContainsKey($key)) { $seen[$key] = @() }
  if ($seen[$key] -notcontains $dm.dmDisplayFrequency) { $seen[$key] += $dm.dmDisplayFrequency }
}
"$Device modes: $i"
$seen.Keys | Sort-Object { [int]($_ -split 'x')[0] } -Descending | Select-Object -First 6 | ForEach-Object { '{0}  Hz: {1}' -f $_, (($seen[$_] | Sort-Object) -join ',') }
