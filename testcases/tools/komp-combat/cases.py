"""Live cases of KrinikOblivionCombat: cases.py <run folder> <case> [arguments]. The run comes from komp_run.ps1 + komp_enter.py.

  first                     C0, C2, C3, C5 and the count for C1 in one go, prints what holds and what does not
  ready                     bow, arrows, sword, spells, skills, mortal combat AI off, the view free of the mouse
  place [base]              a target that survives everything, remembered for the next cases
  shot head|body [n]        n full draws at that part of the target
  swap                      a shot, the sword in the hand before the arrow lands
  spell <form> [n]          select the spell and cast it at the target
  crouch on|off             wait until the hero really is in that posture
  skill <name> <value>
  walk <frames> [walk|run]  forward, for the detection lines
  look                      posture, distance to the target, its health
  log [pattern]             new lines of CombatProbe and KrinikOblivionCombat since the last call
Input goes through Enhanced Input, so the keys the player has bound do not matter. [NOT-TESTED]

Learned on 22 December with the soul gems: the view can turn by itself through the look input, a target walks, `prid` with
`setav` does not reach a placed actor. So the look input is off, the aim is taken anew on every frame, and the target is
TestArena02 of the game with 34464 health.
"""
import json
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from komp_live import Live, scene  # noqa: E402

