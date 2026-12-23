"""Bugs 277 and 278 on the screen: komp054_window.py <launcher.exe> <out.mp4>

Opens the launcher in a storm, sends it to the taskbar and back four times and records the screen at 60 frames a second. Then it counts, in the
frames where the logo is there, how often a button is not: a hole. And how long the picture beside the logo stands still after each return.
The window comes to the front, so only when Nikolai expects it. It stays open at the end. Work: 20 s and the reading of one film.
"""
import ctypes as ct
import os
from pathlib import Path
import subprocess
import sys
import time

import numpy as np

exe, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
user = ct.WinDLL("user32")
user.SetProcessDpiAwarenessContext(ct.c_void_p(-4))
app = subprocess.Popen([exe], env=dict(os.environ, KRINIK_LAUNCHER_SNOW="2026-12-23;5;storm"))
time.sleep(5)
found = []


@ct.WINFUNCTYPE(ct.c_bool, ct.c_void_p, ct.c_void_p)
def each(window, _):
    pid = ct.c_ulong()
    user.GetWindowThreadProcessId(ct.c_void_p(window), ct.byref(pid))
    r = (ct.c_long * 4)()
    user.GetWindowRect(ct.c_void_p(window), r)
    if pid.value == app.pid and user.IsWindowVisible(ct.c_void_p(window)) and r[2] - r[0] > 800:
        found.append((window, tuple(r)))
    return True


user.EnumWindows(each, None)
assert found, "no window"
window, (left, top, right, bottom) = found[0]
w, h = (right - left) // 2 * 2, (bottom - top) // 2 * 2
film = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"ddagrab=framerate=60:offset_x={left}:offset_y={top}:video_size={w}x{h}:draw_mouse=0",
                         "-t", "11", "-vf", "hwdownload,format=bgra,scale=iw/3:ih/3:flags=neighbor", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12", "-pix_fmt", "yuv420p", out])
time.sleep(1.5)
for _ in range(4):
    user.ShowWindow(ct.c_void_p(window), 6)
    time.sleep(1.1)
    user.ShowWindow(ct.c_void_p(window), 9)
    time.sleep(1.1)
film.wait()
W, H = w // 3 // 2 * 2, h // 3 // 2 * 2
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", out, "-vf", f"scale={W}:{H}:flags=neighbor", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
last = frames[-1]
box = lambda x0, y0, x1, y1: (slice(int(y0 * H), int(y1 * H)), slice(int(x0 * W), int(x1 * W)))
logo, buttons = box(.09, .10, .27, .17), [box(.04, .895, .155, .935), box(.70, .86, .95, .92), box(.90, .045, .97, .075)]
off = lambda f, b: float(np.abs(f[b] - last[b]).mean())
here = [off(f, logo) < 9 for f in frames]
holes = [i for i, f in enumerate(frames) if here[i] and any(off(f, b) > 12 for b in buttons)]
sky = box(.36, .02, .78, .13)
waits = []
for i in range(1, len(frames)):
    if here[i] and not here[i - 1]:
        n = i + 1
        while n < len(frames) - 1 and np.abs(frames[n][sky] - frames[n - 1][sky]).max() < 6:
            n += 1
        waits.append(round((n - i) / 60 * 1000))
print(f"{len(frames)} frames, the window is there in {sum(here)}, with a hole in the place of a button: {len(holes)} {holes[:12]} · returns {len(waits)}, the snow moves after {waits} ms · pid {app.pid}")
