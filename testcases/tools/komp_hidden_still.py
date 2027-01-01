"""A picture of a window that no screen shows, from a process on the same hidden desktop as the game: PrintWindow with PW_RENDERFULLCONTENT.

snap(pid, file.webp[, width]) returns (answer of Windows, width, height, share of bytes that are not black). An answer of 0 or a share near 0 is no picture.
The frame has the size of the window, 3840 x 2160 on the machine of the owner, width scales the file. [TESTED: 2026-12-23 · menu, question and world of Full EN 0.4.4 on
a hidden desktop · testcases/reports/2026-12-23_komp044_names.md]
"""
import ctypes as ct
import ctypes.wintypes as wt
from pathlib import Path
import subprocess

user, gdi = ct.WinDLL("user32"), ct.WinDLL("gdi32")
HOLD = Path(__file__).resolve().parents[2]/".work/tmp/no_snap"
for f, r, a in ((user.GetWindowDC, wt.HDC, [wt.HWND]), (gdi.CreateCompatibleDC, wt.HDC, [wt.HDC]), (gdi.CreateCompatibleBitmap, wt.HBITMAP, [wt.HDC, ct.c_int, ct.c_int]),
                (gdi.SelectObject, wt.HGDIOBJ, [wt.HDC, wt.HGDIOBJ]), (user.PrintWindow, wt.BOOL, [wt.HWND, wt.HDC, wt.UINT]),
                (gdi.GetDIBits, ct.c_int, [wt.HDC, wt.HBITMAP, wt.UINT, wt.UINT, ct.c_void_p, ct.c_void_p, wt.UINT]), (gdi.DeleteObject, wt.BOOL, [wt.HGDIOBJ]),
                (gdi.DeleteDC, wt.BOOL, [wt.HDC]), (user.ReleaseDC, ct.c_int, [wt.HWND, wt.HDC]), (user.GetClientRect, wt.BOOL, [wt.HWND, ct.POINTER(wt.RECT)])):
    f.restype, f.argtypes = r, a


class Header(ct.Structure):
    _fields_ = [("size", wt.DWORD), ("w", wt.LONG), ("h", wt.LONG), ("planes", wt.WORD), ("bits", wt.WORD), ("rest", wt.DWORD * 6)]


def window(pid):
    found = []

    @ct.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def each(h, _):
        owner = wt.DWORD()
        user.GetWindowThreadProcessId(h, ct.byref(owner))
        if owner.value == pid and user.IsWindowVisible(h) and user.GetWindowTextLengthW(h) > 5:
            found.append(h)
        return True
    user.EnumWindows(each, 0)
    return found[0]


def snap(pid, target, width=1600):
    if HOLD.exists():      # a recording in real time runs beside, PrintWindow would cost it a frame
        return 0, 0, 0, 0
    user.SetProcessDpiAwarenessContext(ct.c_void_p(-4))
    h = window(pid)
    r = wt.RECT()
    user.GetClientRect(h, ct.byref(r))
    w, t = r.right, r.bottom
    dc = user.GetWindowDC(h)
    mem = gdi.CreateCompatibleDC(dc)
    bmp = gdi.CreateCompatibleBitmap(dc, w, t)
    gdi.SelectObject(mem, bmp)
    ok = user.PrintWindow(h, mem, 3)
    head = Header(40, w, -t, 1, 32)
    data = ct.create_string_buffer(w * t * 4)
    gdi.GetDIBits(mem, bmp, 0, t, data, ct.byref(head), 0)
    gdi.DeleteObject(bmp)
    gdi.DeleteDC(mem)
    user.ReleaseDC(h, dc)
    raw = data.raw
    sample = raw[::4097]
    share = sum(b > 12 for b in sample) / max(1, len(sample))
    subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{w}x{t}", "-i", "-", "-vf", f"scale={width}:-2",
                    "-c:v", "libwebp", "-quality", "88", str(target)], input=raw, check=True)
    return ok, w, t, round(share, 3)
