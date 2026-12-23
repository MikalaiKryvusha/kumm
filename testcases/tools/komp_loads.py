"""How often does loading a save hang, and with how much memory left? komp_loads.py <name> <until HH:MM> [--starts 20] [--saves <folder>] [--stay]

bugs/202_komp_load_hang.md. One start after the other through Play and Continue, half a minute in the world, quit, until the clock or the number
of starts says so. The lock is taken and given back, the saves return after every start as in every run.

Every start is one line of .work/loads/<name>.txt: result, seconds, the least commit Windows had left, the most private memory of the game, faults
that LTSharpe saw in a driver, every window of the game besides its own. The first line names the pack by its receipt.
A start that does not reach the world is examined by the script: small dump, objects the engine waits for (tools/hang_gc.py), the record of LTSharpe,
the text of a message box. Then the game of this start is ended by its process id, the saves come back and the series goes on, three times at most.
--stay leaves the first such game open instead, for a look by hand.
Trigger: by hand. Work: one start each, about two minutes, two readings a second.
"""
import argparse
import ctypes as ct
import ctypes.wintypes as wt
import json
from pathlib import Path
import shutil
import subprocess
import sys
import threading
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import komp_session as session  # noqa: E402

WHO = "kumm-loads"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
home = ROOT / ".work/loads"
user, k32 = ct.WinDLL("user32"), ct.WinDLL("kernel32")
k32.OpenProcess.restype = wt.HANDLE


class Memory(ct.Structure):
    _fields_ = [("size", wt.DWORD), ("load", wt.DWORD)] + [(n, ct.c_uint64) for n in
                ("ram", "ram_free", "commit", "commit_free", "virtual", "virtual_free", "extended")]


class Counters(ct.Structure):
    _fields_ = [("size", wt.DWORD), ("faults", wt.DWORD)] + [(n, ct.c_size_t) for n in
                ("peak_set", "set", "peak_paged", "paged", "peak_other", "other", "file", "peak_file", "private")]


def commit_free():
    m = Memory(size=ct.sizeof(Memory))
    k32.GlobalMemoryStatusEx(ct.byref(m))
    return m.commit_free / 2**30, m.commit / 2**30


def private(pid):
    handle, c = k32.OpenProcess(0x1000, False, pid), Counters(size=ct.sizeof(Counters))
    if not handle:
        return 0
    k32.K32GetProcessMemoryInfo(wt.HANDLE(handle), ct.byref(c), ct.sizeof(c))
    k32.CloseHandle(wt.HANDLE(handle))
    return c.private / 2**30


def text_of(window):
    """A hanging window does not answer, so nobody waits longer than 0.2 s."""
    buffer, done = ct.create_unicode_buffer(600), ct.c_size_t()
    user.SendMessageTimeoutW(wt.HWND(window), 0x000D, 600, buffer, 2, 200, ct.byref(done))
    return buffer.value.strip()


def boxes(pid):
    """Texts of every visible window of the game that is not its own picture."""
    found = []

    @ct.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def child(window, _):
        if text := text_of(window):
            found.append(text)
        return True

    @ct.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def top(window, _):
        owner, kind = wt.DWORD(), ct.create_unicode_buffer(100)
        user.GetWindowThreadProcessId(wt.HWND(window), ct.byref(owner))
        user.GetClassNameW(wt.HWND(window), kind, 100)
        if owner.value == pid and user.IsWindowVisible(wt.HWND(window)) and kind.value != "UnrealWindow":
            found.append(f"[{kind.value}] {text_of(window)}")
            user.EnumChildWindows(wt.HWND(window), child, 0)
        return True

    user.EnumWindows(top, 0)
    return found


class Watch(threading.Thread):
    def __init__(self, folder):
        super().__init__(daemon=True)
        self.folder, self.over = folder, threading.Event()
        self.least, self.most, self.limit, self.pid, self.seen = 1e9, 0, 0, 0, []

    def run(self):
        while not self.over.wait(.5):
            free, self.limit = commit_free()
            self.least = min(self.least, free)
            if not self.pid:
                file = self.folder / "game.txt"
                self.pid = int(file.read_text().strip() or 0) if file.exists() else 0
                continue
            self.most = max(self.most, private(self.pid))
            for text in boxes(self.pid):
                if text not in self.seen:
                    self.seen.append(text)
                    print(time.strftime("%H:%M:%S"), "WINDOW", text, flush=True)


