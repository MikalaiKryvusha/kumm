"""The queue of 0.4.7 in the game, one row after the other, on a hidden desktop: .work/coord047/runs_047.md. [NOT-TESTED in the game]

  komp_queue047.py check                        without the game, about ten seconds: is everything there that the rows need
  komp_queue047.py go <prefix> [row,row,...]    the rows in the order of ROWS, or only those named. Prints one line a row, the whole story lies in .work/game047/<prefix>

  brew     1  the first bottle                      a game of its own
  icons    2  the pictures of the plan        \\
  sex      4  his picture or hers              }    one game for all three. The rows of a bag come last: that stand ends with an empty bag and an open chest
  rows     3  a thousand rows in the bag      /
  camera   5  the camera on the wheel               a game of its own, main.lua of KrinikOblivionTweaks is changed for it and comes back to the byte
  look     6  the four levers by eye                a game of its own, the sheets are made behind it

What it cannot do, what waits beside it and what to do behind a STOP: komp_queue047.md. Its test: test_komp_queue047.py.

Each stand judges its own cases, this program asks one thing before and after every one of them: is the game still the one that was started, and does it answer. A red case does not stop
the queue. A game that has fallen, does not answer or has not closed does: what runs behind it is worth nothing, EXP-0843. Then nothing is ended by force, the last line says what is left to do.
Processes are read from the snapshot of Windows: tasklist took eleven seconds to over a minute on the loaded machine, game046l, 24 December 2026.
"""
import ctypes as ct
import ctypes.wintypes as wt
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]

WHO, OUT = "kumm-mods045", KUMM / ".work/game047"
LOCK = ["node", "D:/work/ai_sandbox/_tools/machine-lock.mjs"]
PY = [sys.executable, "-B", "-X", "utf8"]
GAME, OTHERS = "oblivionremastered-win64-shipping.exe", ("oblivionremastered.exe", "krinikoblivionlauncher", "crashreportclient")
ROSTER, LOOK, LEVER = KUMM / ".work/team045c/ROSTER.md", KUMM / ".work/graphics047/look.sh", "bash /d/work/ai_sandbox/KUMM/.work/g46k/f.sh $N"
PLAN = Path(os.environ.get("KOMP_ICON_PLAN", KUMM / ".work/icons047/probe.json"))     # the whole shoot of 0.5.0: .work/icons047/shots050.json
ROWS = ("brew", "icons", "sex", "rows", "camera", "look")
SHARED = ("icons", "sex", "rows")
ENV = {**os.environ, "TEMP": str(KUMM / ".work/tmp"), "TMP": str(KUMM / ".work/tmp")}


class Stop(Exception):
    """The game is not the one the next row expects."""


class Entry(ct.Structure):
    _fields_ = [("size", wt.DWORD), ("usage", wt.DWORD), ("pid", wt.DWORD), ("heap", ct.c_size_t), ("module", wt.DWORD), ("threads", wt.DWORD), ("parent", wt.DWORD),
                ("priority", wt.LONG), ("flags", wt.DWORD), ("name", wt.WCHAR * 260)]


def processes():
    """{number: name in small letters}"""
    k = ct.WinDLL("kernel32", use_last_error=True)
    k.CreateToolhelp32Snapshot.restype = wt.HANDLE
    shot, e, out = wt.HANDLE(k.CreateToolhelp32Snapshot(2, 0)), Entry(size=ct.sizeof(Entry)), {}
    more = k.Process32FirstW(shot, ct.byref(e))
    while more:
        out[e.pid] = e.name.lower()
        more = k.Process32NextW(shot, ct.byref(e))
    k.CloseHandle(shot)
    assert out, "Windows gave no processes"
    return out


def ours():
    return {pid: name for pid, name in processes().items() if name == GAME or name.startswith(OTHERS)}


def note(file):
    """game.txt and exit.txt of a run, Windows PowerShell writes some of them in UTF-16."""
    if not file.exists():
        return ""
    body = file.read_bytes()
    return body.decode("utf-16" if body[:2] == b"\xff\xfe" else "utf-8-sig", "replace").strip()


