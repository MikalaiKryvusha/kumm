"""The milk room for polished things: komp_sky.py <run folder> look | grey <strength> | back. Behind komp_hidden.py --join, before and after komp_items_shoot.py.
[TESTED: 2026-12-25 · run sh2, one ring at 0.5 to 15000 and six rings at 6 to 200 · testcases/reports/2026-12-25_komp050_shoot2.md]

A polished thing mirrors the sky, and the game keeps its lower half black. The strength is in the units of the engine: 15 is the choice of Nikolai for the rings, 1500 burns the metal out.
Only for this start of the game, nothing is saved. `back` gives the sky of the game back."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
from komp_session import say  # noqa: E402
from run import Run  # noqa: E402

BODY = """
 local out={}
 for _,c in ipairs(FindAllOf("SkyLightComponent") or {}) do
  if valid(c) then
   local k=c.LowerHemisphereColor
   out[#out+1]=("%s visible=%s intensity=%.3f real=%s black=%s lower=%.3f %.3f %.3f source=%s"):format(c:GetFullName():match("[^%.]+%.[^%.]+$"),tostring(c:IsVisible()),c.Intensity,tostring(c.bRealTimeCapture),
     tostring(c.bLowerHemisphereIsBlack),k.R,k.G,k.B,tostring(c.SourceType))
   if arg~="look" and c:IsVisible() then
    KompSky=KompSky or {c=c,black=c.bLowerHemisphereIsBlack,r=k.R,g=k.G,b=k.B}
    local v=tonumber(arg)
    if v then c.bLowerHemisphereIsBlack=true c:SetLowerHemisphereColor({R=v,G=v,B=v*1.02,A=1})
    else c.bLowerHemisphereIsBlack=KompSky.black c:SetLowerHemisphereColor({R=KompSky.r,G=KompSky.g,B=KompSky.b,A=1}) end
    pcall(function() c:RecaptureSky() end)
    local n=c.LowerHemisphereColor out[#out+1]=("now %.3f black=%s"):format(n.R,tostring(c.bLowerHemisphereIsBlack))
   end
  end
 end
 return #out==0 and "no sky light" or table.concat(out,"\\n")
"""
run = Run(Path(sys.argv[1]))
word = sys.argv[2]
for line in run.g.ask(BODY, sys.argv[3] if word == "grey" else word).splitlines():
    say("SKY", line)
