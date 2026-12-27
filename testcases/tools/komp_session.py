"""One guarded game session for a case runner: lock, start through Play, the world, quit, saves verified. Import it.

  with_lock(who, what, minutes)   context: takes the machine lock or stops, releases it only when no game is left running
  start(folder, who, saves=None, lang='ru', enter=True)  komp_run.ps1 in the background and komp_enter.py, returns with the hero in the world
  stop(folder)                    quit, wait until komp_run.ps1 has put every save back
  running()                       is any game process alive

A runner puts its files into the closed game before start() and takes them out after stop(). When a case fails the game
stays open for a look and the lock stays taken: finish by hand with the runner's own stop command.
Used by komp-souls/souls.py and komp-combat/run.py. [NOT-TESTED as a module, the same steps ran in souls.py on 22 December]
"""
from contextlib import contextmanager
from pathlib import Path
import subprocess
import sys
import time

TOOLS = Path(__file__).resolve().parent
LOCK = ["node", "D:/work/ai_sandbox/_tools/machine-lock.mjs"]


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def running():
    # The table form of tasklist cuts the name to 25 characters and hides the game.
    out = subprocess.run(["tasklist", "/NH", "/FO", "CSV", "/FI", "IMAGENAME eq OblivionRemastered-Win64-Shipping.exe"], capture_output=True).stdout
    return b"Shipping.exe" in out


def take_lock(who, what, minutes):
    """Only exit 3 means contention. Preserve file errors for the coordinator."""
    taken = subprocess.run([*LOCK, "take", "--who", who, "--what", what, "--minutes", str(minutes)], capture_output=True, text=True, encoding="utf8")
    line = taken.stdout.strip()
    if taken.returncode == 3:
        raise SystemExit(line or "machine lock busy")
    if taken.returncode or not line.startswith((f"TAKEN {who} ", f"EXTENDED {who} ")):
        detail = taken.stderr.strip() or line or "missing acknowledgement"
        raise SystemExit(f"cannot acquire machine lock (exit {taken.returncode}): {detail}")
    say(line)


@contextmanager
def with_lock(who, what, minutes):
    take_lock(who, what, minutes)
    try:
        yield
    finally:
        if running():
            say("THE GAME IS STILL OPEN, the lock stays with", who)
        else:
            subprocess.run([*LOCK, "release", "--who", who], check=True)


def start(folder, who, saves=None, lang="ru", enter=True):
    """enter=False comes back as soon as the process is there, for cases of the title and the main menu."""
    folder = Path(folder)
    if running() or folder.exists():
        raise SystemExit("the game runs or the run name is taken")
    folder.parent.mkdir(parents=True, exist_ok=True)
    command = ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(TOOLS / "komp_run.ps1"), "-Name", folder.name,
               "-Who", who, "-Out", folder.parent.as_posix()]
    if saves:
        command += ["-Overlay", str(saves)]
    output = folder.with_suffix(".out.txt")
    with output.open("wb") as f:
        # Its own process group: putting the saves back has to outlive this script.
        guard = subprocess.Popen(command, stdout=f, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    for _ in range(120):
        if (folder / "game.txt").exists() and (folder / "game.txt").read_text().strip():
            break
        if guard.poll() is not None:
            raise SystemExit("no start: " + output.read_text("utf8", "replace"))
        time.sleep(1)
    if enter:
        subprocess.run([sys.executable, "-X", "utf8", str(TOOLS / "komp_enter.py"), str(folder), lang], check=True)


def crash_window(folder):
    """House rule 9: the report window of a game of this run goes at once, by its number. On 23 December it held up another seat for eleven minutes."""
    began = (Path(folder) / "game.txt").stat().st_mtime
    command = (f"Get-Process CrashReportClient -ErrorAction SilentlyContinue | Where-Object {{ ([DateTimeOffset]$_.StartTime).ToUnixTimeSeconds() -ge {int(began)} }} | "
               "ForEach-Object { Stop-Process -Id $_.Id -Force; $_.Id }")
    for pid in subprocess.run(["powershell.exe", "-NoProfile", "-Command", command], capture_output=True, text=True).stdout.split():
        say("окно отчёта о падении закрыто, PID", pid)


def stop(folder):
    folder = Path(folder)
    if running():
        sys.path.insert(0, str(TOOLS))
        from komp_live import scene
        say("quit", scene.send("quit"))
    for _ in range(90):
        if (folder / "verified.txt").exists() and not running():
            break
        time.sleep(1)
    else:
        raise SystemExit("the saves are not verified, look at " + str(folder))
    crash_window(folder)
    say(*((folder / n).read_text("utf-16" if (folder / n).read_bytes()[:2] == b"\xff\xfe" else "utf-8-sig").strip() for n in ("exit.txt", "verified.txt")))