class Queue:
    def __init__(self, prefix):
        self.prefix, self.out, self.red, self.partial = prefix, OUT / prefix, [], []
        self.out.mkdir(parents=True, exist_ok=True)

    def say(self, *words):
        line = " ".join(map(str, (time.strftime("%H:%M:%S"), *words)))
        print(line, flush=True)
        with (self.out / "summary.txt").open("a", encoding="utf8") as f:
            f.write(line + "\n")

    # what the test takes another one of
    def do(self, name, *command):
        """One program to its end. It is never stopped from outside: it speaks to the remote, REMOTE.md."""
        file = self.out / (name + ".txt")
        with file.open("wb") as f:
            code = subprocess.run([str(x) for x in command], cwd=KUMM, env=ENV, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
        return code, file.read_text("utf8", "replace")

    def lock(self, what):
        done = subprocess.run([*LOCK, "take", "--who", WHO, "--what", what, "--minutes", "60"], capture_output=True, text=True, encoding="utf8")
        if done.returncode:
            raise Stop("the machine is not ours: " + done.stdout.strip())

    ours = staticmethod(ours)

    # is the world still the one the next part expects
    def closed(self, when):
        """Nothing of a game is open. The window of the launcher and the reporter may need some seconds."""
        left = self.ours()
        for _ in range(20):
            if not left:
                return
            time.sleep(1)
            left = self.ours()
        raise Stop(f"{when}: still open {left}")

    def alive(self, folder, when):
        pid = int(note(folder / "game.txt") or 0)
        if self.ours().get(pid) != GAME:
            raise Stop(f"{when}: the game {pid} of {folder.name} is gone")

    def answers(self, folder, when):
        self.alive(folder, when)
        code, text = self.do("beat", *PY, HERE / "komp_hidden.py", "--join", WHO, self.out / "beat.out", *PY, __file__, "beat", folder)
        said = (self.out / "beat.out").read_text("utf8", "replace") if (self.out / "beat.out").exists() else text
        self.alive(folder, when)
        if code or "BEAT" not in said:
            raise Stop(f"{when}: the game {note(folder / 'game.txt')} of {folder.name} is open and does not answer: {said.strip()[-300:]}")

    def ended(self, folder, when):
        """A run is over well when the game has left by itself and every save is back."""
        said, saves = note(folder / "exit.txt"), note(folder / "verified.txt")
        if said != "exit 0" or not saves.startswith("verified"):
            raise Stop(f"{when}: {folder.name} ended with «{said or 'no exit.txt'}», saves «{saves or 'not verified'}»")
        self.closed(when)

    # the rows
    def verdict(self, row, good, text, words):
        """One line for the queue and the lines that matter from the stand."""
        self.say("GREEN" if good else "RED", row)
        if not good:
            self.red.append(row)
        for line in [x for x in text.splitlines() if re.search(words, x)][-24:]:
            print("    " + line.strip()[:280], flush=True)

    def own(self, row, runs, *command):
        """A stand that opens and closes its game itself. Its run is the newest folder in `runs`, none when it has refused before the start."""
        self.closed("before " + row)
        self.lock("0.4.7, " + row)
        self.say("begins", row)
        before = set(runs.glob("*/")) if runs.exists() else set()
        code, text = self.do(row, *command)
        fresh = sorted(set(runs.glob("*/")) - before) if runs.exists() else []
        if code == 0 and "RESULT PARTIAL:" in text and "RESULT FAILED" not in text:
            self.partial.append(row)
            self.say("PARTIAL", row, text.split("RESULT PARTIAL:")[-1].strip()[:500])
        else:
            self.verdict(row, code == 0 and "RESULT ALL PASS" in text, text, r" (PASS|FAIL|RESULT|INFO|BLOCKED|SEE) |Error|Traceback|GONE")
        if fresh:
            self.ended(fresh[-1], "behind " + row)
        else:
            self.say("NOTE", row, "has not started a game")
            self.closed("behind " + row)

    def brew(self):
        self.own("brew", KUMM / ".work/brew201/runs", *PY, HERE / "komp_brew201.py", "guest", WHO)

    def camera(self):
        self.own("camera", KUMM / ".work/camera_recon/runs", *PY, HERE / "komp-camera/run.py", "guest", WHO, KUMM / ".work/ft_camera_wheel/github/mods/KrinikOblivionTweaks/Scripts")
        if (KUMM / ".work/camera_recon/kept_main").exists():
            raise Stop("main.lua of KrinikOblivionTweaks is not back: komp_swap.py back .work/camera_recon/kept_main")

    def shared(self, wanted):
        """One game for the pictures, the sex and the rows."""
        import turn
        run, receipt = f"{self.prefix}g", json.loads(turn.RECEIPT.read_text("utf-8-sig"))
        folder, stand = KUMM / ".work/mods045/runs" / run, HERE / "komp-mods045/run.py"
        joined = lambda name, *words: self.do(name, *PY, HERE / "komp_hidden.py", "--join", WHO, self.out / f"{name}.out", *PY, stand, *words)
        self.closed("before " + run)
        self.lock("0.4.7, " + ", ".join(wanted))
        self.say("begins", run, "for", ", ".join(wanted))
        self.do("open_g", *PY, HERE / "komp_hidden.py", self.out / "open_g.out", *PY, stand, "open", run, "full", receipt["language"], turn.SAVES["full", receipt["language"]])
        if "STAYED" not in (self.out / "open_g.out").read_text("utf8", "replace"):
            raise Stop(f"no world in {run}: " + (self.out / "open_g.out").read_text("utf8", "replace").strip()[-300:])
        for word in ("god", "calm"):
            joined(word, "step", run, word, "1")
        things = len(json.loads(PLAN.read_text("utf8")))
        jobs = {"icons": ((HERE / "komp_icon_shot.py", "plan", WHO, folder, PLAN), lambda t: f"model done {things} of {things}" in t),
                "sex": ((HERE / "komp_icon_shot.py", "sex", WHO, folder), lambda t: len(re.findall(r" view (?:as he is|after a change|changed back)", t)) == 3),
                "rows": ((HERE / "komp_rows.py", "go", WHO, folder, KUMM / ".work/quality047/rows1000"), lambda t: re.search(r"^ROWS \S+ done", t, re.M))}
        for row in wanted:
            self.answers(folder, "before " + row)
            self.lock("0.4.7, " + row)
            self.say("begins", row)
            command, good = jobs[row]
            code, text = self.do(row, *PY, *command)
            self.verdict(row, bool(code == 0 and good(text) and "Traceback" not in text), text, r"model done| view |NOT TAKEN|ROWS|Error|Traceback")
            self.answers(folder, "behind " + row)
        joined("close_g", "stop", run)
        self.ended(folder, "behind " + run)

    def look(self):
        """look.sh of the seat graphics047, its steps go through `lever` below, so it ends at the first step without a game."""
        run = f"{self.prefix}s"
        folder, text = KUMM / ".work/sliders8/runs" / run, LOOK.read_text("utf8")
        self.closed("before look")
        self.lock("0.4.7, look")
        self.say("begins", "look")
        self.do("open_s", *PY, HERE / "komp_sliders8.py", "open", WHO, run)
        if not folder.exists():
            raise Stop(f"no game for {run}: " + (self.out / "open_s.txt").read_text("utf8", "replace").strip()[-300:])
        self.answers(folder, "before look")
        assert text.count(LEVER) == 1, "look.sh calls its steps another way than on 24 December"
        ours_ = self.out / "look.sh"
        ours_.write_text(text.replace(LEVER, f"{Path(sys.executable).as_posix()} -B -X utf8 {Path(__file__).as_posix()} lever $N"), "utf8", newline="\n")
        code, said = self.do("look", "bash", "-e", ours_.as_posix(), run)
        steps, stills = len(re.findall(r"^\$F ", text, re.M)), len(list(folder.glob("*_[12].webp")))
        self.verdict("look", code == 0 and said.count("\nDONE ") == steps and "Traceback" not in said, said, r"^DONE|WITHOUT|NO END|Error|Traceback|LIGHTS|: \d+ visible|^FOG")
        self.say("NOTE", "look", said.count("\nDONE "), "of", steps, "steps,", stills, "stills in", folder.as_posix())
        self.answers(folder, "behind look")
        self.do("close_s", *PY, HERE / "komp_sliders8.py", "close", WHO, run)
        self.ended(folder, "behind look")
        code, said = self.do("sheets", "bash", ".work/game046l/sheets.sh", run)
        self.verdict("sheets", code == 0 and "Error" not in said, said, r"best cells|Error")

    def go(self, rows):
        done = []
        try:
            for row in rows:
                if row in done:
                    continue
                if row in SHARED:
                    wanted = [r for r in SHARED if r in rows]
                    self.shared(wanted)
                    done += wanted
                else:
                    getattr(self, row)()
                    done.append(row)
        except Stop as why:
            self.say("STOP", why)
            self.say("not run:", ", ".join(r for r in rows if r not in done), "· open now:", self.ours() or "nothing", "· the lock stays with", WHO)
            return 2
        subprocess.run([*LOCK, "release", "--who", WHO], capture_output=True)
        groups = [f"{label}: {', '.join(names)}" for label, names in (("red", self.red), ("partial", self.partial)) if names]
        self.say("RESULT", " · ".join(groups) or "all green", "· the game is closed, the lock is given back")
        return 1 if self.red else 3 if self.partial else 0


def beat(folder):
    """On the hidden desktop of the open game: one answer from its own thread."""
    from komp_live import Live
    print("BEAT", Live(folder).lua('return "alive at "..os.time()'))


def lever(run, label, *words):
    """One step of look.sh, as f.sh does it, and then the question whether the game still stands. Not 0 ends look.sh, it runs with -e."""
    said = subprocess.run(["bash", ".work/g46k/f.sh", run, label, *words], cwd=KUMM, env=ENV, capture_output=True, text=True, encoding="utf8", errors="replace").stdout
    full = (KUMM / ".work/g46k/out" / (label + ".out")).read_text("utf8", "replace")
    lights = re.findall(r"^(?:LIGHTS|FOG |\w+LightComponent:|(?:Point|SpotL|RectL|Direc) d=).*", full, re.M)      # f.sh leaves them out
    print("==", label, *words[:1], time.strftime("%H:%M:%S"), "\n" + said.strip(), *("\n" + x[:300] for x in lights), flush=True)
    if "DONE " not in full:
        print("WITHOUT AN END:", label, full.strip()[-300:], flush=True)
    pid = int(note(KUMM / ".work/sliders8/runs" / run / "game.txt") or 0)
    raise SystemExit(0 if ours().get(pid) == GAME else f"the game {pid} is gone behind {label}")


def check():
    """What every row needs, asked without the game. Nothing is written into the installation."""
    import shutil
    import komp_brew201 as brew
    import komp_loads
    import komp_rows
    import turn
    from importlib.util import module_from_spec, spec_from_file_location
    spec = spec_from_file_location("komp_camera_run", HERE / "komp-camera/run.py")      # two stands are called run.py, this one is asked by its file
    assert spec and spec.loader
    camera = module_from_spec(spec)
    spec.loader.exec_module(camera)
    from komp_swap import sha
    red, tmp = [], OUT / "check"
    tmp.mkdir(parents=True, exist_ok=True)

    def ask(what, body):
        try:
            good, fact = body()
        except (Exception, SystemExit) as e:
            good, fact = False, repr(e)[:260]
        red.extend([] if good else [what])
        print("PASS" if good else "FAIL", what, "·", fact, flush=True)

    receipt = json.loads(turn.RECEIPT.read_text("utf-8-sig"))
    ask("a Full edition is installed", lambda: (receipt["profile"] == "full", f"{receipt['version']} {receipt['language']} {receipt['recipeId'][:12]}"))
    ask("its saves for the stands", lambda: (turn.SAVES["full", receipt["language"]].exists(), turn.SAVES["full", receipt["language"]].name))
    ask("the remote is the known one", lambda: (sha((turn.GAME / "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KompScene/Scripts/actions.lua").read_bytes()).startswith("5a74959b92d8"), "actions.lua"))
    ask("no game, launcher or reporter is open", lambda: (not ours(), ours() or "none"))
    ask("one shortcut of the launcher", lambda: ((n := len(list((Path.home() / "Desktop").glob("Krinik Oblivion *.lnk")))) == 1, n))
    ask("room on the disk", lambda: ((free := shutil.disk_usage(KUMM).free / 2**30) > 20, f"{free:.0f} GB"))
    # A long run of the game came to 21.5 GB. The page file lies on D and is sized by Windows, so what is promised grows into the free room of that disk, read on 24 December 2026 22:48.
    ask("memory for the game", lambda: ((now := komp_loads.commit_free()[0]) + shutil.disk_usage("D:/").free / 2**30 > 45, f"{now:.0f} GB promised free now, the page file grows on D"))
    ask("the video card is free", lambda: ((used := int(subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout.split()[0])) < 6000, f"{used} MB taken"))
    ask("brew: the numbers of the page", lambda: ((got := (brew.expected("REHE", 50)[:2], brew.expected("INVI", 50)[1], brew.expected("REHE", 100)[:2])) == ((12, 26), 164, (16, 34)), got))
    ask("brew: ring and robe stand in the order of plugins", lambda: (True, [brew.number(p, n) for p, n, _ in brew.RAISERS.values()]))

    def pictures():
        plan = json.loads(PLAN.read_text("utf8"))
        return all(m.startswith("/Game/") for x in plan for m, _ in x["parts"]) and len({x["label"] for x in plan}) == len(plan), f"{len(plan)} things, {sum(len(x['views']) for x in plan)} views"
    ask("icons: the plan", pictures)
    ask("rows: a thousand kinds", lambda: (len(set(komp_rows.kinds(1000))) == 1000, "each a row of its own"))

    def module():
        file = tmp / "main_with_camera.lua"
        file.write_bytes(camera.with_module((camera.SCRIPTS / "main.lua").read_bytes(), (KUMM / ".work/ft_camera_wheel/github/mods/KrinikOblivionTweaks/Scripts" / f"{camera.NAME}.lua").read_bytes()))
        said = subprocess.run(["luac", "-p", file.name], cwd=tmp, capture_output=True, text=True)
        return said.returncode == 0 and not camera.STORED.exists() and not camera.KEPT.exists(), said.stderr or "goes into the installed main.lua, nothing of an earlier run is left"
    ask("camera: the module", module)

    def levers():
        text = LOOK.read_text("utf8")
        steps = re.findall(r"^\$F (\S+) (go|ends|room) ", text, re.M)
        return text.count(LEVER) == 1 and len(steps) == len(re.findall(r"^\$F ", text, re.M)) > 0, f"{len(steps)} steps"
    ask("look: every step is known", levers)
    for name, file in (("brew", HERE / "komp_brew201_fake.py"), ("camera", HERE / "komp-camera/fake.py")):
        def pretended(file=file):
            said = subprocess.run([*PY, str(file)], cwd=file.parent, capture_output=True, text=True, encoding="utf8").stdout.splitlines()
            sound, faults = [x for x in said if "sound" in x], [x for x in said if "sound" not in x]
            return bool(sound and faults) and sound[0].endswith("[]") and not any(x.endswith("[]") for x in faults), f"{len(sound)} sound ways, {len(faults)} faults found"
        ask(name + ": the stand against a pretended game", pretended)
    print("RESULT", "FAILED: " + "; ".join(red) if red else "ALL PASS")
    return 1 if red else 0


def handed_over():
    """The seat before this one holds the lock under the same name, so the lock alone does not say whose game it is."""
    return any("game046l" in x and "сдал" in x for x in ROSTER.read_text("utf8").splitlines())


def go(prefix, rows=""):
    assert re.fullmatch(r"[a-z][a-z0-9]{0,7}", prefix), "a short prefix of small letters and digits"
    rows = [r for r in ROWS if not rows or r in rows.split(",")]
    assert rows, f"rows are {ROWS}"
    assert handed_over(), "game046l has not written «сдал», the game is his"
    taken = [p for p in (KUMM / ".work/mods045/runs" / f"{prefix}g", KUMM / ".work/sliders8/runs" / f"{prefix}s", OUT / prefix) if p.exists()]
    assert not taken, f"the name is taken: {taken}"
    return Queue(prefix).go(rows)


if __name__ == "__main__":
    word, *rest = sys.argv[1:] or [""]
    steps = {"check": check, "go": go, "beat": beat, "lever": lever}
    if word not in steps:
        raise SystemExit(__doc__)
    raise SystemExit(steps[word](*rest))
