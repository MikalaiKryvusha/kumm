"""Two modules of the loader MSPR walk through every object of the game while the hero plays, KUMM bug 287: before and after the repair, one place, one save.
Cases of testcases/TC_komp_mspr_walks287.md. [NOT-TESTED in the game]

  komp_mspr_walks.py make                the libraries of `after` into .work/walks/after: the Mods page with its two bytes and KrinikOblivionHUD of the branch
  komp_mspr_walks.py guest <lock name>   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: two starts on the hidden
                                         desktop, `before` with the installed libraries, `after` with the repaired ones, then the installed ones back and compared.
                                         About nine minutes
Each start: Continue, 32 s in the world, 40 s of measuring while the hero stands, the settings of the game, a press on «Моды», stills, back into the world, 15 s of
measuring again. What the libraries cost is read by komp_mspr_cost.py from outside.
"""
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import struct
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402

WORK, WHO = KUMM / ".work/walks", os.environ.get("KOMP_WALKS_WHO", "kumm-walks")
turn.WHO = WHO
MODS = turn.GAME / "OblivionRemastered/Binaries/Win64/MSPR/mods"
BRANCH = Path(os.environ.get("KOMP_WALKS_BRANCH", KUMM / ".work/ft_lua_thread"))
PAGE, HUD, THREAT = "MSPRModMenu.dll", "KrinikOblivionHUD.dll", "MSPREnemyThreat.dll"
OPEN_FLAG = 0xEC945                 # one byte of MSPRModMenu 1.1.2: its page is open
BUTTON = """
 for _,b in ipairs(FindAllOf("CommonButtonBase") or {}) do
  if valid(b) and b:GetFName():ToString()=="settings_system_load_button" and b:IsVisible() then
   local row=b:GetParent() local mods=row:GetChildAt(row:GetChildIndex(b)+1)
   if not valid(mods) then return "no button behind the load button" end
   if arg=="press" then
    local hit=0
    for _,x in ipairs(FindAllOf("CommonButtonBase") or {}) do
     local o=valid(x) and x or nil
     for _=1,6 do if o and o:GetAddress()==mods:GetAddress() then x:HandleButtonClicked() hit=hit+1 break end o=o and o:GetOuter() if not (o and valid(o)) then break end end
     if hit>0 then break end
    end
    return "pressed "..hit
   end
   return mods:GetClass():GetFName():ToString().." visible="..tostring(mods:IsVisible())
  end
 end
 return "no System page"
"""


def make():
    after = WORK / "after"
    shutil.rmtree(after, ignore_errors=True)
    after.mkdir(parents=True)
    repair = runpy.run_path(str(BRANCH / "tools/pack050/mspr_bytes.py"))["repaired"]
    (after / PAGE).write_bytes(repair("mods_page", (MODS / PAGE).read_bytes()))
    step = runpy.run_path(str(BRANCH / "tools/pack050/hud.py"))
    for path, body in step["module"]().items():
        if path.endswith(".dll"):
            (after / HUD).write_bytes(body)
    print("after:", *(f"{p.name} {turn.sha(p)[:12]}" for p in sorted(after.iterdir())))


def flag(pid):
    """Is the page open, by the library itself."""
    from komp_exe_live import Game
    game = Game(pid)
    base = next(b for b, _, p in game.modules if p.name == PAGE)
    return struct.unpack("<B", game.read(base + OPEN_FLAG, 1))[0]


def said_costs(log):
    """What our own modules say once a minute about themselves: label -> (calls, average, worst) in us. The minute of the start is left out, it holds the load."""
    rows = {}
    for label, count, total, worst in re.findall(r"INFO  (Krinik\w+\.dll: .+?) count=(\d+) total_us=([\d.]+) max_us=([\d.]+)", log):
        rows.setdefault(label.replace(".dll:", ""), []).append((int(count), float(total), float(worst)))
    out = {}
    for label, minutes in rows.items():
        minutes = minutes[1:] or minutes
        calls = sum(c for c, _, _ in minutes)
        out[label] = (calls, round(sum(t for _, t, _ in minutes) / max(calls, 1), 2), max(w for _, _, w in minutes))
    return out


