# press_text.ps1 -ProcessId <pid> -Hex <code points of the caption, comma-separated> - BM_CLICK the visible child window of that process whose
# text equals the caption (Win32 window text, no UI Automation). Closes an open message box of the process first (WM_COMMAND IDOK). ASCII-only. [NOT-TESTED]
param([int]$ProcessId, [string]$Hex)
Add-Type @'
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public static class P {
  [DllImport("user32.dll", EntryPoint="SendMessageW",CharSet=CharSet.Unicode)] static extern IntPtr ReadCaption(IntPtr h,int m,IntPtr w,StringBuilder s); public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc f, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumChildWindows(IntPtr p, EnumProc f, IntPtr l);
  [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr SendMessage(IntPtr h, int m, IntPtr w, IntPtr l);
  public static List<IntPtr> Tops(uint pid) { var r = new List<IntPtr>(); EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p); if (p == pid && IsWindowVisible(h)) r.Add(h); return true; }, IntPtr.Zero); return r; }
  public static string Cls(IntPtr h) { var s = new StringBuilder(256); GetClassName(h, s, 256); return s.ToString(); }
  public static IntPtr Child(IntPtr top, string text) { IntPtr found = IntPtr.Zero; EnumChildWindows(top, (h, l) => { var s = new StringBuilder(512); ReadCaption(h, 13, (IntPtr)512, s); Console.WriteLine(s); if (String.Equals(s.ToString(),text,StringComparison.OrdinalIgnoreCase) && IsWindowVisible(h)) { found = h; return false; } return true; }, IntPtr.Zero); return found; }
}
'@
$caption = -join ($Hex.Split(',') | ForEach-Object { [char][Convert]::ToInt32($_.Trim(), 16) })

Start-Sleep -Milliseconds 500
foreach ($t in [P]::Tops([uint32]$ProcessId)) {
  $b = [P]::Child($t, $caption)
  if ($b -ne [IntPtr]::Zero) { [void][P]::SendMessage($b, 0x00F5, [IntPtr]::Zero, [IntPtr]::Zero); "pressed $b"; exit 0 }
}
'caption not found'; exit 3

