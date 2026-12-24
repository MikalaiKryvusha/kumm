"""The frame log of the loader MSPR: what the loader itself costs in every frame, and where the rest of a frame goes. Epic 180, queue 3, hid.dll 0.6.0.
[TESTED: 2026-12-24 12:16 · testcases/reports/2026-12-24_komp180_cost.md · `repaired` NOT-TESTED]

  komp_mspr_frames.py guest <lock name> [repaired]    inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: MSPR.ini switches the
                                           log on, one start on the hidden desktop, 40 s of a hero who stands, a journey into a town, 20 s there, the ini goes
                                           away again. About four minutes. `repaired`: with the libraries of bug 287, .work/walks/after, a pack before 0.4.6
                                           has them not, and its two modules walk through all objects inside the time of the loader
  komp_mspr_frames.py read <frames.csv> [<from> <to>]    the table from a kept file, seconds of its column time_s

The loader reads [FrameLog] Enabled, SlowMs, SummarySeconds and MaxFileMB. SlowMs=0 writes every frame, without it 25 ms and longer. The files are
MSPR/logs/frames-<start>.csv and -sum.csv. Of its columns, in ms: t_frame the whole frame, sdk the time inside the loader, gc the garbage collector, t_tes the
frame of the old core, t_slate and t_draw the interface and the drawing. The log hooks the frame while it is on, so no other cost is measured in this start.
"""
from contextlib import nullcontext
import csv
from datetime import datetime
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
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from komp_swap import swapped  # noqa: E402

WORK, WHO = KUMM / ".work/frames", os.environ.get("KOMP_FRAMES_WHO", "kumm-frames")
turn.WHO = WHO
MSPR = turn.GAME / "OblivionRemastered/Binaries/Win64/MSPR"
INI = MSPR / "MSPR.ini"
TEXT = "[FrameLog]\r\nEnabled=1\r\nSlowMs=0\r\nSummarySeconds=10\r\nMaxFileMB=100\r\n"
COLUMNS = ("t_frame", "sdk", "gc", "t_tes", "t_slate", "t_draw", "w_rt", "t_rest")


def table(file, begin=0.0, end=1e9):
    """Prints a row for every column, returns {column: values in ms} of the frames between two moments."""
    with open(file, encoding="utf8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r.get("time_s") and begin <= float(r["time_s"]) < end]
    assert rows, f"no frame between {begin} and {end}"
    out = {c: [float(r[c]) for r in rows if r.get(c)] for c in COLUMNS}
    print(f"{len(rows)} frames from {begin:.0f} to {end:.0f} s", flush=True)
    for name, values in out.items():
        if values:
            v = sorted(values)
            print(f"  {name:8} median {v[len(v) // 2]:7.3f}  average {sum(v) / len(v):7.3f}  p99 {v[int(.99 * len(v))]:7.3f}  worst {v[-1]:7.3f}  of 1 ms and more {sum(x >= 1 for x in v)}", flush=True)
    for r in sorted(rows, key=lambda r: -float(r["sdk"] or 0))[:5]:
        print("  the loader's longest:", {k: r[k] for k in ("frame", "time_s", *COLUMNS)}, flush=True)
    return out


def inside(name):
    """On the hidden desktop."""
    from run import Run
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    marks = {}
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        run = Run(folder)
        run.g.ready()
        for label, way, seconds in (("the hero stands", "", 40), ("the way into a town", "coc LeyawiinExterior14", 0), ("a town", "", 20)):
            begun = datetime.now()
            if way:
                run.god(True)
                run.travel(way)
            time.sleep(seconds)
            marks[label] = begun, datetime.now()
        run.g.still("town", 1280)
    finally:
        if folder.exists():
            session.stop(folder)
    log = (folder / "logs/MSPR.log").read_text("utf8", "replace")
    on = re.search(r"^(\S+ \S+) .*the frame log is on: logs\\(frames-\S+?\.csv)", log, re.M)
    assert on, "the loader has not switched its log on: " + "; ".join(x[-200:] for x in log.splitlines() if "frame log" in x)
    start, source = datetime.strptime(on[1], "%Y-%m-%d %H:%M:%S.%f"), MSPR / "logs" / on[2]
    kept = folder / on[2]
    kept.write_bytes(source.read_bytes())
    session.say("SEE", kept, kept.stat().st_size, "bytes", *(x.split("INFO  ")[-1][:300] for x in log.splitlines() if "frame log:" in x))
    for label, (a, b) in marks.items():
        print("==", label, flush=True)
        out = table(kept, (a - start).total_seconds(), (b - start).total_seconds())
        if label != "the way into a town":
            worst, heavy = max(out["sdk"]), sum(x >= 1 for x in out["sdk"])
            session.say("PASS" if heavy == 0 else "FAIL", "the loader stays under a millisecond,", label, f"worst {worst:.3f} ms, {heavy} of {len(out['sdk'])} frames above")


def guest(who, libraries=""):
    os.environ["KOMP_FRAMES_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    assert not INI.exists(), f"{INI} is there already and it is not mine"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = "f" + time.strftime("%H%M")
    before = {p.name for p in (MSPR / "logs").glob("frames-*")}
    other = {MSPR / "mods" / p.name: p.read_bytes() for p in (KUMM / ".work/walks/after").glob("*.dll")} if libraries else {}
    assert bool(other) == bool(libraries), "no repaired libraries, first komp_mspr_walks.py make"
    with swapped(other, WORK / "kept") if other else nullcontext():
        start(name, before)


def start(name, before):
    try:
        INI.write_bytes(TEXT.encode("ascii"))
        output = WORK / f"{name}.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name]).returncode
        print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE) |Error|GONE|^==|median|longest|frames from", x)), "\nexit", code)
    finally:
        INI.unlink(missing_ok=True)
        if not session.running():
            for file in (MSPR / "logs").glob("frames-*"):
                if file.name not in before:
                    file.unlink()
        print("PASS" if not INI.exists() else "FAIL", "MSPR.ini is gone again")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "read":
        table(rest[0], *map(float, rest[1:3]))
    elif step in ("guest", "inside"):
        {"guest": guest, "inside": inside}[step](*rest)
    else:
        raise SystemExit(__doc__)
