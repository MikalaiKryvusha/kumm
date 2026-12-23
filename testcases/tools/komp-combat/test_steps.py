"""The Lua of the combat steps and the closing of a window, without the game: python -B test_steps.py <scratch folder>

Every script is compiled by luac and the two teleports run against a false world, so that a place at a flank really is a flank.
The window: a false game that stays frozen until the right button is clicked, one that never thaws, one that runs.

@guard combat-steps
THREAT:         a quest window stops the world in the middle of a run and every later step blames the module (run c6)
PROVED-AGAINST: steps without the question to the game, steps that click once and go on
GAP:            the real window, its buttons and the mouse
ON-REAL-PATH:   NOT YET
"""
from pathlib import Path
import re
import subprocess
import sys

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
import cases  # noqa: E402
import more  # noqa: E402

LUA = Path.home() / "AppData/Local/Programs/Lua/bin"
WORLD = """
math.pow=math.pow
local moved
function FName(n) return n end
function valid(o) return o~=nil end
local function actor(form,x,y,yaw)
 return {ActorValuesPairingComponent={ObjectRefComponent={FormIDInstance=form}},K2_GetActorLocation=function(s) return s.at end,at={X=x,Y=y,Z=0},
  K2_GetActorRotation=function() return {Pitch=0,Yaw=yaw,Roll=0} end,
  K2_TeleportTo=function(s,p) if p.Z<BLOCKED then return false end s.at=p return true end}
end
local hero,one,two=actor(1,0,0,0),actor(0xff000010,1000,0,YAW),actor(0xff000011,500,500,0)
function controller() return {K2_GetPawn=function() return hero end} end
function FindAllOf() return {hero,one,two} end
"""


def lua(folder, body, arg, yaw=0, blocked=0):
    file = folder / "step.lua"
    file.write_text(WORLD.replace("YAW", str(yaw)).replace("BLOCKED", str(blocked)) + "local arg=...\nlocal function act()\n" + body
                    + "\nend\nprint(act())\nprint(('%.0f %.0f %.0f %.0f'):format(hero.at.X,hero.at.Y,one.at.X,one.at.Y))\n", "utf-8", newline="\n")
    done = subprocess.run([LUA / "lua.exe", str(file), arg], capture_output=True, text=True)
    file.unlink()
    assert not done.returncode, done.stderr
    return done.stdout.split("\n")


class False_(more.More):
    """No game behind it: the answers come from a list, the clicks are kept."""
    def __init__(self, opens_at=None, never=False, alive=True):
        self.alive = alive
        self.state, self.clicks, self.stills = {"target": ""}, [], []
        self.held, self.opens_at, self.never = bool(opens_at) or never, opens_at, never

    def ask(self, body, arg=""):
        held = str(self.held).lower()
        if body == more.HEALTH:
            return "186" if self.alive else "0"
        return held if "frozen=" not in body else f"frozen={held} crouched=false walking=false"

    def still(self, label, width=1600):
        self.stills.append(label)

    def click(self, x, y):
        self.clicks.append((x, y))
        self.held = self.never or self.held and (x, y) != self.opens_at


def windows(kind):
    result = {}
    game = kind()
    result["a running world is left alone"] = "frozen=false" in game.look() and not game.clicks
    for button in ((1920, 1397), (2541, 1586)):
        game = kind(opens_at=button)
        result[f"the window with its button at {button} is closed"] = "frozen=false" in game.look() and game.clicks[-1] == button and len(game.stills) == 1
    game = kind(never=True)
    try:
        game.look()
        result["a window that stays is an error"] = False
    except AssertionError:
        result["a window that stays is an error"] = True
    game = kind(never=True, alive=False)
    try:
        game.look()
        result["a dead hero is called dead, nothing is clicked"] = False
    except AssertionError as e:
        result["a dead hero is called dead, nothing is clicked"] = "dead" in str(e) and not game.clicks
    return result


class Blind(False_):
    def look(self):
        return cases.Combat.look(self)


class Once(False_):
    def world(self):
        self.click(1920, 1397)


def main(folder):
    result = {}
    for module in (cases, more):
        for name, body in vars(module).items():
            if name.isupper() and isinstance(body, str) and re.search(r"\blocal\b|\breturn\b", body) and name not in ("SAFE",):
                (folder / "c.lua").write_text("local arg=...\n" + body, "utf-8", newline="\n")
                done = subprocess.run([LUA / "luac.exe", "-p", str(folder / "c.lua")], capture_output=True, text=True)
                result[f"{name} compiles"] = not done.returncode
    (folder / "c.lua").unlink()
    # The target stands at 1000, 0 and looks along +X, or along +Y with 90 degrees.
    for yaw, side, want in ((0, "front", "1230 0"), (0, "behind", "770 0"), (0, "left", "1000 -230"), (0, "right", "1000 230"),
                            (90, "front", "1000 230"), (90, "left", "1230 0"), (90, "behind", "1000 -230")):
        said = lua(folder, cases.STEP, f"ff000010 230 {side}", yaw)
        result[f"{side} of one who looks {yaw}"] = said[1].replace("-0 ", "0 ").startswith(want + " ")
    said = lua(folder, cases.STEP, "ff000010 230 left", 0, 100)
    result["a blocked place is tried higher"] = said[0] == "left at 230, 0 degrees aside, 130 up"
    said = lua(folder, more.BESIDE, "ff000010 ff000011")
    result["the second stands beside the first"] = said[0] == "apart 120" and said[1].split()[2:] == ["500", "620"]
    more.time.sleep = lambda s: None
    result |= windows(False_)
    for name, kind in (("steps that do not ask", Blind), ("steps that click once", Once)):
        result["caught: " + name] = not all(windows(kind).values())
    return result


if __name__ == "__main__":
    answers = main(Path(sys.argv[1]).resolve())
    for case, ok in answers.items():
        print("ok  " if ok else "FAIL", case)
    raise SystemExit(not all(answers.values()))
