"""The switch «Ray-traced water» of the Graphics page in the installed game, cases W1 to W13 of testcases/TC_komp_water_rays.md.

  menu.py start <run> [again]        the files of feature/water-rays over the installed 0.4.2, the game through Play, the lake of his save.
                                     `again` goes on with the settings the run before has left, for W3
  menu.py page <run> <label>         options, Graphics, the row of the water into view with the mouse wheel, a still
  menu.py click <run> on|off         the arrow of the row with the mouse, as a player
  menu.py row <run>                  every switch of the page: command, choice, place
  menu.py step <run> <command> <n>   another row with fixed choices to choice n through its own arrows, e.g. ReflectionQuality 0
  menu.py leave <run> [keep|discard]  Escape, the answer to «save the changes?», the world runs again
  menu.py vars <run> <label>         the variables of rays.py and the saved settings, <label>.json
  menu.py diff <run> <a> <b>         what differs between two of them, without the game
  menu.py log <run>                  lines of KrinikOblivionGraphics
  menu.py stop <run>                 quit, saves back, files out

The caller holds the lock kumm-water. A step that fails leaves the game open. [NOT-TESTED]
"""
import json
import os
from pathlib import Path
import re
import runpy
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import komp_session as session  # noqa: E402
from komp_live import Live, scene, user  # noqa: E402
from komp_options import OPEN  # noqa: E402
from rays import NAMES, R  # noqa: E402

ROOT = HERE.parents[2]
RUNS, WHO = ROOT / ".work/water_menu/runs", "kumm-water"
BRANCH = ROOT / ".work/ft_water_rays"
TABLES = ROOT / ".work/water_menu/withwater"  # graphics_sliders.py <game> <this folder> --water
KEY = "KrinikOblivionGraphics.WaterRays"
ALL = [*NAMES, R + "Allow", "r.RayTracing.Nanite.ForceUpdateVisible", "Altar.GraphicsOptions.ReflectionQuality", "Altar.GraphicsOptions.EnableHardwareRaytracing",
       "sg.ReflectionQuality", "grass.DensityScale", "r.ViewDistanceScale"]
VARS = """
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local out={}
 for n in arg:gmatch("%S+") do out[#out+1]=n.."="..tostring(k:GetConsoleVariableFloatValue(n)) end
 local s=FindFirstOf("AltarGameUserSetting")
 for _,m in ipairs({"SavedSettings","DefaultSavedSettings"}) do
  local has=s[m]:Contains("KrinikOblivionGraphics.WaterRays")
  out[#out+1]=m.."="..(has and s[m]:Find("KrinikOblivionGraphics.WaterRays"):get():ToString() or "none")
 end
 return table.concat(out," ")
"""
# The page may keep rows of earlier visits in memory. Only those with a parent belong to it, bug 257.
# Where a widget lies on the screen cannot be asked: FGeometry reaches Lua as an empty table and every place is 0. So the list
# puts the row into its middle itself, and the arrows of a row have a fixed place there.
EACH = """
 local function name(w) return w:GetSettingRow().StepProperties.Steps[1]:get().Command.ConsoleCommand:ToString() end
 local out={}
 for _,w in ipairs(FindAllOf("WBP_Modern_Settings_StepsWidget_C") or {}) do
  if valid(w) and valid(w:GetParent()) then
   local read,line=pcall(function()
    return table.concat({name(w),tostring(w:GetCurrentWidgetValue()),w:GetSettingRow().Name:ToString(),tostring(w:IsLocked())},"\\t")
   end)
   out[#out+1]=read and line or "unreadable "..tostring(line)
   if read and arg~="" and line:find(arg,1,true) then w:GetParent():ScrollWidgetIntoView(w,false,2,0) end
  end
 end
 return table.concat(out,"\\n")
"""
MIDDLE, ARROW = 1164, {"left": 1186, "right": 1776}  # of a 3840 x 2160 picture

def files():
    """{installed path: body} changed, {path: body} added. The Lua parts come fresh from the branch, the table from TABLES."""
    import komp_dev_files as dev
    step = runpy.run_path(str(BRANCH / "tools/pack050/water.py"))
    lua = runpy.run_path(str(BRANCH / "tools/pack041/mod_versions.py"))["prepared_lua"]((step["SOURCES"] / "main.lua").read_bytes(), step["RECORD"])
    language = json.loads(dev.RECEIPT.read_bytes())["language"]
    changed = {step["MAIN"]: lua, step["VERSION"]: (json.dumps(step["RECORD"], indent=2) + "\n").encode()}
    changed |= {step["TABLE"] + end: (TABLES / language / (Path(step["TABLE"]).name + end)).read_bytes() for end in (".ucas", ".utoc")}
    return {dev.GAME / p: b for p, b in changed.items()}, {dev.GAME / step["RAYS"]: (step["SOURCES"] / "WaterRays.lua").read_bytes()}


