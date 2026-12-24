"""The fog script of Full before and after its new pace, epic 180, Nexus 3795: does the fog do the same, and what does a frame cost? Cases of testcases/TC_komp_fog_pace.md.
[NOT-TESTED in the game]

  komp_fog_pace.py guest <lock name>    inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: two starts on the hidden
                                        desktop, `before` with the installed script and `after` with the one of tools/pack050/fog_pace.py, each with the stopwatch
                                        of komp_lua_cost.lua in front of this one script. The old file back and compared. About eight minutes

Both starts walk the same way: noon in clear weather, five hours of the day set by the console, rain, clear, the storm of a gate, clear, a house and out. The script writes a
line whenever it sets the fog anew, and the fog itself is read from its component, so both are compared between the starts, place by place.
"""
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from komp_lua_cost import table, timed  # noqa: E402
from komp_swap import swapped  # noqa: E402

WORK, WHO = KUMM / ".work/fog", os.environ.get("KOMP_FOG_WHO", "kumm-fog")
turn.WHO = WHO
BRANCH = Path(os.environ.get("KOMP_FOG_BRANCH", KUMM / ".work/ft_lua_thread"))
LOG = turn.GAME / "OblivionRemastered/Binaries/Win64/ue4ss/UE4SS.log"
# What the fog of the world is right now, and the hour the script goes by.
FOG = """
 local a=FindFirstOf("ATMSubsystem") local hour=valid(a) and a:GetTime() or -1
 for _,f in ipairs(FindAllOf("ExponentialHeightFogComponent") or {}) do
  if valid(f) then return ("%.3f %.0f %.0f %.0f"):format(hour,f.StartDistance,f.VolumetricFogStartDistance,f.VolumetricFogNearFadeInDistance) end
 end
 return ("%.3f no fog"):format(hour)
"""
HOURS = (3, 5, 6, 12, 19)


def inside(name):
    """On the hidden desktop."""
    from run import Run
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    seen = {}
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        run = Run(folder)
        run.g.ready()
        run.god(True)
        run.calm(True)

        def look(label, wait):
            time.sleep(wait)
            seen[label] = run.g.ask(FOG)
            session.say("fog", label, seen[label])

        run.g.console("set timescale to 0")
        run.g.console("fw 00038EEE")            # Clear, by its number
        run.g.console("set gamehour to 12")
        look("clear, noon", 25)
        first = LOG.stat().st_size
        time.sleep(32)                          # three reports of the stopwatch, nothing changes
        with LOG.open("rb") as f:
            f.seek(first)
            (folder / "cost.log").write_bytes(f.read())
        for hour in HOURS:
            run.g.console(f"set gamehour to {hour}")
            look(f"hour {hour}", 2)
        run.g.console("fw 00038EF2")            # Rain
        for n in range(1, 13):                  # the fade, as it goes
            look(f"rain {n}", 2)
        run.g.still("rain", 1920)
        run.g.console("fw 00038EEE")
        look("clear again", 40)
        run.g.console("fw 000836D5")            # the storm of a gate, the script goes frame by frame then
        look("storm", 40)
        run.g.console("fw 00038EEE")
        look("after the storm", 40)
        run.travel("coc ChorrolMagesGuild")
        look("in a house", 1)
        run.travel("coc ChorrolExterior")
        look("out again", 3)
        run.g.still("out", 1920)
        session.say("RESULT", name, "done")
    finally:
        (folder / "seen.json").write_text(json.dumps(seen, indent=1), "utf8")
        if folder.exists():
            session.stop(folder)


def lines(log):
    return [x.split("[KOMP fog] ", 1)[1].strip() for x in log.splitlines() if "[KOMP fog] " in x]


def compare(names):
    """Same fog at the same step, a tenth of a second apart while it fades."""
    a, b = (json.loads((WORK / "runs" / n / "seen.json").read_text("utf8")) for n in names)
    bad = 0
    for label in a:
        one, two = a[label].split(), b.get(label, "-").split()
        fades = label.startswith("rain") or label == "clear again"
        same = len(one) == len(two) and all(x == y or fades and x[:1].isdigit() and y[:1].isdigit() and abs(float(x) - float(y)) <= max(1500, .1 * max(float(x), float(y))) for x, y in zip(one[1:], two[1:]))
        bad += not same
        print("PASS" if same else "FAIL", label, "·", a[label], "·", b.get(label))
    for n in names:
        log = WORK / "runs" / n
        rows = [r for r in table((log / "cost.log").read_text("utf8", "replace")) if r["mod"] == "DynamicFogControl" and r["kind"] == "work"]
        print("COST", n, *(f"{r['a_second']} calls a second, {r['us_a_frame'] * 60 / 1000:.2f} ms in every second, {r['heavy']} surely above 1 ms in {r['seconds']} s, {r['what'][-40:]}" for r in rows))
        text = (log / "logs/UE4SS.log")
        print("LINES", n, *(lines(text.read_text("utf8", "replace")) if text.exists() else ["no log kept"]), sep="\n   ")
    return bad


def guest(who):
    os.environ["KOMP_FOG_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    step = runpy.run_path(str(BRANCH / "tools/pack050/fog_pace.py"))
    file = turn.GAME / step["PATH"]
    old, names = file.read_bytes(), []
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    for part, body in (("before", old), ("after", step["repaired"](old))):
        name = part + time.strftime("_%H%M")
        names.append(name)
        with swapped({file: timed(body)}, WORK / "kept"):
            output = WORK / f"{name}.out"
            code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name]).returncode
            print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT) |Traceback|Error:|GONE", x)), "\nexit", code)
    return compare(names)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "compare":
        raise SystemExit(bool(compare(rest)))
    if step not in ("guest", "inside"):
        raise SystemExit(__doc__)
    raise SystemExit({"guest": guest, "inside": inside}[step](*rest))
