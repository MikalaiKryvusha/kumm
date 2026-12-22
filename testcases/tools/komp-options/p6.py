"""p6.py <run>: a target at arm's length, two strikes with the poisoned weapon. Prints the target's health and the poison flag after each."""
import sys
import time

sys.path[:0] = ["testcases/tools", "testcases/tools/komp-combat"]
from cases import AIM, Combat
from komp_live import scene

g = Combat(".work/komp042/_work/runs/" + sys.argv[1])
FLAG = """local r={} local m=FindFirstOf("VInventoryMenuViewModel") for _,e in ipairs(m:GetInventory()) do local x=e:get()
 if x.bIsEquiped and x.Name:ToString():find("еч") then r[#r+1]=x.Name:ToString().." flags="..x.StatusFlags end end return table.concat(r," | ")"""
STATE = """local ref=arg for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then local o=p.ActorValuesPairingComponent.ObjectRefComponent
 if valid(o) and ("%08x"):format(o.FormIDInstance)==ref then local v=p.ActorValuesPairingComponent local r={} for i=0,10 do r[#r+1]=i.."="..v:GetIntModifiedActorValue(i) end return table.concat(r," ") end end end return "gone" """
if "again" not in sys.argv:
    g.place("0003DB2B", "95")
NEAR = """local pc=controller() local h=pc:K2_GetPawn() for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do if valid(p) and valid(p.ActorValuesPairingComponent) then local o=p.ActorValuesPairingComponent.ObjectRefComponent
 if valid(o) and ("%08x"):format(o.FormIDInstance)==arg then local a,b=h:K2_GetActorLocation(),p:K2_GetActorLocation() local dx,dy=a.X-b.X,a.Y-b.Y local d=math.sqrt(dx*dx+dy*dy)
 return tostring(h:K2_TeleportTo({X=b.X+dx/d*100,Y=b.Y+dy/d*100,Z=b.Z+20},h:K2_GetActorRotation())) end end end return "gone" """
print("near", g.lua(NEAR, g.state["target"]))
time.sleep(1.5)
print(scene.send("draw"))
time.sleep(2)
ref = g.state["target"]
print("before", g.lua(STATE, ref))
for n in (1, 2):
    g.lua(AIM, f"{ref} body")
    g.press("Combat/IA_Game_Combat_Attack", 3)
    time.sleep(2.2)
    print("strike", n, g.lua(STATE, ref))
g.still("P6_strike", 960)
