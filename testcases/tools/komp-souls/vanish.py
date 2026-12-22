"""Bug 264: does a creature stop being drawn when a spell lays a new layer on it, and does the engine's PSO rule decide that?

  python -X utf8 testcases/tools/komp-souls/vanish.py <run folder of komp_run.ps1>      about 100 s, any guarded run with the hero in the world

Six mortal rats, six harmless spells, one after the other. The first three with the game's own setting, the last three with
r.PSOPrecache.ProxyCreationWhenPSOReady 0, which draws a model even while its new shader is still compiling. For every rat a
trace per frame (drawn by the renderer, visible, DitherScale, layer) and a recording of 6 s. Everything is put back at the end.

Read it like this. "drawn=false" while visible=true and dither=0 with the game's setting, and never with 0: the engine's rule,
not a mod. "drawn=false" in both halves: another cause. No gap at all: every shader was compiled already, take other spells.
[NOT-TESTED]
"""
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import souls  # noqa: E402

RULE = "r.PSOPrecache.ProxyCreationWhenPSOReady"
RAT = "00025314"
CASES = [("000AA050", "soul trap", None), ("000A97C6", "calm", None), ("000A97D5", "demoralize", None),
         ("000A97CE", "command creature", 0), ("000AA032", "rally", 0), ("0003C3EF", "drain fatigue", 0)]
READ = """local s=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local r={}
 for _,k in ipairs({"r.PSOPrecaching","r.PSOPrecache.ProxyCreationWhenPSOReady","r.PSOPrecache.ProxyCreationDelayStrategy","r.PSOPrecache.Components"}) do
  r[#r+1]=k.."="..tostring(s:GetConsoleVariableIntValue(k)) end return table.concat(r," ")"""
TRACE = souls.FIND + """local n,t0,last=0,os.clock(),{}
 local label,m=KompVanishLabel or "?",best.Mesh
 local function put(key,value)
  value=tostring(value)
  if last[key]~=value then last[key]=value print(("[VANISH] %s f%d %.0fms %s=%s\\n"):format(label,n,(os.clock()-t0)*1000,key,value)) end
 end
 local function name(o) return valid(o) and o:GetFName():ToString() or "-" end
 local function step()
  n=n+1
  if n>330 or not valid(best) or not valid(m) then print("[VANISH] "..label.." done\\n") return end
  local ok,err=pcall(function()
   put("drawn",m:WasRecentlyRendered(0.05)) put("visible",m:IsVisible()) put("dither",m.DitherScale)
   put("layer",name(m.OverlayMaterial)) put("material",name(m:GetMaterial(0)))
  end)
  if not ok then put("error",err) end
  ExecuteInGameThreadAfterFrames(1,step)
 end
 step() return "tracing" """


def main(run):
    s = souls.Souls(Path(run).resolve())
    s.game.say = lambda *a: None
    say, log = souls.say, souls.sys.modules["komp_live"].scene.channel.log
    s.game.ready()
    settings = s.lua(souls.SAFE % READ)
    say("settings", settings)
    before = int(re.search(re.escape(RULE) + r"=(-?\d+)", settings).group(1))
    s.lua(souls.SAFE % "controller():SetIgnoreLookInput(true) return 'look input off'")
    s.console("player.setav magicka 9000", "player.setav mysticism 100", "player.setav illusion 100", "player.setav destruction 100",
              *("player.addspell " + spell for spell, _, _ in CASES))
    s.calm()
    start = log.stat().st_size
    try:
        for spell, label, rule in CASES:
            s.console(f"{RULE} {before if rule is None else rule}")
            ref = s.place(RAT)
            s.lua(souls.SAFE % f"KompVanishLabel=[[{label}]] return KompVanishLabel")
            film = s.game.record("vanish_" + label.replace(" ", "_"), 6)
            s.lua(souls.SAFE % TRACE, ref)
            say(label, "rule", rule, s.cast(spell, ref))
            film.wait(20)
    finally:
        s.console(f"{RULE} {before}")
        s.calm(False)
        s.lua(souls.SAFE % "controller():SetIgnoreLookInput(false) return 'look input on'")
    say("settings", s.lua(souls.SAFE % READ))
    with log.open("rb") as f:
        f.seek(start)
        rows = [x.split("[VANISH] ", 1)[1] for x in f.read().decode("utf-8", "replace").splitlines() if "[VANISH] " in x]
    (s.game.run / "vanish.txt").write_text("\n".join(rows), "utf-8")
    for _, label, rule in CASES:
        mine = [x[len(label) + 1:] for x in rows if x.startswith(label + " ")]
        gaps, since = [], None
        for row in mine:
            at = float(re.search(r"([\d.]+)ms", row).group(1)) if "ms" in row else None
            if "drawn=false" in row:
                since = at
            elif "drawn=true" in row and since is not None:
                gaps.append(round(at - since))
                since = None
        layers = [x.split("layer=")[1] for x in mine if "layer=" in x]
        dither = [x.split("dither=")[1] for x in mine if "dither=" in x]
        say(f"{label:18} rule {before if rule is None else rule} | not drawn, ms: {gaps or 'never'}{' and still not' if since is not None else ''}"
            f" | layers {layers} | dither {dither}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
