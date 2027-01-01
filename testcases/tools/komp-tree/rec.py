"""Films the game in front in real time, 4K, 60 frames a second. rec.py NAME SECONDS   -> F:/ai_sandbox/KUMM_TEMP/coord61/takes/NAME.mp4 and a sheet of frames.

The slow diagnostic film of the stand waits while this runs, .work/tmp/no_snap. HDR of the desktop has to be off.
"""
import ctypes as c
import ctypes.wintypes as wt
import json
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path("D:/work/ai_sandbox/KUMM")
OUT = Path("F:/ai_sandbox/KUMM_TEMP/coord61/takes")
HOLD = ROOT / ".work/tmp/no_snap"
u = c.WinDLL("user32")
u.SetProcessDpiAwarenessContext(c.c_void_p(-4))
name, seconds = sys.argv[1], float(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
target = OUT / f"{name}.mp4"
assert not target.exists(), "this name is used"
pid = int(sp.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq OblivionRemastered-Win64-Shipping.exe"], capture_output=True).stdout.split(b'","')[1])
found = []


@c.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
def each(h, _):
    owner = wt.DWORD()
    u.GetWindowThreadProcessId(h, c.byref(owner))
    if owner.value == pid and u.IsWindowVisible(h) and u.GetWindowTextLengthW(h) > 5:
        found.append(h)
    return True


u.EnumWindows(each, 0)
assert found, "no window of the game"
front = u.GetForegroundWindow()
if front != found[0]:       # Windows gives the front only after an input, an unused key goes first
    u.keybd_event(0x87, 0, 0, 0)
    u.keybd_event(0x87, 0, 2, 0)
    u.SetForegroundWindow(found[0])
    sp.run([sys.executable, "-c", "import time; time.sleep(1.5)"])
assert u.GetForegroundWindow() == found[0], "the game is not in front"
HOLD.write_text("rec")
try:
    sp.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-filter_complex", f"gfxcapture=hwnd={found[0]}:capture_cursor=0:max_framerate=60",
            "-t", str(seconds), "-r", "60", "-fps_mode", "cfr", "-c:v", "hevc_nvenc", "-preset", "p5", "-tune", "hq", "-rc", "vbr", "-cq", "17", "-b:v", "0", "-maxrate", "160M",
            "-bufsize", "160M", "-tag:v", "hvc1", str(target)], check=True, creationflags=sp.CREATE_NO_WINDOW)
finally:
    HOLD.unlink(missing_ok=True)
info = json.loads(sp.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,nb_frames,duration", "-of", "json", str(target)], capture_output=True, text=True).stdout)
print(target, target.stat().st_size >> 20, "MB", info["streams"][0])
cols, rows = 4, 4
sheet = ROOT / f".work/coord61/{name}_sheet.webp"
sp.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(target), "-vf", f"fps={cols*rows}/{seconds},scale=640:-2,tile={cols}x{rows}", "-frames:v", "1", "-c:v", "libwebp",
        "-quality", "86", str(sheet)], check=True)
print(sheet)
