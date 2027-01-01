"""Run a stand on a desktop of its own: its windows never appear on the owner's screen and never take his keyboard. [TESTED: 2026-12-23 · Fixed 0.4.4 started, loaded a save and quit there · testcases/reports/2026-12-23_komp044_names.md]

komp_hidden.py <output file> <program> [arguments]
komp_hidden.py --join <lock name> <output file> <program> [arguments]   on the hidden desktop my game still stands on, after a stand that stopped with it
                                                              open. Refused unless the machine lock carries that name, two sessions share this machine

[OWNER] 23 December 2026 19:38 Minsk · «работай на отдельном экране» · «мне нужен тоже монитор, чтобы интервью пройти».

CreateDesktop makes a second Windows desktop in the same session. A process started there keeps all its windows there, its children too: the runner, the
launcher, the game. Real keys and clicks do not reach it, so only cases of the remote fit. The desktop is gone when its last process has ended.
No cost of the video card here: PresentMon gives MsGPUBusy 0 on this desktop, the frame follows the processor, and equal settings differed by 4.9 ms on
24 December 2026, .work/sliders8, by 5.6 ms in komp-foliage/series.py. A price of graphics is taken with the game in front.
KOMP_FRONT=1 in the environment runs the same stand on the visible desktop, for a film in real time: gfxcapture sees no window of a hidden one. Only while the
screen is ours, house rule 16. The pictures of play.py stay those of PrintWindow. [NOT-TESTED]
Prints the exit code, everything the program writes goes to the output file. Stills: komp_hidden_still.py, from a process on the same desktop. HighResShot of the game wrote no file.
"""
import ctypes as ct
import ctypes.wintypes as wt
import os
from pathlib import Path
import subprocess
import sys
import uuid


class Startup(ct.Structure):
    _fields_ = [("cb", wt.DWORD), ("reserved", wt.LPWSTR), ("desktop", wt.LPWSTR), ("title", wt.LPWSTR), *((n, wt.DWORD) for n in ("x", "y", "w", "h", "cx", "cy", "fill", "flags")),
                ("show", wt.WORD), ("cb2", wt.WORD), ("reserved2", ct.c_void_p), ("stdin", wt.HANDLE), ("stdout", wt.HANDLE), ("stderr", wt.HANDLE)]


class Process(ct.Structure):
    _fields_ = [("process", wt.HANDLE), ("thread", wt.HANDLE), ("pid", wt.DWORD), ("tid", wt.DWORD)]


def standing(who):
    """The name of the one hidden desktop that is alive, for the owner of the lock."""
    lock = subprocess.run(["node", "D:/work/ai_sandbox/_tools/machine-lock.mjs", "status"], capture_output=True, text=True, encoding="utf8").stdout
    if not lock.startswith(f"BUSY {who} "):
        raise SystemExit("this game is not yours: " + lock.strip())
    user, names = ct.WinDLL("user32", use_last_error=True), []
    user.GetProcessWindowStation.restype = wt.HANDLE
    user.EnumDesktopsW.argtypes = [wt.HANDLE, ct.c_void_p, wt.LPARAM]
    each = ct.WINFUNCTYPE(wt.BOOL, wt.LPWSTR, wt.LPARAM)(lambda name, _: names.append(name) or True)
    user.EnumDesktopsW(user.GetProcessWindowStation(), each, 0)
    ours = [n for n in names if n.startswith("Komp") and len(n) == 16]
    if len(ours) > 1:       # a start that fell leaves a process on its desktop, KUMM bug 304. The game stands where its window is
        user.OpenDesktopW.restype, user.OpenDesktopW.argtypes = wt.HANDLE, [wt.LPCWSTR, wt.DWORD, wt.BOOL, wt.DWORD]
        user.EnumDesktopWindows.argtypes, user.CloseDesktop.argtypes = [wt.HANDLE, ct.c_void_p, wt.LPARAM], [wt.HANDLE]
        user.GetWindowThreadProcessId.argtypes = [wt.HWND, ct.POINTER(wt.DWORD)]
        table = subprocess.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq OblivionRemastered-Win64-Shipping.exe"], capture_output=True).stdout
        games = {int(x.split(b'","')[1]) for x in table.splitlines() if x.startswith(b'"Oblivion')}

        def holds(name):
            found, desk = set(), user.OpenDesktopW(name, 0, False, 0x41)

            def visit(window, _):
                pid = wt.DWORD()
                user.GetWindowThreadProcessId(window, ct.byref(pid))
                found.add(pid.value)
                return True
            call = ct.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)(visit)
            user.EnumDesktopWindows(desk, call, 0)
            user.CloseDesktop(desk)
            return bool(found & games)
        ours = [n for n in ours if holds(n)]
    if len(ours) != 1:
        raise SystemExit(f"{len(ours)} hidden desktops: {ours}")
    return ours[0]


def run(output, command, env=None, name=None):
    """name: a desktop that exists already."""
    import msvcrt
    user, kernel = ct.WinDLL("user32", use_last_error=True), ct.WinDLL("kernel32", use_last_error=True)
    user.CreateDesktopW.restype = wt.HANDLE
    user.CreateDesktopW.argtypes = [wt.LPCWSTR, ct.c_void_p, ct.c_void_p, wt.DWORD, wt.DWORD, ct.c_void_p]
    kernel.CreateProcessW.argtypes = [wt.LPCWSTR, wt.LPWSTR, ct.c_void_p, ct.c_void_p, wt.BOOL, wt.DWORD, ct.c_void_p, wt.LPCWSTR, ct.POINTER(Startup), ct.POINTER(Process)]
    kernel.WaitForSingleObject.argtypes = [wt.HANDLE, wt.DWORD]
    kernel.GetExitCodeProcess.argtypes = [wt.HANDLE, ct.POINTER(wt.DWORD)]
    if not name and os.environ.get("KOMP_FRONT") == "1":     # the visible desktop, for a recording in real time
        name = "Default"
    if not name:
        name = "Komp" + uuid.uuid4().hex[:12]
        if not user.CreateDesktopW(name, None, None, 0, 0x1ff, None):
            raise ct.WinError(ct.get_last_error())
    with open(output, "wb") as out, open(os.devnull, "rb") as nothing:
        for f in (out, nothing):
            os.set_inheritable(f.fileno(), True)
        to, frm = msvcrt.get_osfhandle(out.fileno()), msvcrt.get_osfhandle(nothing.fileno())
        start = Startup(cb=ct.sizeof(Startup), desktop="WinSta0" + chr(92) + name, flags=0x100, stdin=frm, stdout=to, stderr=to)
        made = Process()
        block = "".join(f"{k}={v}\0" for k, v in {**os.environ, **(env or {}), "KOMP_HIDDEN": "1"}.items()) + "\0"
        line = ct.create_unicode_buffer(subprocess.list2cmdline(command))
        # CREATE_NO_WINDOW, a console window would need a desktop heap of its own. CREATE_UNICODE_ENVIRONMENT for the block.
        if not kernel.CreateProcessW(None, line, None, None, True, 0x08000000 | 0x400, ct.create_unicode_buffer(block, len(block) + 1), None, ct.byref(start), ct.byref(made)):
            raise ct.WinError(ct.get_last_error())
        kernel.WaitForSingleObject(made.process, 0xffffffff)
        code = wt.DWORD()
        kernel.GetExitCodeProcess(made.process, ct.byref(code))
    return code.value


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    who = sys.argv[2] if sys.argv[1] == "--join" else None
    output, *command = sys.argv[3 if who else 1:]
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    result = run(output, command, name=standing(who) if who else None)
    print("exit", result)
    raise SystemExit(result)
