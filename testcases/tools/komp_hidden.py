"""Run a stand on a desktop of its own: its windows never appear on the owner's screen and never take his keyboard. [TESTED: 2026-12-23 · Fixed 0.4.4 started, loaded a save and quit there · testcases/reports/2026-12-23_komp044_names.md]

komp_hidden.py <output file> <program> [arguments]

[OWNER] 23 December 2026 19:38 Minsk · «работай на отдельном экране» · «мне нужен тоже монитор, чтобы интервью пройти».

CreateDesktop makes a second Windows desktop in the same session. A process started there keeps all its windows there, its children too: the runner, the
launcher, the game. Real keys and clicks do not reach it, so only cases of the remote fit. The desktop is gone when its last process has ended.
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


def run(output, command, env=None):
    import msvcrt
    user, kernel = ct.WinDLL("user32", use_last_error=True), ct.WinDLL("kernel32", use_last_error=True)
    user.CreateDesktopW.restype = wt.HANDLE
    user.CreateDesktopW.argtypes = [wt.LPCWSTR, ct.c_void_p, ct.c_void_p, wt.DWORD, wt.DWORD, ct.c_void_p]
    kernel.CreateProcessW.argtypes = [wt.LPCWSTR, wt.LPWSTR, ct.c_void_p, ct.c_void_p, wt.BOOL, wt.DWORD, ct.c_void_p, wt.LPCWSTR, ct.POINTER(Startup), ct.POINTER(Process)]
    kernel.WaitForSingleObject.argtypes = [wt.HANDLE, wt.DWORD]
    kernel.GetExitCodeProcess.argtypes = [wt.HANDLE, ct.POINTER(wt.DWORD)]
    name = "Komp" + uuid.uuid4().hex[:12]
    desktop = user.CreateDesktopW(name, None, None, 0, 0x1ff, None)
    if not desktop:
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
    Path(sys.argv[1]).parent.mkdir(parents=True, exist_ok=True)
    result = run(sys.argv[1], sys.argv[2:])
    print("exit", result)
    raise SystemExit(result)
