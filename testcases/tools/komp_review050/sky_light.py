"""komp_sky.py over made up sky lights, the real Lua by the real parser, no game: sky_light.py. Finding 6 of testcases/reports/2026-12-25_komp050_review3.md."""
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import komp_sky as sky  # noqa: E402

GAME = """
 local function light(name,shown,r,black,deaf)
  local c={LowerHemisphereColor={R=r,G=r,B=r},bLowerHemisphereIsBlack=black,Intensity=1,bRealTimeCapture=true,SourceType=0}
  function c:GetFullName() return "SkyLightComponent /Game/Map.Map:Level."..name..".SkyLightComponent0" end
  function c:IsVisible() return shown end
  function c:SetLowerHemisphereColor(k) if not deaf then self.LowerHemisphereColor=k end end
  function c:RecaptureSky() error("the pcall holds this") end
  return c
 end
 function valid(c) return c~=nil end
 local lights={%s} function FindAllOf() return lights end
 local function ask(arg) %s end
 for _,w in ipairs({%s}) do io.write(ask(w):gsub("[^\\n]*visible=[^\\n]*\\n?",""),"\\n--\\n") end
 for _,c in ipairs(lights) do io.write(c.LowerHemisphereColor.R," ",tostring(c.bLowerHemisphereIsBlack),";") end
"""
TWO = 'light("a",true,.18,false),light("b",true,.5,true),light("hidden",false,.7,false)'
wrong = 0


def play(what, lights, words, end, fails):
    """fails: for each word whether komp_sky.py has to end with 1. end: what the lights have at last."""
    global wrong
    done = subprocess.run(["lua", "-"], input=(GAME % (lights, sky.BODY, ",".join(f'"{w}"' for w in words))).encode(), capture_output=True)
    said, _, last = done.stdout.decode("utf8").replace("\r\n", "\n").rpartition("--\n")
    got = [sky.failed(x) for x in said.split("--\n")]
    good = done.returncode == 0 and got == fails and last == end
    wrong += not good
    print("ok   " if good else "WRONG", what, got, last, done.stderr.decode("utf8", "replace")[:300])


play("two lights get back what each had", TWO, ("15", "20", "back"), "0.18 false;0.5 true;0.7 false;", [False] * 3)
play("the hidden one is left alone", TWO, ("15",), "15 true;15 true;0.7 false;", [False])
play("back before any grey", TWO, ("back",), "0.18 false;0.5 true;0.7 false;", [True])
play("nobody is seen", 'light("hidden",false,.7,false)', ("15",), "0.7 false;", [True])
play("no light", "", ("15", "look"), "", [True, True])
play("a light that does not obey", 'light("a",true,.18,false,true)', ("15",), "0.18 true;", [True])
play("look changes nothing", TWO, ("look",), "0.18 false;0.5 true;0.7 false;", [False])
for words, right in ((["look"], "look"), (["back"], "back"), (["grey", "15"], "15"), (["of"], None), (["grey"], None), (["grey", "much"], None), (["grey", "-3"], None), (["grey", "nan"], None), ([], None)):
    try:
        got = sky.asked(words)
    except SystemExit:
        got = None
    wrong += got != right
    print("ok   " if got == right else "WRONG", words, "->", got or "the help")
sys.exit(1 if wrong else 0)