def inside(name):
    """On the hidden desktop."""
    import komp_mspr_cost as cost
    from komp_live import Live
    from komp_options import OPEN
    from komp_view166 import QUIT
    folder, language, after = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"], name.startswith("after")

    def check(what, ok, *facts):
        session.say("PASS" if ok else "FAIL", name, what, *facts)

    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        game = Live(folder)
        game.ready()
        game.no_idle_camera()
        game.still("world", 1920)
        frames, seconds, calls = cost.measure(game.pid, 40)
        heavy = {k: sum(v >= 1000 for v in row) for k, row in calls.items()}
        check("W1 enough frames", frames / seconds >= 20, f"{frames / seconds:.0f} a second")
        for number, part in (("W2", "the Mods page"), ("W3", "Enemy Threat, labels")):
            check(f"{number} {part}", heavy[part] <= 2 if after else heavy[part] >= 10, f"{heavy[part]} calls of a millisecond and more in {seconds:.0f} s, worst {max(calls[part]):.0f} us")
        session.say("NUMBERS", name, json.dumps({k: [round(sum(v) / frames, 1), round(max(v)), heavy[k]] for k, v in calls.items() if v}))

        game.lua(OPEN)
        time.sleep(3)
        said = game.lua(BUTTON, "look")
        check("W4 the button on the System page", "visible=true" in said, said[:120])
        game.still("system", 1920)
        game.lua(QUIT)
        time.sleep(3)
        game.ready()                                           # the world runs again, the game has made its menu once by now
        frames, seconds, calls = cost.measure(game.pid, 15)
        number = sum(v >= 1000 for v in calls["the Mods page"])
        check("W2 the Mods page, after a menu", number <= 1 if after else number >= 5, f"{number} calls in {seconds:.0f} s")
        game.lua(OPEN)
        time.sleep(3)
        said = game.lua(BUTTON, "press")
        time.sleep(3)
        check("W5 the page opens", flag(game.pid) == 1, said[:120])
        game.still("page", 1920)
        session.say("SEE", name, "the System page and the page of the mods:", folder / "system.webp", folder / "page.webp")
        log = (MODS.parent / "logs/MSPR.log").read_text("utf8", "replace")
        lines = [x.split("INFO  ")[-1] for x in log.splitlines() if "diag: no player menu up" in x]
        check("W6 lines of the author about a missing menu", not lines if after else lines, len(lines))
        if after:
            check("W7 our module answers for the loader", "the loader finds actors of a class by the game's list" in log)
    finally:
        if folder.exists():
            session.stop(folder)
    log = (folder / "logs/MSPR.log").read_text("utf8", "replace")
    faults = [x[:200] for x in log.splitlines() if re.search(r"faulted|switched off|ERROR", x)]
    check("W8 no fault of a module", not faults, *faults[:3])
    ours = said_costs(log)
    session.say("NUMBERS", name, "our modules, calls, average and worst in us:", json.dumps(ours))
    calls, average, worst = ours.get("KrinikOblivionHUD clock, frames", (0, 0, 0))
    check("W10 the clock above the compass", calls > 1000 and average < 10 and worst < 1000, f"{calls} frames, {average} us on average, worst {worst} us")
    if after:
        calls, average, worst = ours.get("KrinikOblivionHUD actors of a class by the game's list", (0, 0, 0))
        check("W11 the short list", calls >= 30 and worst < 1000, f"{calls} questions, {average} us on average, worst {worst} us")


def guest(who):
    os.environ["KOMP_WALKS_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    make()
    kept, names = WORK / "kept", [p.name for p in (WORK / "after").iterdir()]
    assert not kept.exists(), f"an earlier run has not been brought back: {kept}"
    kept.mkdir()
    for name in names:
        shutil.copy2(MODS / name, kept / name)
        assert turn.sha(kept / name) == turn.sha(MODS / name)
    (WORK / "runs").mkdir(exist_ok=True)
    stamp = time.strftime("%H%M")
    try:
        for part in ("before", "after"):
            for name in names:
                shutil.copy2((kept if part == "before" else WORK / "after") / name, MODS / name)
            output = WORK / f"{part}_{stamp}.out"
            code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", f"{part}_{stamp}"]).returncode
            print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|NUMBERS) |Error|GONE| us a frame|frames \d+", x)), "\nexit", code)
    finally:
        assert not session.running(), "the game is still open, the libraries wait in " + str(kept)
        same = []
        for name in names:
            shutil.copy2(kept / name, MODS / name)
            same.append(turn.sha(MODS / name) == turn.sha(kept / name))
        print("PASS" if all(same) else "FAIL", "the installed libraries are back", *names)
        if all(same):
            for name in names:
                (kept / name).unlink()
            kept.rmdir()


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"make": make, "guest": guest, "inside": inside}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
