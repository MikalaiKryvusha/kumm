"""UAssetGUI one at a time, held by the machine and not by messages between chats: komp_gui_turn.py test | install | remove | state

test      builds komp_gui_turn.cs beside a made-up UAssetGUI in a folder of its own and tries the cases below. The real program is not touched. Ten seconds
install   puts the built program in the place of _tools/UAssetGUI/UAssetGUI.exe, the real one moves to real/UAssetGUI.exe beside it. Refuses while one runs
remove    the real program goes back to its place
state     says which of the two stands there

G1 the words arrive as they were given, spaces, quotes and Russian letters too, and the exit code comes back
G2 six calls at once: the made-up program is never there twice. Control: without the turn the same six overlap
G3 a caller gives up and kills its call: the real program behind it ends too, and the next call gets its turn
G4 the window, a call without words, opens while somebody else holds the turn

@guard komp_gui_turn
THREAT:         two chats compose at the same time, a table of the pack loses its rows, 22 December 2026
PROVED-AGAINST: six made-up programs at once, with the turn and without it, case G2
GAP:            a tool that calls real/UAssetGUI.exe by its own path takes no turn
ON-REAL-PATH:   NOT YET
"""
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
PLACE = KUMM.parent / "_tools/UAssetGUI"
# Writes when it came and went and what it was told, stays for a while, answers 7.
FAKE = r"""
using System; using System.IO; using System.Threading;
static class Fake { static int Main(string[] a) {
  string log = Environment.GetEnvironmentVariable("FAKE_LOG"), me = Path.Combine(log, Guid.NewGuid().ToString("N"));
  File.WriteAllText(me + ".in", DateTime.UtcNow.Ticks + "\n" + string.Join("\n", a));
  Thread.Sleep(int.Parse(Environment.GetEnvironmentVariable("FAKE_STAY")));
  File.WriteAllText(me + ".out", DateTime.UtcNow.Ticks.ToString());
  return 7; } }
"""


def compiler():
    """The C# compiler every Windows has, the same one the launcher is built with."""
    found = sorted(Path(os.environ["WINDIR"], "Microsoft.NET/Framework64").glob("v4*/csc.exe"))
    assert found, "no csc.exe"
    return found[-1]


def build(source, target):
    # winexe: no black window flashes up when a program without a console calls it, as with the real one
    sp.run([compiler(), "/nologo", "/target:winexe", "/optimize+", f"/out:{target}", source], check=True, capture_output=True)


def spans(log):
    """[(came, went or None, words)] of the made-up programs"""
    rows = []
    for f in log.glob("*.in"):
        came, _, words = f.read_text("utf8").partition("\n")
        out = f.with_suffix(".out")
        rows.append((int(came), int(out.read_text("utf8")) if out.exists() else None, words.split("\n") if words else []))
    return sorted(rows, key=lambda r: r[0])


def overlaps(rows):
    return sum(b[0] < a[1] for a, b in zip(rows, rows[1:]))


def test():
    bad = []

    def case(name, good, seen=""):
        print("PASS" if good else "FAIL", name, seen, flush=True)
        if not good:
            bad.append(name)

    scratch = KUMM / ".work/tmp"
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        root = Path(tmp)
        (root / "real").mkdir()
        (root / "fake.cs").write_text(FAKE, "utf8")
        build(root / "fake.cs", root / "real/UAssetGUI.exe")
        build(HERE / "komp_gui_turn.cs", root / "UAssetGUI.exe")

        def call(exe, log, stay, *words):
            log.mkdir(exist_ok=True)
            return sp.Popen([exe, *words], env=dict(os.environ, KOMP_GUI_TURN="Local\\KrinikTry" + root.name, FAKE_LOG=str(log), FAKE_STAY=str(stay)))

        gate, bare = root / "UAssetGUI.exe", root / "real/UAssetGUI.exe"
        words = ["tojson", "D:\\a folder\\файл.uasset", 'with "quotes"', "ends with a slash\\", "", "VER_UE5_3"]
        done = call(gate, root / "g1", 0, *words)
        code = done.wait(20)
        case("G1 the words and the exit code", code == 7 and spans(root / "g1")[0][2] == words, f"exit {code}")

        for name, exe in (("turn", gate), ("bare", bare)):
            for p in [call(exe, root / name, 300, "tojson", str(n)) for n in range(6)]:
                p.wait(30)
        turn, free = spans(root / "turn"), spans(root / "bare")
        case("G2 six at once", len(turn) == 6 and not overlaps(turn), f"{overlaps(turn)} overlaps")
        case("G2 control, without the turn", len(free) == 6 and overlaps(free) > 0, f"{overlaps(free)} overlaps")

        log = root / "g3"
        first = call(gate, log, 5000, "tojson", "long")
        until = time.time() + 10
        while not spans(log) and time.time() < until:
            time.sleep(0.05)
        first.kill()
        first.wait(10)
        started = time.time()
        after = call(gate, log, 0, "tojson", "next").wait(20)
        waited = time.time() - started
        time.sleep(max(0, 5.5 - waited))       # the killed one would have written its end by now
        rows = spans(log)
        case("G3 a killed call takes its program along", after == 7 and waited < 3 and rows[0][1] is None and rows[1][1] is not None, f"the next one after {waited:.1f} s")

        log = root / "g4"
        holder = call(gate, log, 2500, "tojson", "holds")
        until = time.time() + 10
        while not spans(log) and time.time() < until:
            time.sleep(0.05)
        started = time.time()
        window = call(gate, log, 0).wait(10)
        waited = time.time() - started
        case("G4 the window waits for nobody", window == 0 and waited < 2 and holder.poll() is None, f"{waited:.1f} s")
        holder.wait(10)
        time.sleep(0.3)
    print("failed:", len(bad))
    return 1 if bad else 0


def standing():
    """'turn' or 'real', by the words of the file itself"""
    return "turn" if (PLACE / "real/UAssetGUI.exe").is_file() else "real"


def idle():
    """Nobody may have the file open: a running program cannot be renamed over, and one that starts in between would miss it."""
    listed = sp.run(["tasklist", "/fi", "imagename eq UAssetGUI.exe", "/fo", "csv", "/nh"], capture_output=True).stdout
    if b"UAssetGUI" in listed:
        raise SystemExit("UAssetGUI runs, nothing was changed")


def install():
    if standing() == "turn":
        raise SystemExit("the turn stands there already")
    idle()
    built, real = PLACE / "turn.new", PLACE / "real/UAssetGUI.exe"
    build(HERE / "komp_gui_turn.cs", built)
    real.parent.mkdir(exist_ok=True)
    os.replace(PLACE / "UAssetGUI.exe", real)
    try:
        os.replace(built, PLACE / "UAssetGUI.exe")
    except OSError:
        os.replace(real, PLACE / "UAssetGUI.exe")
        raise
    print("the turn stands at", PLACE / "UAssetGUI.exe")


def remove():
    if standing() == "real":
        raise SystemExit("the real program stands there already")
    idle()
    os.replace(PLACE / "real/UAssetGUI.exe", PLACE / "UAssetGUI.exe")
    (PLACE / "real").rmdir()
    print("the real program is back")


if __name__ == "__main__":
    steps = {"test": test, "install": install, "remove": remove, "state": lambda: print(standing())}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        raise SystemExit(__doc__)
    sys.exit(steps[sys.argv[1]]())
