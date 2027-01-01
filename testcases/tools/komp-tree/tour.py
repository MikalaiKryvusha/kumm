"""Many 4K stills by one operation of the run: SEAT=seat python tour.py RUN N PREFIX VIEWS.txt TX TY TZ [STEP ms]

VIEWS.txt: one view a line, NAME X Y Z [UP [AX AY]], Z as g170 is above the ground, UP is how far above the foot of the tree it looks (500), AX AY the
point it looks at when that is not the trunk.
X and Y with a sign and a tilde, ~+900, count from the tree. tour.lua moves the camera, ffmpeg films the window, the cuts between the
views are found in the film and the last frame before each cut is the still, .work/plays/RUN/PREFIXNAME.webp. Prints the next operation.
"""
import ctypes as c
import ctypes.wintypes as wt
import os
import json
import subprocess as sp
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path("D:/work/ai_sandbox/KUMM")


def cut(film, step, names, out, prefix):
    """The stills out of the film, in a process of its own: the next place is filmed meanwhile."""
    raw = sp.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", film, "-vf", "scale=96:54", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    g = np.frombuffer(raw, np.uint8).reshape(-1, 54, 96).astype(int)
    jump = np.abs(np.diff(g, axis=0)).mean((1, 2))
    every = step/100      # frames of one view
    # The first cut is the one that explains the later ones best: a comb of cuts, one view apart.
    best = max(range(0, max(1, len(jump)-int(every*(len(names)-1)))),
               key=lambda s: sum(jump[max(0, int(s+i*every)-1):int(s+i*every)+2].max() for i in range(len(names)) if int(s+i*every) < len(jump)))
    at = {min(len(g)-1, int(best+1+(i+1)*every)-3): name for i, name in enumerate(names)}
    # One expression of ffmpeg takes about fifty terms, 120 views of one film gave no still at all.
    frames = sorted(at)
    for first in range(0, len(frames), 40):
        part = frames[first:first+40]
        sp.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", film, "-vf", "select='" + "+".join(f"eq(n,{k})" for k in part) + "'", "-fps_mode", "passthrough",
                "-f", "image2", "-c:v", "libwebp", "-quality", "92", f"{out}/{prefix}cut%02d.webp"], check=True)
        for i, k in enumerate(part, 1):
            Path(f"{out}/{prefix}cut{i:02d}.webp").replace(f"{out}/{prefix}{at[k]}.webp")
    Path(film).unlink()
    Path(f"{out}/{prefix}done.txt").write_text(f"first cut {best} jump {jump[best]:.1f}", "utf8")


if sys.argv[1] == "cut":
    sys.exit(cut(*json.loads(sys.argv[2])))
run, n, prefix, file = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4])
tx, ty, tz = map(float, sys.argv[5:8])
step = int(sys.argv[8]) if len(sys.argv) > 8 else 2000
OUT, TMP = ROOT/".work/plays"/run, ROOT/".work/tmp"
env = {**os.environ, "TEMP": str(TMP), "TMP": str(TMP)}
names, parts = [], [str(step)]
for row in file.read_text("utf8").splitlines():
    if not row.strip():
        continue
    p = row.split()
    x, y = (base+float(v[1:]) if v[0] == "~" else float(v) for v, base in ((p[1], tx), (p[2], ty)))
    names.append(p[0])
    at = p[5:7] if len(p) > 6 else (f"{tx:.0f}", f"{ty:.0f}")
    parts.append(f"{x:.0f} {y:.0f} {p[3]} {at[0]} {at[1]} {tz+float(p[4] if len(p) > 4 else 500):.0f}")

u = c.WinDLL("user32")
u.SetProcessDpiAwarenessContext(c.c_void_p(-4))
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
if u.GetForegroundWindow() != found[0]:      # Windows gives the front only after an input, an unused key goes first
    u.keybd_event(0x87, 0, 0, 0)
    u.keybd_event(0x87, 0, 2, 0)
    u.SetForegroundWindow(found[0])
    time.sleep(1)
assert u.GetForegroundWindow() == found[0], "the game is not in front"
film, hold = TMP/f"{prefix}tour.mkv", TMP/"no_snap"
hold.write_text("tour")
seconds = 4 + (len(names)+1)*step/1000
try:
    rec = sp.Popen(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y", "-filter_complex", f"gfxcapture=hwnd={found[0]}:capture_cursor=0:max_framerate=10",
                    "-t", str(seconds), "-r", "10", "-fps_mode", "cfr", "-c:v", "hevc_nvenc", "-preset", "p5", "-tune", "hq", "-rc", "vbr", "-cq", "10", "-b:v", "0", "-maxrate", "400M", "-bufsize", "400M", str(film)],
                   creationflags=sp.CREATE_NO_WINDOW)
    time.sleep(1)
    said = sp.run([sys.executable, "-B", "-X", "utf8", str(ROOT/"testcases/tools/komp-scene/trial/lua_once.py"), run, n, str(ROOT/"testcases/tools/komp-tree/tour.lua"), ";".join(parts)],
                  capture_output=True, text=True, encoding="utf8", env=env, cwd=ROOT)
    rec.wait()
finally:
    hold.unlink(missing_ok=True)
if said.returncode or "FAULT" in said.stdout:
    sys.exit(said.stdout[-900:]+said.stderr[-900:])
if not os.environ.get("KEEP_FILM"):      # portraits.py reads the film itself
    sp.Popen([sys.executable, "-B", "-X", "utf8", __file__, "cut", json.dumps([film.as_posix(), step, names, OUT.as_posix(), prefix])], creationflags=sp.CREATE_NO_WINDOW)
print(said.stdout.strip().splitlines()[-1])