MSPR = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/MSPR/logs/MSPR.log")
BOW, ARROWS, SWORD, TARGET = "00025231", "00017829", "00000C0C", "000274CC"
FIRE = "000A97E2"  # StandardFireDamageTarget4Expert, 70 at once
# An error inside the remote blocks it until the game exits, so every script answers with text instead.
SAFE = "local ok,answer=pcall(function()\n%s\nend) return ok and tostring(answer) or 'LUA '..tostring(answer)"
FIND = r"""
 local ref,part,action,first,last,total=arg:match("^(%S*) ?(%S*) ?(%S*) ?(%d*) ?(%d*) ?(%d*)$")
 local pc=controller() local h=pc:K2_GetPawn() local best
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==ref then best=p end
  end
 end
"""
# Aim at the part on every frame and hold the input from frame first to frame last.
TRACK = FIND + r"""
 if not best then return "gone" end
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/"..action.."."..action:match("[^/]+$"))
 if not valid(input) or not valid(ia) then return "no input" end
 local bone=part=="head" and "head" or "spine_02"
 local socket=best.Mesh:DoesSocketExist(FName(bone)) and FName(bone) or nil
 first,last,total=tonumber(first),tonumber(last),tonumber(total)
 local n=0
 local function frame()
  n=n+1
  if n>total or not valid(best) or not valid(pc) then return end
  local t=socket and best.Mesh:GetSocketLocation(socket) or best:K2_GetActorLocation()
  local c=pc.PlayerCameraManager:GetCameraLocation()
  local x,y,z=t.X-c.X,t.Y-c.Y,t.Z+(part=="head" and 6 or 0)-c.Z
  pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0})
  if n>=first and n<=last then input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return socket and "aiming at "..bone or "aiming at the middle"
"""
# One aim without following, komp-options/p6.py uses it.
AIM = FIND + r"""
 if not best then return "gone" end
 local bone=part=="head" and "head" or "spine_02"
 local t=best.Mesh:DoesSocketExist(FName(bone)) and best.Mesh:GetSocketLocation(FName(bone)) or best:K2_GetActorLocation()
 local c=pc.PlayerCameraManager:GetCameraLocation()
 local x,y,z=t.X-c.X,t.Y-c.Y,t.Z+(part=="head" and 6 or 0)-c.Z
 pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0})
 return "aimed at "..part
"""
PRESS = r"""
 local action,frames=arg:match("^(%S+) (%d+)$")
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/"..action.."."..action:match("[^/]+$"))
 if not valid(input) or not valid(ia) then return "no input" end
 local left=tonumber(frames)
 local function frame()
  if left<=0 or not valid(input) then return end
  left=left-1
  input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "pressing "..frames
"""
LOOK = FIND + r"""
 local out=("crouched=%s walking=%s"):format(tostring(h.bIsCrouched),tostring(pc:IsWalking()))
 if best then
  local a,b=h:K2_GetActorLocation(),best:K2_GetActorLocation()
  out=out..(" distance=%.0f health=%d dead=%s"):format(math.sqrt((a.X-b.X)^2+(a.Y-b.Y)^2+(a.Z-b.Z)^2),
   best.ActorValuesPairingComponent:GetIntModifiedActorValue(8),tostring(best:IsDead()))
 end
 return out
"""
# In front of the target or behind its back, part is the distance.
STEP = FIND + r"""
 if not best then return "gone" end
 local d,b=tonumber(part),best:K2_GetActorLocation()
 local yaw=math.rad(best:K2_GetActorRotation().Yaw) local side=action=="behind" and -1 or 1
 h:K2_TeleportTo({X=b.X+math.cos(yaw)*d*side,Y=b.Y+math.sin(yaw)*d*side,Z=b.Z+30},h:K2_GetActorRotation())
 return action.." at "..part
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

    def ask(self, body, arg=""):
        answer = self.lua(SAFE % body, arg)
        if not answer.startswith("OK ") or answer.startswith("OK LUA"):
            raise RuntimeError(answer)
        return answer[3:]

    def console(self, line):
        answer = scene.send("kcscmd", line)
        assert answer == "OK submitted", answer
        time.sleep(.35)

    def press(self, action, frames=2):
        self.ask(PRESS, f"{action} {frames}")

    def track(self, part, action, first, last, total):
        """At 60 frames per second or less the aim runs total/60 s or longer."""
        return self.ask(TRACK, f"{self.state['target']} {part} {action} {first} {last} {total}")

    def look(self):
        return self.ask(LOOK, str(self.state.get("target", "")))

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
        for line in ("player.setav strength 200", "player.setav health 5000", f"player.additem {BOW} 1", f"player.additem {ARROWS} 200",
                     f"player.additem {SWORD} 1", "player.setav marksman 60", "player.setav sneak 50", "player.setav destruction 100",
                     "player.setav magicka 9000", "player.addspell " + FIRE, f"player.equipitem {ARROWS}", f"player.equipitem {BOW}"):
            self.console(line)
        if not self.state.get("calm"):  # a toggle
            self.console("tcai")
            self.keep(calm=True)
        self.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
        time.sleep(1.5)
        self.say(scene.send("draw"))
        time.sleep(2)
        self.say(scene.send("gear")[:300])

    def place(self, base=TARGET, distance=300):
        before, fresh = set(self.ask(NEW).split()), set()
        self.console(f"player.placeatme {base} 1 {distance} 0")
        for _ in range(12):
            time.sleep(.5)
            fresh = set(self.ask(NEW).split()) - before
            if fresh:
                break
        assert len(fresh) == 1, f"new actors: {fresh}"
        self.keep(target=fresh.pop())
        time.sleep(2)
        self.look()

    def step(self, distance=350, side="front"):
        self.ask(STEP, f"{self.state['target']} {distance} {side}")
        time.sleep(.6)

    def crouch(self, want):
        for _ in range(4):
            if f"crouched={'true' if want == 'on' else 'false'}" in self.look():
                return
            self.press("Movement/IA_Game_Movement_Crouch")
            time.sleep(1.2)
        raise AssertionError("the posture did not change")

    def shot(self, part, count=1, then=None):
        """Full draws. Returns the HIT lines."""
        out = []
        for _ in range(int(count)):
            self.track(part, "Combat/IA_Game_Combat_Attack", 25, 155, 230)
            time.sleep(155 / 60 + .25)
            if then:
                then()
            time.sleep(2.2)
            out += [s for s in self.log("DAMAGE|SNEAK|HIT|headshot|sneak shot|crosshair|FAULT") if " HIT hit" in s or s.startswith("HIT")]
        self.look()
        return out

    def swap(self):
        return self.shot("body", then=lambda: scene.send("kcscmd", f"player.equipitem {SWORD}"))

    def spell(self, form=FIRE, count=1):
        """Returns the EFFECT and TAKEN lines."""
        out = []
        self.console("SelectPlayerSpell " + form)
        for _ in range(int(count)):
            self.track("body", "Combat/IA_Game_Combat_Cast", 20, 24, 75)
            time.sleep(3.2)
            out += [s for s in self.log("EFFECT|TAKEN|spell|line|AddNotification|FAULT") if "EFFECT cast" in s or "TAKEN" in s]
        return out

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

    def first(self):
        """The first game run in one go. A failed case is reported and the next one goes on."""
        def number(rows, name):
            return [float(m.group(1)) for s in rows if (m := re.search(name + r" x?([\d.]+)", s))]

        def verdict(case, ok, *facts):
            result.append((case, ok))
            print("PASS" if ok else "FAIL", case, *facts, flush=True)

        def near(value, want):
            return abs(value - want) <= .05 * want

        result = []
        film = self.record("combat_first", 170)
        self.log("SETTING|watching|point|refused")
        self.ready_up()
        self.place()
        self.crouch("off")
        self.step(350)
        taken = {}
        for part in ("body", "head"):
            rows = self.shot(part, 2)
            taken[part] = number(rows, "taken")
        if all(taken.values()):
            verdict("C0 head to body, seen", near(max(taken["head"]) / max(taken["body"]), 2), taken)
        else:
            verdict("C0 head to body, seen", False, "a shot missed", taken)
        # From behind and crouched. Whether the game takes it as hidden stands in the SNEAK and HIT lines.
        self.crouch("on")
        hidden = {}
        for part in ("body", "head"):
            self.step(700, "behind")
            time.sleep(3)
            rows = self.shot(part)
            hidden[part] = number(rows, "taken")
            print("sneak", number(rows, "sneak"), flush=True)
        ok = all(hidden.values())
        verdict("C2 head to body, hidden", ok and near(max(hidden["head"]) / max(hidden["body"]), 2), hidden)
        self.step(900, "behind")
        time.sleep(3)
        rows = self.swap()
        verdict("C3 sword drawn in flight", any(x > 1 for x in number(rows, "sneak")), number(rows, "sneak"))
        self.console(f"player.equipitem {BOW}")
        self.skill("sneak", 50)
        self.step(500, "behind")
        time.sleep(3)
        unseen = number([s for s in self.spell() if "EFFECT cast" in s and "FIDG" in s], "left")
        self.crouch("off")
        self.step(350)
        time.sleep(2)
        seen = number([s for s in self.spell() if "EFFECT cast" in s and "FIDG" in s], "left")
        verdict("C5 hidden spell to seen, 100 and 50", bool(unseen and seen) and near(unseen[0] / seen[0], 2.5), unseen, seen)
        self.walk(150, "walk")
        self.walk(150)
        text = MSPR.read_text("utf-8", "replace")
        calls, wrong = max(((int(a), int(b)) for a, b in re.findall(r"calls (\d+), mirror wrong (\d+)", text)), default=(0, 0))
        verdict("C1 mirror of the detection formula", calls > 50 and not wrong, f"{calls} calls, {wrong} different")
        for s in re.findall(r".*(?:FAULT|worst).*", text)[-6:]:
            print("   ", s[-200:])
        self.ask("controller():SetIgnoreLookInput(false) return 'look input on'")
        film.wait(180)
        print("RESULT", sum(ok for _, ok in result), "of", len(result), flush=True)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    g = Combat(sys.argv[1])
    getattr(g, {"ready": "ready_up"}.get(sys.argv[2], sys.argv[2]))(*sys.argv[3:])
