"""The milk room for polished things: komp_sky.py <run folder> look | grey <strength> | back. Behind komp_hidden.py --join, before and after komp_items_shoot.py.
[TESTED: 2026-12-25 · run sh2, one ring at 0.5 to 15000 and six rings at 6 to 200 · testcases/reports/2026-12-25_komp050_shoot2.md]
The way back of each light by itself and the exit codes: komp_review050/sky_light.py, the real Lua over made up lights, NOT-TESTED in the game.

A polished thing mirrors the sky, and the game keeps its lower half black. The strength is in the units of the engine: 15 is the choice of Nikolai for the rings, 1500 burns the metal out.
Only for this start of the game, nothing is saved. `back` gives every light what it had before the first `grey`.
Exit code 0 when each visible light reads back as it was asked, 1 when none is there, none was changed before or one does not obey: do not shoot then.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent

# arg: look, back or the strength. A line for each light: its name, what it has, and behind «set» what it reads back, «ok» or «WRONG».
BODY = """
 local out,done={},0 KompSkies=KompSkies or {}
 local function near(a,b) return math.abs(a-b)<=.001*math.max(1,math.abs(b)) end
 for _,c in ipairs(FindAllOf("SkyLightComponent") or {}) do
  if valid(c) then
   local k,name=c.LowerHemisphereColor,c:GetFullName()
   out[#out+1]=("%s visible=%s intensity=%.3f real=%s black=%s lower=%.3f %.3f %.3f source=%s"):format(name:match("[^%.]+%.[^%.]+$") or name,tostring(c:IsVisible()),c.Intensity,tostring(c.bRealTimeCapture),
     tostring(c.bLowerHemisphereIsBlack),k.R,k.G,k.B,tostring(c.SourceType))
   if arg~="look" and c:IsVisible() then
    local v,to=tonumber(arg),nil
    if v then
     KompSkies[name]=KompSkies[name] or {black=c.bLowerHemisphereIsBlack,r=k.R,g=k.G,b=k.B}
     to={black=true,r=v,g=v,b=v*1.02}
    else to=KompSkies[name] end
    if to then
     c.bLowerHemisphereIsBlack=to.black c:SetLowerHemisphereColor({R=to.r,G=to.g,B=to.b,A=1})
     pcall(function() c:RecaptureSky() end)
     local n=c.LowerHemisphereColor local ok=near(n.R,to.r) and near(n.G,to.g) and near(n.B,to.b) and c.bLowerHemisphereIsBlack==to.black
     out[#out+1]=("set %.3f %.3f %.3f black=%s %s"):format(n.R,n.G,n.B,tostring(c.bLowerHemisphereIsBlack),ok and "ok" or "WRONG") done=done+1
    end
   end
  end
 end
 if #out==0 then return "NO sky light" end
 if arg~="look" and done==0 then out[#out+1]="NO light was changed" end
 return table.concat(out,"\\n")
"""


def asked(words):
    """The argument for the Lua, or the help: an unknown word once meant «back»."""
    if words in (["look"], ["back"]):
        return words[0]
    if len(words) == 2 and words[0] == "grey":
        try:
            if 0 < float(words[1]) < float("inf"):
                return words[1]
        except ValueError:
            pass
    raise SystemExit(__doc__)


def failed(said):
    return any(x.startswith("NO ") or x.endswith(" WRONG") for x in said.splitlines())


if __name__ == "__main__":
    arg = asked(sys.argv[2:])
    sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
    from komp_session import say
    from run import Run
    said = Run(Path(sys.argv[1])).g.ask(BODY, arg)
    for line in said.splitlines():
        say("SKY", line)
    sys.exit(failed(said))
