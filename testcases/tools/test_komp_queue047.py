"""komp_queue047.py against pretended stands and a pretended list of processes: test_komp_queue047.py . No game is started, no lock is asked, everything written lies in a temporary folder.
The one thing it exists for is proven red: a game that falls, stands dumb, ends badly, stays open or never begins stops everything behind it, and a red case does not."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import komp_queue047 as q  # noqa: E402

REAL, LOOK, PLAN = q.KUMM, q.LOOK.read_text("utf8"), len(q.json.loads(q.PLAN.read_text("utf8")))
RELEASED = []


class World(q.Queue):
    """fault: (step, what happens there)"""

    def __init__(self, fault):
        self.fault, self.pid, self.next, self.ran, self.dumb, self.lines = fault, 50 if fault[1] == "open before" else None, 100, [], False, []
        super().__init__("t")

    def ours(self):
        return {self.pid: q.GAME} if self.pid else {}

    def lock(self, what):
        self.lines.append("lock for " + what)

    def say(self, *words):
        self.lines.append(" ".join(map(str, words)))

    def start(self, folder):
        self.next += 1
        self.pid = self.next
        folder.mkdir(parents=True)
        (folder / "game.txt").write_text(str(self.pid))

    def end(self, folder, code=0):
        (folder / "exit.txt").write_text(f"exit {code}", "utf-16")
        (folder / "verified.txt").write_text("verified 64", "utf-16")
        self.pid = None

    def do(self, name, *command):
        what = self.fault[1] if self.fault[0] == name else ""
        shared, levers = q.KUMM / ".work/mods045/runs/tg", q.KUMM / ".work/sliders8/runs/ts"
        if name == "beat":
            (self.out / "beat.out").write_text("" if self.dumb else "BEAT OK", "utf8")
            return int(self.dumb), ""
        assert command, name
        self.ran.append(name)
        if name in ("brew", "camera"):
            folder = q.KUMM / (".work/brew201/runs/b1" if name == "brew" else ".work/camera_recon/runs/w1")
            if what == "refused":
                return 1, "Traceback: a Full edition has to be installed"
            self.start(folder)
            if what != "stays":
                self.end(folder, 3 if what == "falls" else 0)
            if what == "partial":
                return 0, "12:00:00 RESULT PARTIAL: K5 not delivered"
            return (1, "12:00:00 FAIL A3 strength\n12:00:01 RESULT FAILED: A3") if what in ("red", "falls") else (0, "12:00:01 RESULT ALL PASS")
        if name in ("open_g", "open_s"):
            if what != "no world":
                self.start(shared if name == "open_g" else levers)
            (self.out / "open_g.out").write_text("no start: busy" if what else "12:00:00 STAYED 32 s", "utf8")
            (self.out / "open_s.txt").write_text("no start: busy" if what else "the game is open", "utf8")
            return 0, ""
        if name in ("close_g", "close_s"):
            self.end(shared if name == "close_g" else levers)
            return 0, ""
        if what == "falls":
            self.pid = None
            return 1, "Traceback GONE"
        self.dumb = what == "dumb"
        if what == "red":
            return 0, f"12:00 model done {PLAN - 1} of {PLAN}"
        return 0, {"icons": f"12:00 model done {PLAN} of {PLAN} in 90 s", "sex": "\n".join(f"12:00 view {x} ·" for x in ("as he is", "after a change", "changed back")),
                   "rows": "ROWS 12:00:00 done", "look": "== go1\n" + "\nDONE go" * 12, "sheets": "rain best cells"}.get(name, "")


def walk(fault, rows=q.ROWS):
    """One queue in a folder of its own. Back: exit code, what was started, what was red, the lines, was the lock given back, the copy of look.sh."""
    RELEASED.clear()
    with tempfile.TemporaryDirectory(prefix="queue047_", dir=REAL / ".work/tmp") as box:
        q.KUMM, q.OUT = Path(box), Path(box) / "out"
        w = World(fault)
        with redirect_stdout(io.StringIO()):          # the lines of the pretended stands
            code = w.go(list(rows))
        copy = q.OUT / "t/look.sh"
        return code, w.ran, w.red, w.lines, bool(RELEASED), copy.read_text("utf8") if copy.exists() else ""


def main():
    q.subprocess.run = lambda command, **_: RELEASED.append(command)      # only the release of the lock is left to it, `do` and `lock` are pretended
    q.time.sleep = lambda _: None
    whole, bad = ["brew", "open_g", "god", "calm", "icons", "sex", "rows", "close_g", "camera", "open_s", "look", "close_s", "sheets"], 0

    def check(what, good, *facts):
        nonlocal bad
        bad += not good
        print("PASS" if good else "FAIL", what, "·", *facts)

    for name, fault, code, ran, red in (
            ("everything sound", ("", ""), 0, whole, []),
            ("a blocked camera is partial", ("camera", "partial"), 3, whole, []),
            ("a red case goes on", ("brew", "red"), 1, whole, ["brew"]),
            ("a red plan goes on", ("icons", "red"), 1, whole, ["icons"]),
            ("a stand that refuses goes on", ("camera", "refused"), 1, whole, ["camera"]),
            ("somebody's game is open before the first row", ("", "open before"), 2, [], []),
            ("the first game falls", ("brew", "falls"), 2, whole[:1], ["brew"]),
            ("a game stays open", ("brew", "stays"), 2, whole[:1], []),
            ("no world", ("open_g", "no world"), 2, whole[:2], []),
            ("the shared game falls in the pictures", ("icons", "falls"), 2, whole[:5], ["icons"]),
            ("the shared game stands dumb behind the sex", ("sex", "dumb"), 2, whole[:6], []),
            ("the shared game falls in the rows", ("rows", "falls"), 2, whole[:7], ["rows"]),
            ("no game for look", ("open_s", "no world"), 2, whole[:10], []),
            ("the game falls in look", ("look", "falls"), 2, whole[:11], ["look"])):
        got = walk(fault)
        check(name, got[:3] == (code, ran, red) and got[4] == (code != 2), next((x for x in got[3] if x.startswith("STOP")), got[3][-1]), "" if got[:3] == (code, ran, red) else (got[:3], "wanted", (code, ran, red)))
    got = walk(("", ""), ("rows", "icons"))
    check("only two rows are asked for, pictures first", got[1] == ["open_g", "god", "calm", "icons", "rows", "close_g"], got[1])
    copy = walk(("", ""), ("look",))[5].splitlines()
    differ = [(a, b) for a, b in zip(LOOK.splitlines(), copy) if a != b]
    check("the copy of look.sh differs in the one line that calls a step", len(copy) == len(LOOK.splitlines()) and len(differ) == 1 and " lever $N" in differ[0][1], differ[0][1][:120] if differ else "")
    with tempfile.TemporaryDirectory(prefix="queue047_", dir=REAL / ".work/tmp") as box:
        q.ROSTER = Path(box) / "roster.md"
        said = []
        for line in ("| game046l | игра | держит игру |\n| game047 | сменяет | game046l | работает до публикации |\n| care047, сдал 22:38 | беклог |", "| game046l, сдал 23:10, место у game047 | игра |"):
            q.ROSTER.write_text(line, "utf8")
            said.append(q.handed_over())
        check("the game is taken only behind «сдал» of game046l", said == [False, True], said)
    print("RESULT", f"{bad} FAILED" if bad else "ALL PASS")
    return bad


if __name__ == "__main__":
    raise SystemExit(main())
