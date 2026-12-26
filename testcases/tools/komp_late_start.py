"""The main thread of the game starts late, as on the slow disk of a player: does the pack come to the world all the same? KUMM bug 307.
[TESTED: 2026-12-25 · both starts with a repaired file · testcases/reports/2026-12-25_komp_late_start307.md]

  komp_late_start.py self                              the hold alone on a harmless process of ours, no game, three seconds
  komp_late_start.py guest <lock name> <version.dll> [plain,late]   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed. The given
                                                       file stands in for the installed OblivionPerfFix, two starts on the hidden desktop: `plain` as always, `late`
                                                       with the main thread held for 4 s after «fixes set up». Then the installed file is back and compared.
                                                       `installed` in place of the file: both starts with what the pack has installed, nothing is changed

🔴 Give it a repaired file. With 2.0.2 of the author the late start is a fall on purpose, house rule 46c asks for the word of Nikolai first.

obse64_loader makes the game in suspension and wakes its main thread when every loader is done. The hold takes one more suspension on that thread, so the wake-up of
the loader changes nothing until ours is given back. Nothing in the game or its folder is changed for it.
"""
from contextlib import nullcontext
import ctypes as ct
import ctypes.wintypes as wt
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import threading
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
WORK, HOLD = KUMM / ".work/late307", 4.0
IMAGE = "OblivionRemastered-Win64-Shipping.exe"
FALLS = "e5e99f95fa73de02994508ca06c39a56379baf00e7d32c8022352e6f562367e6"  # version.dll of 2.0.2
PATIENCE = 240  # seconds until the process has to be there: komp_run.ps1 keeps the saves first
LIMIT = 90  # seconds after which the hold lets go whatever happens

kernel = ct.WinDLL("kernel32", use_last_error=True)
kernel.CreateToolhelp32Snapshot.restype = kernel.OpenThread.restype = wt.HANDLE
kernel.CreateToolhelp32Snapshot.argtypes = [wt.DWORD, wt.DWORD]
kernel.OpenThread.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
for f in ("SuspendThread", "ResumeThread"):
    getattr(kernel, f).argtypes, getattr(kernel, f).restype = [wt.HANDLE], wt.DWORD
kernel.CloseHandle.argtypes = [wt.HANDLE]


class ProcessRow(ct.Structure):
    _fields_ = [("size", wt.DWORD), ("usage", wt.DWORD), ("pid", wt.DWORD), ("heap", ct.c_size_t), ("module", wt.DWORD), ("threads", wt.DWORD), ("parent", wt.DWORD),
                ("priority", wt.LONG), ("flags", wt.DWORD), ("name", wt.WCHAR * 260)]


class ThreadRow(ct.Structure):
    _fields_ = [("size", wt.DWORD), ("usage", wt.DWORD), ("tid", wt.DWORD), ("pid", wt.DWORD), ("base", wt.LONG), ("delta", wt.LONG), ("flags", wt.DWORD)]


def rows(kind, flag, first, following):
    snapshot = kernel.CreateToolhelp32Snapshot(flag, 0)
    row = kind()
    row.size = ct.sizeof(kind)
    more = first(wt.HANDLE(snapshot), ct.byref(row))
    while more:
        yield row
        more = following(wt.HANDLE(snapshot), ct.byref(row))
    kernel.CloseHandle(snapshot)


def game():
    return next((r.pid for r in rows(ProcessRow, 2, kernel.Process32FirstW, kernel.Process32NextW) if r.name == IMAGE), None)


class Late(threading.Thread):
    """Holds the first thread of a process. find() gives the pid or None, ready() says when the time of the hold begins."""

    def __init__(self, find, ready, seconds):
        super().__init__(daemon=True)
        self.find, self.ready, self.seconds, self.said = find, ready, seconds, "no process came"
        self.held = threading.Event()

    def run(self):
        end, pid = time.monotonic() + PATIENCE, None
        while not pid and time.monotonic() < end:
            pid = self.find()
            time.sleep(0.01)
        if not pid:
            return
        end = time.monotonic() + LIMIT
        # The first thread listed for a process is the one it was made with. The thread of the loader comes some milliseconds later.
        tid = next(r.tid for r in rows(ThreadRow, 4, kernel.Thread32First, kernel.Thread32Next) if r.pid == pid)
        thread = kernel.OpenThread(0x0002, False, tid)
        if not thread:
            self.said = f"thread {tid} does not open: {ct.get_last_error()}"
            return
        before = kernel.SuspendThread(thread)
        try:
            self.said = f"thread {tid} held, it was suspended {before} times before"
            self.held.set()
            while not self.ready() and time.monotonic() < end:
                time.sleep(0.02)
            time.sleep(self.seconds)
        finally:
            kernel.ResumeThread(thread)
            kernel.CloseHandle(thread)
        self.said += f", let go {self.seconds:.0f} s after the sign"