def start(name, again=""):
    import komp_dev_files as dev
    dev.install("water", *files())
    os.environ["KOMP_CALM"] = "1"
    session.start(RUNS / name, WHO, ROOT / (".work/water_menu/kept_saves" if again else ".work/save276/overlay_clean"))


def stop(name):
    import komp_dev_files as dev
    session.stop(RUNS / name)
    dev.remove("water")


class Menu(Live):
    def rows(self, middle=""):
        """Every row with fixed choices. `middle`: part of a command, that row is put into the middle of the list."""
        text = self.lua(EACH, middle)
        assert text.startswith("OK") and "unreadable" not in text, text
        return [dict(zip(("command", "value", "title", "locked"), line.split("\t"))) for line in text[3:].splitlines()]

    def find(self, part, middle=False):
        got = [r for r in self.rows(part if middle else "") if part in r["command"]]
        assert len(got) == 1, f"{part}: {len(got)} rows"
        return got[0] | dict(value=float(got[0]["value"]))

    def page(self, label):
        self.focus()
        if "false" in self.lua("return tostring(FindFirstOf('VFreezeInMenuSubsystem'):IsFreezing())"):
            self.lua(OPEN)
            time.sleep(2)
        self.click(1920, 233)
        time.sleep(1.5)
        self.say(self.find(KEY, True))
        time.sleep(.5)
        self.hover(1300, MIDDLE)
        time.sleep(.5)
        self.still(label)

    def arrow(self, part, side):
        self.find(part, True)
        time.sleep(.5)
        self.hover(1300, MIDDLE - 330)  # the list has moved under a mouse that stood still, the game sees a row only after a movement
        time.sleep(.2)
        self.hover(1300, MIDDLE)  # the arrows appear under the mouse
        time.sleep(.3)
        self.click(ARROW[side], MIDDLE)

    def step(self, part, wanted):
        for _ in range(5):
            now = self.find(part)["value"]
            if now == float(wanted):
                return self.say(part, "stands at", now)
            self.arrow(part, "right" if now < float(wanted) else "left")
            time.sleep(.4)
        raise AssertionError(f"{part} stays at {now}")

    def leave(self, answer="keep"):
        """Escape. After a change the game asks whether to save it, a second Escape would only take the question back."""
        for _ in range(3):
            self.key(0x1B)
            time.sleep(1.3)
            if "false" in self.lua("return tostring(FindFirstOf('VFreezeInMenuSubsystem'):IsFreezing())"):
                return
            self.still("question_" + answer, 1000)
            self.click({"keep": 1507, "discard": 2002}[answer], 1243)
            time.sleep(1.3)
            if "false" in self.lua("return tostring(FindFirstOf('VFreezeInMenuSubsystem'):IsFreezing())"):
                return
        self.still("stays_open")
        raise AssertionError("the menu stays open")

    def vars(self, label):
        answer = self.lua(VARS, " ".join(ALL))
        assert answer.startswith("OK "), answer
        got = dict(p.split("=") for p in answer[3:].split())
        (self.run / (label + ".json")).write_text(json.dumps(got, indent=1))


def diff(name, a, b):
    one, two = (json.loads((RUNS / name / (n + ".json")).read_text()) for n in (a, b))
    rows = [f"   {k}: {one.get(k)} -> {two.get(k)}" for k in {**one, **two} if one.get(k) != two.get(k)]
    print(f"{a} against {b}: {len(rows)} differ", *rows, sep="\n")


def log(name):
    text = scene.channel.log if session.running() else RUNS / name / "logs/UE4SS.log"
    for line in Path(text).read_text("utf-8", "replace").splitlines():
        if re.search(r"KrinikOblivionGraphics|Ref was not|[Ee]rror.*Graphics", line) and "KompScene]" not in line:
            print(line[:240])


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    what, name, *more = sys.argv[1:]
    if what in ("start", "stop", "diff", "log"):
        globals()[what](name, *more)
    else:
        game = Menu(RUNS / name)
        if what == "click":
            game.arrow(KEY, {"on": "right", "off": "left"}[more[0]])
            time.sleep(2.5)
            game.say(game.find(KEY))
        elif what == "row":
            print(*game.rows(), sep="\n")
        else:
            getattr(game, what)(*more)
