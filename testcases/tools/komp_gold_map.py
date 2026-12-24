"""The golden Russian map in the game, KUMM bug 285: before and after the new name of its archive. Cases of testcases/TC_komp_gold_map285.md. [TESTED: 2026-12-24 · the province and the town · testcases/reports/2026-12-24_komp046_gold_map_game.md]

  komp_gold_map.py guest <lock name>   inside the turn of a seat that holds that lock, Full in Russian is installed, the game is closed: two starts on the hidden
                                       desktop, `before` with the archive as it lies there, `after` with its new name, then the old name again. About nine
                                       minutes. A pack that has the new name already gets the start `after` alone and nothing is renamed
  komp_gold_map.py guest <lock name> isles   the start `after` alone and in it the Shivering Isles alone, G1 and G3. About four minutes
  komp_gold_map.py back                the old name again after a run that broke off, the game is closed

Which of the two archives won is asked of the engine: the map of the Shivering Isles is 2048 wide in the translation and 4096 in the golden mod, and the
province is not compressed there and compressed here. The eye judges the stills: whole and near, the province and the Isles, the map of a town beside them.
"""
from contextlib import contextmanager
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

WORK, WHO = KUMM / ".work/gold", os.environ.get("KOMP_GOLD_WHO", "kumm-gold")
turn.WHO = WHO
STEP = runpy.run_path(str(Path(os.environ.get("KOMP_GOLD_BRANCH", KUMM / ".work/ft_lua_thread")) / "tools/pack050/gold_map.py"))
WAS, NOW = ({end: turn.GAME / (name + end) for end in STEP["RELEASED"]} for name in (STEP["WAS"], STEP["NOW"]))
TEXTURES = """
 local out={}
 for _,n in ipairs({"T_cyrodiil_resized","T_tes4semap"}) do
  local p="/Game/Art/UI/Icons/Dynamic_Icons/menus/map/World/"..n.."."..n
  local t=StaticFindObject(p) if not valid(t) then LoadAsset(p) t=StaticFindObject(p) end
  out[#out+1]=valid(t) and ("%s=%d,%d,%s"):format(n,t:Blueprint_GetSizeX(),t:Blueprint_GetSizeY(),tostring(t.CompressionSettings)) or n.."=none"
 end
 return table.concat(out," ")
"""


def names():
    """Where the three files lie now, each with the digest of the released one."""
    for where in (WAS, NOW):
        if all(p.exists() for p in where.values()):
            assert all(turn.sha(p) == STEP["RELEASED"][end] for end, p in where.items()), "another golden map is installed"
            return where
    raise SystemExit("the golden map does not lie there whole, is Full in Russian installed?")


def move(source, target):
    assert not session.running(), "the game is open, afterwards: komp_gold_map.py back"
    for end, path in source.items():
        if path.exists():
            assert not target[end].exists(), f"both names are there: {target[end]}"
            path.rename(target[end])


def back():
    move(NOW, WAS)
    assert names() is WAS and not any(p.exists() for p in NOW.values())
    print("PASS the archive has its old name and its bytes", flush=True)


@contextmanager
def renamed():
    try:
        move(WAS, NOW)
        yield
    finally:
        back()


def colour(file):
    from PIL import Image
    small = Image.open(file).convert("RGB").resize((64, 36))
    pixels = list(small.crop((16, 9, 48, 27)).getdata())
    return [round(sum(p[i] for p in pixels) / len(pixels)) for i in range(3)]


def inside(name):
    """On the hidden desktop."""
    from run import SWITCH, WHOLE, Run
    folder, isles_only = WORK / "runs" / name, name.startswith("isles")
    after = isles_only or name.startswith("after")

    def maps(run, label):
        """The page of the world, near as it opens and whole."""
        run.open("Map")
        run.g.ask(SWITCH, "1")
        time.sleep(3)
        at = run.state()
        run.check(f"{name} the page of the world, {label}", at.get("tab") == "3" and at.get("page") == "1", at)
        run.g.still(label + "_near", 3840)
        run.g.ask(WHOLE)
        time.sleep(1.5)
        run.g.still(label + "_whole", 3840)
        run.say("SEE", f"{name} {label}", folder / f"{label}_near.webp", folder / f"{label}_whole.webp", "mean colour", colour(folder / f"{label}_whole.webp"))
        run.close()

    try:
        session.start(folder, WHO, turn.SAVES["full", "ru"], "ru")
        run = Run(folder)
        run.g.ready()
        if not isles_only:
            run.case("the province", lambda: maps(run, "province"))
        seen = run.g.ask(TEXTURES)
        size = dict(x.split("=") for x in seen.split())["T_tes4semap"].split(",")[:2]
        run.check(f"{name} G1 the engine took the pictures of the {'golden mod' if after else 'translation'}", size == (["4096"] * 2 if after else ["2048"] * 2), seen)
        if after:
            run.god(True)

            def town():
                run.travel("coc LeyawiinExterior14")
                at = run.open("Map")
                run.g.still("town", 3840)
                run.check(f"{name} G4 the map of a town opens by itself", at.get("page") == "0", at)
                run.say("SEE", f"{name} town", folder / "town.webp")
                run.close()

            def isles():
                run.calm(True)  # in run after0 a beggar of Highcross spoke to the hero, and no map opens behind a talk
                run.travel("coc SEHighcrossExterior01")
                maps(run, "isles")
            if not isles_only:
                run.case("a town", town)
            run.case("the Shivering Isles", isles)
        session.say("RESULT", name, "FAILED: " + "; ".join(run.bad) if run.bad else "nothing failed")
    finally:
        if folder.exists():
            session.stop(folder)
    log = (folder / "logs/MSPR.log").read_text("utf8", "replace")
    idle = [x[-220:] for x in log.splitlines() if "does nothing" in x]
    gold = any("ru_gold_4kmap" in x for x in idle)
    session.say("PASS" if gold != after else "FAIL", name, "G6 the loader calls the golden archive idle:", gold, *idle)


def guest(who, part=""):
    os.environ["KOMP_GOLD_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    receipt = json.loads(turn.RECEIPT.read_text("utf-8-sig"))
    assert (receipt["profile"], receipt["language"]) == ("full", "ru"), "Full in Russian has to be installed"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    number = len(list((WORK / "runs").iterdir()))

    def one(start):
        output = WORK / f"{start}{number}.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", f"{start}{number}"]).returncode
        print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT) |Error|GONE", x)), "\nexit", code, flush=True)

    if names() is NOW:
        one(part or "after")
        return
    if not part:
        one("before")
    with renamed():
        one(part or "after")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside, "back": back}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