def self_test():
    """A process made in suspension and woken once, as the loader does it: with the hold it must not run before ours is given back."""
    import _winapi
    out = WORK / "self.txt"
    WORK.mkdir(parents=True, exist_ok=True)
    good = True
    for seconds in (0.0, 1.5):
        out.unlink(missing_ok=True)
        code = f"import pathlib; pathlib.Path({str(out)!r}).write_text('ran')"
        process, thread, pid, _ = _winapi.CreateProcess(sys.executable, subprocess.list2cmdline([sys.executable, "-I", "-c", code]), None, None, False, 0x4 | 0x08000000, None, None, None)
        late = Late(lambda pid=pid: pid, lambda: True, seconds)
        if seconds:
            late.start()
            assert late.held.wait(5), late.said
        kernel.ResumeThread(wt.HANDLE(thread))
        started = time.monotonic()
        while not out.exists() and time.monotonic() - started < 8:
            time.sleep(0.02)
        took = time.monotonic() - started
        ok = out.exists() and (took >= seconds - 0.1 if seconds else took < 1.4)
        good &= ok
        print("PASS" if ok else "FAIL", f"hold {seconds} s: the process ran after {took:.2f} s", late.said if seconds else "")
        _winapi.WaitForSingleObject(process, 5000)
        _winapi.CloseHandle(process)
        _winapi.CloseHandle(thread)
    out.unlink(missing_ok=True)
    return good


def inside(name):
    """On the hidden desktop."""
    import json
    import komp_session as session
    import turn
    win = turn.GAME / "OblivionRemastered/Binaries/Win64"
    log, folder = win / "OblivionPerfFix.log", WORK / "runs" / name
    language, began = json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"], time.time()
    dumps = set((win / "ue4ss").glob("crash_*.dmp"))

    def text():
        fresh = log.is_file() and log.stat().st_mtime > began - 1
        return log.read_text("utf8", "replace") if fresh else ""

    def check(what, ok, *facts):
        session.say("PASS" if ok else "FAIL", name, what, *facts)

    late = Late(game, lambda: "fixes set up in" in text(), HOLD)
    if name.startswith("late"):
        late.start()
    try:
        session.start(folder, os.environ["KOMP_LATE_WHO"], turn.SAVES["full", language], language)
        from komp_live import Live
        live = Live(folder)
        live.ready()
        time.sleep(20)
        live.still("world", 1920)
        check("L1 the world is there", True, folder / "world.webp")
    finally:
        said = text()
        if folder.exists():
            session.stop(folder)
            shutil.copy2(log, folder / log.name)
    delay = re.search(r"at its registration \((\d+) ms after this DLL started\)", said)
    delay = int(delay[1]) if delay else -1
    check("L2 the main thread began", delay >= HOLD * 1000 if name.startswith("late") else 0 <= delay < 1500, f"{delay} ms after the set-up.", late.said if name.startswith("late") else "")
    new = sorted(p.name for p in set((win / "ue4ss").glob("crash_*.dmp")) - dumps)
    check("L3 no dump of UE4SS", not new, *new)
    check("L4 no fault in the log of OblivionPerfFix", "[crash] ACCESS" not in said)
    check("L5 the repair of the clouds works", "[clouds] the game's cloud material found" in said)


def guest(who, dll, parts="plain,late"):
    import turn
    from komp_swap import swapped
    os.environ["KOMP_LATE_WHO"] = turn.WHO = who
    turn.mine()
    installed = turn.GAME / "OblivionRemastered/Binaries/Win64/version.dll"
    body = installed.read_bytes() if dll == "installed" else Path(dll).read_bytes()
    assert hashlib.sha256(body).hexdigest() != FALLS, "2.0.2 of the author, a late start with it falls: house rule 46c"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%H%M")
    with nullcontext() if dll == "installed" else swapped({installed: body}, WORK / "kept"):
        for part in parts.split(","):
            output = WORK / f"{part}_{stamp}.out"
            code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside",
                                   f"{part}_{stamp}"]).returncode
            found = output.read_text("utf8", "replace")
            print("\n".join(x for x in found.splitlines() if re.search(r" (PASS|FAIL) |Error|no start", x)), "\nexit", code)
            if code or " FAIL " in found:
                print("stopped after", part)
                break


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "self":
        raise SystemExit(0 if self_test() else 1)
    if step not in ("guest", "inside"):
        raise SystemExit(__doc__)
    {"guest": guest, "inside": inside}[step](*rest)
