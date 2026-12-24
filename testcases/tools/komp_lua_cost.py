"""What every script of UE4SS costs in play, one run, one table. Epic 180, queues 4 to 7. [TESTED: 2026-12-24 12:10 · testcases/reports/2026-12-24_komp180_cost.md]

  komp_lua_cost.py guest <lock name>   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: every main.lua gets
                                       komp_lua_cost.lua in front, one start on the hidden desktop, 45 s of a hero who stands in a wood, in a ruin and in a house,
                                       the scripts back and compared. About seven minutes
  komp_lua_cost.py table <UE4SS.log>   the table once more from a kept log

A row: the mod, what set it going, calls in a second, us a frame, the worst call, calls of two ticks and more. A script reports every 10 s while it works.
The clock of Lua ticks once in a millisecond: the average of thousands of calls is right, a single call of two ticks was surely longer than 1 ms, one tick says
nothing. The first run counted single ticks and showed 185 «heavy» calls that were none.
The first report of each place holds the way there and is left out, a script that is missing in the table has done nothing. The remote of the stand is measured
too, it never ships. Rooms are measured since a script may search in every frame for a thing the room does not have, PlayerCamera and its north marker.
"""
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

WORK, WHO = KUMM / ".work/luacost", os.environ.get("KOMP_LUACOST_WHO", "kumm-luacost")
turn.WHO = WHO
SCRIPTS = turn.GAME / "OblivionRemastered/Binaries/Win64/ue4ss/Mods"
BOM = b"\xef\xbb\xbf"
LOG = turn.GAME / "OblivionRemastered/Binaries/Win64/ue4ss/UE4SS.log"
PLACES = (("wood", ""), ("ruin", "coc Wendelbek"), ("house", "coc ChorrolMagesGuild"))


def timed(body):
    """The stopwatch goes into the first line, so every line keeps its number."""
    head = BOM if body.startswith(BOM) else b""
    return head + b"dofile([[" + (HERE / "komp_lua_cost.lua").as_posix().encode("ascii") + b"]]) " + body[len(head):]


def table(log, frames_a_second=60.0):
    reports = {}
    for mod, number, kind, seconds, label, calls, total, worst, heavy in re.findall(r"\[KOMPCOST\] ([^|]+)\|(\d+)\|(\w+)\|([\d.]+)\|([^|]*)\|(\d+)\|([\d.]+)\|([\d.]+)\|(\d+)", log):
        reports.setdefault(mod, {}).setdefault(int(number), []).append((float(seconds), kind, label, int(calls), float(total), float(worst), int(heavy)))
    out = []
    for mod, numbers in reports.items():
        groups = [numbers[n] for n in sorted(numbers)[1:]]              # the first one holds the way to this place
        if not groups:
            continue
        time_, sums = sum(g[0][0] for g in groups), {}
        for group in groups:
            for _, kind, label, calls, total, worst, heavy in group:
                s = sums.setdefault((kind, label), [0, 0.0, 0.0, 0])
                sums[kind, label] = [s[0] + calls, s[1] + total, max(s[2], worst), s[3] + heavy]
        for (kind, label), (calls, total, worst, heavy) in sums.items():
            out.append(dict(mod=mod, kind=kind, what=label, a_second=round(calls / time_, 1), us_a_frame=round(total * 1000 / time_ / frames_a_second, 1), worst_ms=round(worst, 1), heavy=heavy, seconds=round(time_)))
    return sorted(out, key=lambda r: (r["kind"], -r["us_a_frame"]), reverse=False)


def show(rows):
    for kind, name in (("work", "WORK, everything a script did"), ("search", "SEARCHES for objects, they are inside the work above")):
        some = [r for r in rows if r["kind"] == kind]
        print(f"{name}, {sum(r['us_a_frame'] for r in some):.0f} us a frame in all")
        for r in some:
            if r["us_a_frame"] >= 1 or r["heavy"]:
                print(f"  {r['mod']:<30} {r['us_a_frame']:7.1f} us a frame · {r['a_second']:7.1f} a second · worst {r['worst_ms']:5.1f} ms · {r['heavy']:3} surely above 1 ms in {r['seconds']} s · {r['what'][:110]}")


def inside(name):
    """On the hidden desktop."""
    from komp_live import Live, scene
    from komp_mspr_cost import attach
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        game = Live(folder)
        game.ready()
        game.no_idle_camera()
        page = attach(game.pid)["MSPRModMenu.dll"]
        for place, way in PLACES:
            if way:
                scene.channel.wait(20)
                assert scene.send("kcscmd", way) == "OK submitted", way
                time.sleep(50)                      # REMOTE.md: no command within 45 s of a travel
                game.ready()
            game.still(place, 1920)
            first, start = page(), LOG.stat().st_size
            time.sleep(45)
            last = page()
            with LOG.open("rb") as f:
                f.seek(start)
                (folder / f"{place}.log").write_bytes(f.read())
            rate = (last["costFrames"] - first["costFrames"]) / (last[".sumFrames"] - first[".sumFrames"])
            (folder / f"{place}.rate").write_text(f"{rate:.2f}", "ascii")
            session.say("PASS" if rate >= 20 else "FAIL", name, place, f"{rate:.0f} frames a second")
    finally:
        if folder.exists():
            session.stop(folder)


def guest(who):
    os.environ["KOMP_LUACOST_WHO"] = turn.WHO = who
    turn.mine()
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    files = {p: timed(p.read_bytes()) for p in SCRIPTS.glob("*/[Ss]cripts/main.lua")}
    assert len(files) > 10, f"only {len(files)} scripts found"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = "c" + time.strftime("%H%M")
    output = WORK / f"{name}.out"
    with swapped(files, WORK / "kept"):
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name]).returncode
        print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL) |Error|GONE", x)), "\nexit", code)
    for place, _ in PLACES:
        log = WORK / "runs" / name / f"{place}.log"
        if log.exists():
            rows = table(log.read_text("utf8", "replace"), float(log.with_suffix(".rate").read_text()))
            (WORK / f"{name}_{place}.json").write_text(json.dumps(rows, indent=1), "utf8")
            print("==", place)
            show(rows)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "table":
        show(table(Path(rest[0]).read_text("utf8", "replace")))
    elif step in ("guest", "inside"):
        {"guest": guest, "inside": inside}[step](*rest)
    else:
        raise SystemExit(__doc__)