def driver_faults():
    """Lines of LTSharpe's record of this start about a fault that somebody caught."""
    record = GAME / "OblivionPerfFix-crash.txt"
    text = record.read_text("utf-8", "replace") if record.exists() else ""
    return sorted({s.split("handled fault ")[1].split(",")[0] for s in text.splitlines() if "handled fault " in s})


def one(folder, saves):
    """A process of its own: the remote refuses a second game in the process that spoke to the first one."""
    code = (f"import sys; sys.path.insert(0, {str(HERE)!r}); import komp_session as s; "
            f"s.start({str(folder)!r}, {WHO!r}, {saves!r}); s.stop({str(folder)!r})")
    began = time.time()
    with folder.with_suffix(".log").open("wb") as log:
        done = subprocess.run([sys.executable, "-B", "-X", "utf8", "-c", code], stdout=log, stderr=subprocess.STDOUT)
    return done.returncode, time.time() - began


def examine(folder, pid):
    """Everything a hang can tell, the small things only: the dump holds stacks and takes seven megabytes."""
    for name, command in (("waits.txt", [ROOT / "tools/hang_gc.py", pid]), ("dump.txt", [ROOT / "tools/hang_dump.py", pid, folder / "h.dmp"])):
        with (folder / name).open("wb") as f:
            subprocess.run([sys.executable, "-I", "-X", "utf8", *map(str, command)], stdout=f, stderr=subprocess.STDOUT, timeout=120)
    print((folder / "waits.txt").read_text("utf-8", "replace"), flush=True)


def end(folder, pid):
    """Only the game of this start, by its id. komp_run.ps1 sees the exit and puts the saves back."""
    subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True)
    for _ in range(120):
        if (folder / "verified.txt").exists() and not session.running():
            break
        time.sleep(1)
    else:
        raise SystemExit(f"the saves are not verified, look at {folder}")
    # LTSharpe keeps its record locked while the game lives and rotates it away at the next start.
    for name in ("OblivionPerfFix-crash.txt", "OblivionPerfFix.log"):
        if (GAME / name).exists():
            shutil.copy(GAME / name, folder)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("until")
    ap.add_argument("--starts", type=int, default=20)
    ap.add_argument("--saves", default=".work/save276/overlay_clean")
    ap.add_argument("--stay", action="store_true")
    args = ap.parse_args()
    home.mkdir(parents=True, exist_ok=True)
    report = home / (args.name + ".txt")

    def line(text):
        print(text, flush=True)
        with report.open("a", encoding="utf-8") as f:
            f.write(text + "\n")

    receipt = Path("D:/Games/Oblivion/Oblivion_Remastered/.komp/installation.json")
    if receipt.exists():
        data = json.loads(receipt.read_text("utf-8-sig"))
        line(f"pack {data.get('recipeId', '?')[:12]} " + " ".join(str(data.get(k)) for k in ("version", "profile", "language", "voice")))
    failed = 0
    with session.with_lock(WHO, "how often does a load hang, bug 202", 55):
        for n in range(1, args.starts + 1):
            if time.strftime("%H:%M") >= args.until:
                break
            folder = home / f"{args.name}_{n}"
            watch = Watch(folder)
            watch.start()
            code, seconds = one(folder, args.saves)
            if code and args.stay:
                watch.over.set()
                line(f"{time.strftime('%H:%M:%S')} start {n} FAILED, the game stays open, process {watch.pid}")
                raise SystemExit(1)
            if code and watch.pid and session.running():
                examine(folder, watch.pid)
                end(folder, watch.pid)
            watch.over.set()
            watch.join()
            line(f"{time.strftime('%H:%M:%S')} start {n} {'ok' if not code else 'FAILED'} {seconds:.0f} s, commit left at least {watch.least:.2f} of "
                 f"{watch.limit:.1f} GB, game at most {watch.most:.1f} GB, driver faults {driver_faults() or 'none'}, windows {watch.seen or 'none'}")
            failed += bool(code)
            if failed == 3:
                line("three starts failed, the series ends")
                break
    line(f"RESULT {args.name}: {failed} failed")


if __name__ == "__main__":
    main()
