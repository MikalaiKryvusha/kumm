"""Live cases of KrinikOblivionCombat: cases.py <run folder> <case> [arguments]. The run comes from komp_run.ps1 + komp_enter.py.

  place [base] [distance]   a target in front of the hero, its health raised, remembered for the next cases
  ready                     bow, arrows, sword, spells, skills, mortal combat AI off
  shot head|body [n]        n full draws at that part of the target
  swap                      a hidden shot from afar, the sword in the hand before the arrow lands
  spell <form> [n]          select the spell and cast it at the target
  crouch on|off             wait until the hero really is in that posture
  skill <name> <value>
  walk <frames> [walk|run]  forward, for the detection lines
  look                      posture, distance to the target, its health
  log [pattern]             new lines of CombatProbe and KrinikOblivionCombat since the last call
Input goes through Enhanced Input, so the keys the player has bound do not matter. [NOT-TESTED]
"""
import json
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from komp_live import Live, scene  # noqa: E402

MSPR = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/MSPR/logs/MSPR.log")
BOW, ARROWS, SWORD = "00025231", "00017829", "00000C0C"
PRESS = r"""
 local action,frames=arg:match("^(%S+) (%d+)$")
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/"..action.."."..action:match("[^/]+$"))
 assert(valid(input) and valid(ia),"no input action "..action)
 local left=tonumber(frames)
 local function frame()
  if left<=0 or not valid(input) then return end
  left=left-1
  input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame()
 return "pressing "..frames
"""
FIND = r"""
 local function target(ref)
  for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
   if valid(p) and valid(p.ActorValuesPairingComponent) then
    local o=p.ActorValuesPairingComponent.ObjectRefComponent
    if valid(o) and ("%08x"):format(o.FormIDInstance)==ref then return p end
   end
  end
  error("target "..ref.." is not in the world")
 end
"""
AIM = FIND + r"""
 local ref,part=arg:match("^(%S+) (%S+)$")
 local pc=controller() local p=target(ref)
 local bone=part=="head" and "head" or "spine_02"
 assert(p.Mesh:DoesSocketExist(FName(bone)),"no bone "..bone)
 local a=p.Mesh:GetSocketLocation(FName(bone))
 local rise=part=="head" and 6 or 0
 local c=pc.PlayerCameraManager:GetCameraLocation()
 local dx,dy,dz=a.X-c.X,a.Y-c.Y,a.Z+rise-c.Z
 local d=math.sqrt(dx*dx+dy*dy)
 pc:SetControlRotation({Pitch=math.deg(math.atan(dz,d)),Yaw=math.deg(math.atan(dy,dx)),Roll=0})
 return ("aimed %s at %.0f"):format(part,d)
"""
LOOK = FIND + r"""
 local pc=controller() local h=pc:K2_GetPawn()
 local out=("crouched=%s walking=%s"):format(tostring(h.bIsCrouched),tostring(pc:IsWalking()))
 if arg~="" then
  local p=target(arg)
  local a,b=h:K2_GetActorLocation(),p:K2_GetActorLocation()
  out=out..(" distance=%.0f health=%d dead=%s"):format(math.sqrt((a.X-b.X)^2+(a.Y-b.Y)^2+(a.Z-b.Z)^2),
   p.ActorValuesPairingComponent:GetIntModifiedActorValue(8),tostring(p:IsDead()))
 end
 return out
"""
NEW = r"""
 local rows={}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and o.FormIDInstance>=0xff000000 then rows[#rows+1]=("%08x"):format(o.FormIDInstance) end
  end
 end
 return table.concat(rows," ")
"""


class Combat(Live):
    def __init__(self, run):
        super().__init__(run)
        self.state_file = self.run / "combat.json"
        self.state = json.loads(self.state_file.read_text()) if self.state_file.exists() else {"log": 0}

    def keep(self, **values):
        self.state.update(values)
        self.state_file.write_text(json.dumps(self.state))

    def console(self, line):
        answer = scene.send("kcscmd", line)
        assert answer == "OK submitted", answer
        time.sleep(.35)

    def press(self, action, frames=2):
        self.lua(PRESS, f"{action} {frames}")

    def look(self):
        return self.lua(LOOK, self.state.get("target", ""))

    def log(self, pattern="."):
        with MSPR.open("rb") as f:
            f.seek(self.state["log"])
            text = f.read().decode("utf-8", "replace")
            self.keep(log=f.tell())
        lines = [s.split(" INFO  ", 1)[-1] for s in text.splitlines() if re.search(r"CombatProbe|KrinikOblivionCombat|SDK|FAULT|handler", s)]
        for s in lines:
            if re.search(pattern, s):
                print("   ", s[:260], flush=True)
        return lines

    def ready_up(self):
        self.ready()
        for line in (f"player.additem {BOW} 1", f"player.additem {ARROWS} 100", f"player.additem {SWORD} 1", "player.setav marksman 60",
                     "player.setav sneak 50", "player.setav destruction 100", "player.setav magicka 2000", f"player.equipitem {ARROWS}",
                     f"player.equipitem {BOW}", "tcai"):
            self.console(line)
        time.sleep(1.5)
        self.say(scene.send("draw"))
        time.sleep(2)
        self.say(scene.send("gear")[:300])

    def place(self, base="0003DB2B", distance="350"):
        before = set(self.lua(NEW)[3:].split())
        self.console(f"player.placeatme {base} 1 {distance} 0")
        for _ in range(12):
            time.sleep(.5)
            fresh = set(self.lua(NEW)[3:].split()) - before
            if fresh:
                break
        assert len(fresh) == 1, f"new actors: {fresh}"
        ref = fresh.pop()
        self.keep(target=ref)
        self.console("prid " + ref)
        self.console("setav health 5000")
        time.sleep(1.5)
        self.look()

    def crouch(self, want):
        for _ in range(4):
            if f"crouched={'true' if want == 'on' else 'false'}" in self.look():
                return
            self.press("Movement/IA_Game_Movement_Crouch")
            time.sleep(1.2)
        raise AssertionError("the posture did not change")

    def shot(self, part, count="1", frames=130, then=None):
        for _ in range(int(count)):
            self.lua(AIM, f"{self.state['target']} {part}")
            self.press("Combat/IA_Game_Combat_Attack", frames)
            time.sleep(frames / 65 + .1)
            if then:
                then()
            time.sleep(1.6)
            self.look()
            self.log("DAMAGE|SNEAK|HIT|headshot|sneak shot|crosshair|FAULT")

    def swap(self):
        self.shot("body", then=lambda: scene.send("kcscmd", f"player.equipitem {SWORD}"))

    def spell(self, form, count="1"):
        self.console("player.addspell " + form)
        self.console("SelectPlayerSpell " + form)
        for _ in range(int(count)):
            self.lua(AIM, f"{self.state['target']} body")
            self.press("Combat/IA_Game_Combat_Cast", 4)
            time.sleep(3)
            self.look()
            self.log("EFFECT|TAKEN|spell|line|AddNotification|FAULT")

    def skill(self, name, value):
        self.console(f"player.setav {name} {value}")

    def walk(self, frames, pace="run"):
        if f"walking={'true' if pace == 'walk' else 'false'}" not in self.look():
            self.press("Movement/IA_Game_Movement_ToggleWalk")
            time.sleep(.4)
        self.press("Movement/IA_Game_Movement_MovementForward", int(frames))
        time.sleep(int(frames) / 65 + .5)
        self.look()
        self.log("PAIR|MIRROR")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    g = Combat(sys.argv[1])
    getattr(g, {"ready": "ready_up"}.get(sys.argv[2], sys.argv[2]))(*sys.argv[3:])
