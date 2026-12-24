"""Bug 289, every way out of the window after the page of graphics has been alive: komp_view_ways.py <run> build19|fixed. After each closing the stack of menus of the old core is read from outside and the settings are opened again.
  build19   the module of the branch as it is: has to be red wherever the world was stopped again
  fixed     a copy of it with `false` in both calls, Freeze and UnFreeze, the patch is written to .work/game045/fix289.patch
Way = the page the window is closed from: living graphics, sound, saves, the inventory, the map, and graphics that stands because the hero has lost health. A stuck stack is put right by hand before the next way."""
from pathlib import Path
import difflib
import subprocess
import sys
import time

name, what = sys.argv[1:3]
sys.argv = ["x"]
K = Path("D:/work/ai_sandbox/KUMM")
sys.path[:0] = [str(K / "testcases/tools/komp-mods045"), str(K / "testcases/tools")]
import run  # noqa: E402
import komp_view166 as V  # noqa: E402

r = run.Run(run.WORK / "runs" / name)
v = V.View(run.WORK / "runs" / name)
CALLS = (("s.freeze:Freeze(FName(name), true)", "s.freeze:Freeze(FName(name), false)"), ("s.freeze:UnFreeze(FName(name), true)", "s.freeze:UnFreeze(FName(name), false)"))
CLOSE = """for _,w in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(w) and w:IsActivated() then w:GetViewModelRef():RegisterCloseMenuHandler() return "closed" end end return "no window" """
STANDS = """local pc=controller() return ("frozen=%s camera=%s"):format(tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()),pc:GetViewTarget():GetFullName():find("Box") and "box" or "hero")"""


def core(*more):
    said = subprocess.run([sys.executable, "-B", "-X", "utf8", str(K / "testcases/tools/komp_menu_stack.py"), name, *more], capture_output=True, text=True, encoding="utf8").stdout
    return int(said.splitlines()[-1].split("stack ['")[1].split("'")[0], 16)


def opened():
    for _ in range(3):          # right after a repair by hand the first opening does not come
        v.lua(V.OPEN)
        time.sleep(2.3)
        if "no page" not in v.lua(V.PAGE, "3"):
            time.sleep(1.4)
            return True
    return False


if what == "fixed":
    to = K / ".work/game045/fix289/mods/KrinikOblivionGraphics/Scripts"
    to.mkdir(parents=True, exist_ok=True)
    old = (V.BRANCH / "view.lua").read_text("utf8")
    new = old
    for a, b in CALLS:
        assert new.count(a) == 1, (new.count(a), a)
        new = new.replace(a, b)
    (to / "view.lua").write_bytes(new.encode("utf8"))
    (to / "main.lua").write_bytes((V.BRANCH / "main.lua").read_bytes())
    path = "mods/KrinikOblivionGraphics/Scripts/view.lua"
    (K / ".work/game045/fix289.patch").write_bytes("".join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), "a/" + path, "b/" + path)).encode("utf8"))
    V.BRANCH = to
V.put(v.run)
r.calm(True)
bad = 0
for way in ("graphics", "sound", "saves", "inventory", "map", "health"):
    if not opened():
        print("WAY", what, way, "FAIL the window does not open at all", flush=True)
        bad += 1
        continue
    alive = v.lua(STANDS)
    if way in ("sound", "saves"):
        v.lua(V.PAGE, "2" if way == "sound" else "0")
    elif way in ("inventory", "map"):
        r.turn(1 if way == "inventory" else 3)
    elif way == "health":
        r.god(False)
        r.con("player.forceav health 60")
    time.sleep(1.6)
    stands = v.lua(STANDS)
    if way in ("inventory", "map"):
        v.still(f"way_{what}_{way}", 1280)
        v.lua(CLOSE)
    else:
        v.lua(V.QUIT)
    time.sleep(2.5)
    if way == "health":
        r.con("player.forceav health 5000")
        r.god(True)
    left, world = core(), v.lua(STANDS)
    good = left == 0 and "frozen=false camera=hero" in world and "frozen=false" in alive and ("frozen=true" in stands or way == "graphics")
    bad += not good
    print("WAY", what, way, "PASS" if good else "FAIL", "· alive", alive[3:], "· there", stands[3:], "· after", world[3:], "stack", left, flush=True)
    if left:
        core("fix")
        time.sleep(1)
print("WAY", what, "failed:", bad)
