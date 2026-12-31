# komp_front.ps1 [-Seconds 120] [-Hold 8]   the window of the game stands in front of everything, for a measured flight on the visible desktop.
# An open Start menu or another window keeps the front from a game that was started by a program: the flight p55aa1-now-r1 of 31 December 2026
# was thrown away, «not the foreground window for 100% of the measured time». Start this beside the flight. It closes the Start menu by Escape,
# waits for the window of the game, puts it in front and leaves as soon as it has held the front for -Hold seconds, so nothing of it runs while
# the frames are measured. One look a second, at the front window and one named process.
# Exit: 0 the game holds the front, 1 it does not or there is no window in the time.
# [TESTED: 2027-01-01 · beside three flights of p55a, the game in front after 8 s each time, not in front 0 % · testcases/reports/2026-12-31_coord55.md]
param([int]$Seconds = 120, [int]$Hold = 8)
Add-Type @'
using System; using System.Runtime.InteropServices;
public static class KompFront {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
  [DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, uint f, UIntPtr e);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
}
'@
# Windows gives the front only to a program that has had the last input, so an unused key goes first: F24.
function Send-Key([byte]$key) { [KompFront]::keybd_event($key, 0, 0, [UIntPtr]::Zero); [KompFront]::keybd_event($key, 0, 2, [UIntPtr]::Zero) }
function Get-Front { $p = 0; [void][KompFront]::GetWindowThreadProcessId([KompFront]::GetForegroundWindow(), [ref]$p); Get-Process -Id $p -ErrorAction SilentlyContinue }
$until = (Get-Date).AddSeconds($Seconds); $held = 0
while ((Get-Date) -lt $until) {
    $front = Get-Front
    if ($front.ProcessName -in 'StartMenuExperienceHost', 'SearchHost') { "$(Get-Date -Format HH:mm:ss) $($front.ProcessName) closed"; Send-Key 0x1B; Start-Sleep -Milliseconds 700 }
    $game = Get-Process -Name 'OblivionRemastered-Win64-Shipping' -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
    if ($game -and (Get-Front).Id -eq $game.Id) {
        if (++$held -ge $Hold) { "$(Get-Date -Format HH:mm:ss) the game holds the front, pid $($game.Id)"; exit 0 }
    } elseif ($game) {
        $held = 0; Send-Key 0x87; [void][KompFront]::SetForegroundWindow($game.MainWindowHandle); "$(Get-Date -Format HH:mm:ss) put in front"
    }
    Start-Sleep -Seconds 1
}
"$(Get-Date -Format HH:mm:ss) not in front: $((Get-Front).ProcessName)"
exit 1
