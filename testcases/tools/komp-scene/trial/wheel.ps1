# [TESTED: 2027-01-02 · d54ruride72d · testcases/reports/2027-01-02_coord72.md#rider]
# wheel.ps1 NOTCHES   real notches of the mouse wheel for the window in front, only when that is the game. A plus brings the camera closer.
param([Parameter(Mandatory)][int]$Notches)
Add-Type -Namespace K -Name W -MemberDefinition @"
[DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
[DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
[DllImport("user32.dll")] public static extern void mouse_event(uint f, int x, int y, int d, UIntPtr e);
"@
$p = 0; [void][K.W]::GetWindowThreadProcessId([K.W]::GetForegroundWindow(), [ref]$p)
$name = (Get-Process -Id $p).ProcessName
if ($name -ne 'OblivionRemastered-Win64-Shipping') { "in front is $name, nothing sent"; exit 1 }
for ($i = 0; $i -lt [Math]::Abs($Notches); $i++) { [K.W]::mouse_event(0x0800, 0, 0, 120 * [Math]::Sign($Notches), [UIntPtr]::Zero); Start-Sleep -Milliseconds 120 }
"$Notches notches"
