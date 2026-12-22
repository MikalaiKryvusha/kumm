"""Place creatures that cast on themselves in a fight and follow every change of their effect: komp_watch_effects.py <run folder> <base> <count> <seconds> [startcombat].

[TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_game_en.md, five ghosts]
Reports each placed creature's effect form, our overlay and the materials that differ from its first look. The hero gets tgm first in the same boot.
"""
from pathlib import Path
import collections
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_live import Live, scene

BODY = r"""
 local ok,res=pcall(function()
  local function id(o) return valid(o) and o:GetFName():ToString() or "-" end
  local mesh=StaticFindObject("/Script/Engine.MeshComponent")
  local rows={}
  for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
   if valid(p) and valid(p.StatusEffectComponent) and valid(p.ActorValuesPairingComponent)
    and valid(p.ActorValuesPairingComponent.ObjectRefComponent) and p.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance>=0xff000000 then
    local c,top=p.StatusEffectComponent,p.HighestPriorityStatusEffect
    local out={("%08x"):format(p.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance),id(p),
     (valid(top) and id(top.StatusEffectForm) or "-"),id(c.Form),tostring(c.MaterialSwitchIsFading),tostring(p.ActorValuesPairingComponent:GetIntModifiedActorValue(8))}
    local list={p} local kids={} p:GetAttachedActors(kids,true,true)
    for _,e in ipairs(kids) do list[#list+1]=e:get() end
    for _,a in ipairs(list) do if valid(a) then for _,e in ipairs(a:K2_GetComponentsByClass(mesh)) do
     local m=e:get()
     if valid(m) and m:IsVisible() then for i=0,m:GetNumMaterials()-1 do
      local w=m:GetMaterial(i)
      local parent=valid(w) and w.Parent
      out[#out+1]=id(a):gsub("_C_%d+$","").."/"..id(m).."/"..i.."="..id(w):gsub("_%d%d%d+$","").."<"..(valid(parent) and id(parent) or "-")..(m.DitherScale~=0 and " DITHER" or "")..(valid(m.OverlayMaterial) and " over:"..id(m.OverlayMaterial) or "")
     end end
    end end end
    rows[#rows+1]=table.concat(out,";")
   end
  end
  return table.concat(rows,"\n")
 end)
 return tostring(res)
"""
g = Live(sys.argv[1])
base_id, count, limit = sys.argv[2], sys.argv[3], float(sys.argv[4])
g.ready()
g.say = lambda *a: None
old = {r.split(";")[0] for r in g.lua(BODY)[3:].splitlines() if ";" in r}
assert scene.send("kcscmd", f"player.placeatme {base_id} {count}") == "OK submitted"
start, first, last, forms, ours, seen = time.time(), {}, {}, collections.Counter(), 0, set()
fought = "startcombat" not in sys.argv
while time.time() - start < limit:
    rows = {}
    for r in g.lua(BODY)[3:].splitlines():
        cells = r.split(";")
        if len(cells) > 6 and cells[0] not in old:
            rows[cells[0]] = cells[1:6], collections.Counter(cells[6:])
    for ref, (head, parts) in rows.items():
        if ref not in first and head[1] == "-" and head[2] == "-" and sum(parts.values()):
            first[ref] = parts
        ours += any("KOMPChameleon" in k for k in parts)
        diff = len(parts - first.get(ref, parts))
        look = tuple(sorted(parts))
        key = (tuple(head[1:4]), diff, look)
        if last.get(ref) != key:
            last[ref] = key
            print(f"{time.time() - start:5.1f}", ref, head[0], "top", head[1], "form", head[2], "fading", head[3], "hp", head[4],
                  "parts", sum(parts.values()), "changed", diff, [k.split("/", 1)[1] for k in sorted(parts)][:4], flush=True)
        if head[1] != "-":
            seen.add(ref)
    if not fought and rows and time.time() - start > 5:
        for ref in rows:
            scene.send("kcscmd", "prid " + ref)
            time.sleep(.3)
            scene.send("kcscmd", "startcombat player")
            time.sleep(.3)
        fought = True
    time.sleep(.35)
returned = [r for r in seen if last[r][0][0] == "-" and last[r][1] == 0]
print("UNDER AN EFFECT", len(seen), "RETURNED TO THE FIRST LOOK", len(returned), "OUR OVERLAY SEEN", ours)
