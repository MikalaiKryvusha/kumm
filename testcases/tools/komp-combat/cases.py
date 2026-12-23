"""Live cases of KrinikOblivionCombat: cases.py <run folder> <case> [arguments]. The run comes from komp_run.ps1 + komp_enter.py.

  first                     C0, C2, C3, C5 and the count for C1 in one go, prints what holds and what does not
  twenty [heads]            head shots at 100, 250 and 600 units until so many heads are hit: each doubled once, none late
  ready                     bow, arrows, sword, spells, skills, mortal combat AI off, the view free of the mouse
  place [base]              a target that survives everything, remembered for the next cases
  shot head|body [n]        n full draws at that part of the target
  swap                      a shot, the sword in the hand before the arrow lands
  spell <form> [n]          select the spell and cast it at the target
  crouch on|off             wait until the hero really is in that posture
  skill <name> <value>
  walk <frames> [walk|run]  forward, for the detection lines
  loot <aim>                shoot a mortal man in the head or body until he falls, pictures of the arrows in him and of his pockets
  look                      posture, distance to the target, its health
  log [pattern]             new lines of CombatProbe and KrinikOblivionCombat since the last call
Input goes through Enhanced Input, so the keys the player has bound do not matter. [NOT-TESTED]

Learned on 22 December with the soul gems: the view can turn by itself through the look input, a target walks, `prid` with
`setav` does not reach a placed actor. So the look input is off, the aim is taken anew on every frame, and the target is
TestArena02 of the game with 34464 health.
"""
import json
import math
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from komp_live import Live, scene  # noqa: E402

MSPR = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/MSPR/logs/MSPR.log")
BOW, ARROWS, SWORD, TARGET = "00025231", "00017829", "00000C0C", "000274CC"
VICTIM = "00009ADD"  # TESTNecromancer7, 54 health, no arrows of his own (komp_people.py)
FIRE = "000A97E2"  # StandardFireDamageTarget4Expert, 70 at once
# An error inside the remote blocks it until the game exits, so every script answers with text instead.
SAFE = "local ok,answer=pcall(function()\n%s\nend) return ok and tostring(answer) or 'LUA '..tostring(answer)"
FIND = r"""
 local ref,part,action,first,last,total,swap=arg:match("^(%S*) ?(%S*) ?(%S*) ?(%d*) ?(%d*) ?(%d*) ?(%x*)$")
 local pc=controller() local h=pc:K2_GetPawn() local best
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==ref then best=p end
  end
 end
"""
# Aim at the part on every frame and hold the input from first to last, all three in sixtieths of a second: the frame rate moves.
TRACK = FIND + r"""
 if not best then return "gone" end
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/"..action.."."..action:match("[^/]+$"))
 if not valid(input) or not valid(ia) then return "no input" end
 -- head100_8: 100 units above the bone and 8 to the left of it, an arrow lands below and to the right of the crosshair
 local lift,left=tonumber(part:match("%d+")) or 0,tonumber(part:match("_(%d+)")) or 0 part=part:match("%a+")
 -- people have head and spine_02, creatures Head_M and other backs
 local bone,socket="",nil
 for _,name in ipairs(part=="head" and {"head","Head_M","Head","head_01"} or {"spine_02","Spine_02","Spine2_M","Chest_M"}) do
  if not socket and best.Mesh:DoesSocketExist(FName(name)) then bone,socket=name,FName(name) end
 end
 first,last,total=tonumber(first),tonumber(last),tonumber(total)
 local began=os.clock()
 local function frame()
  local n=(os.clock()-began)*60
  if n>total or not valid(best) or not valid(pc) then return end
  local t=socket and best.Mesh:GetSocketLocation(socket) or best:K2_GetActorLocation()
  local c=pc.PlayerCameraManager:GetCameraLocation()
  local x,y,z=t.X-c.X,t.Y-c.Y,t.Z+lift-c.Z
  local d=math.sqrt(x*x+y*y) x,y=x+y/d*left,y-x/d*left
  pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0})
  if n>=first and n<=last then input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) end
  if n>last+4 and swap~="" then engineCommand("player.equipitem "..swap) swap="" end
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
 local out=("frozen=%s crouched=%s walking=%s"):format(tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()),
  tostring(h.bIsCrouched),tostring(pc:IsWalking()))
 if best then
  local a,b=h:K2_GetActorLocation(),best:K2_GetActorLocation()
  out=out..(" distance=%.0f health=%d dead=%s"):format(math.sqrt((a.X-b.X)^2+(a.Y-b.Y)^2+(a.Z-b.Z)^2),
   best.ActorValuesPairingComponent:GetIntModifiedActorValue(8),tostring(best:IsDead()))
 end
 return out
"""
# In front of the target, behind its back or at its left or right flank, part is the distance. The engine refuses a place inside a slope and leaves the hero where he
# is (run c5 of 23 December), so higher places and then other directions are tried. He falls the rest of the way.
STEP = FIND + r"""
 if not best then return "gone" end
 local d,b=tonumber(part),best:K2_GetActorLocation()
 local yaw=math.rad(best:K2_GetActorRotation().Yaw+(({behind=180,left=-90,right=90})[action] or 0))
 for _,turn in ipairs({0,25,-25,50,-50}) do
  local a=yaw+math.rad(turn)
  for _,up in ipairs({30,130,260,420}) do
   if h:K2_TeleportTo({X=b.X+math.cos(a)*d,Y=b.Y+math.sin(a)*d,Z=b.Z+up},h:K2_GetActorRotation()) then
    return ("%s at %s, %d degrees aside, %d up"):format(action,part,turn,up)
   end
  end
 end
 return "no free place "..action.." at "..part
"""
# The target neither walks away nor falls, it still sees and hears.
HOLD = FIND + r"""
 if not best then return "gone" end
 local m=best.CharacterMovement m.MaxWalkSpeed=0 m.MaxAcceleration=0
 return "the target stands"
"""
# 0 is the first person, 1 and 2 the near and the far third. Only the player's own action switches it: SwitchPOV called from here
# left a body without a head and a camera behind it.
VIEW = r"""
 local pc=controller() pc.PlayerCameraManager:StopVanityCameraTimer()
 local c,p=pc.PlayerCameraManager:GetCameraLocation(),pc:K2_GetPawn():K2_GetActorLocation()
 return ("pov %d away %.0f"):format(pc.POV,math.sqrt((c.X-p.X)^2+(c.Y-p.Y)^2))
"""
# The hero's number as the game counts with it, by the index of the actor value.
VALUE = "return tostring(controller():K2_GetPawn().ActorValuesPairingComponent:GetIntModifiedActorValue(tonumber(arg)))"
VALUES = {"destruction": 22, "marksman": 28, "sneak": 31}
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


# `disable` leaves the body standing where it was. In run c8 one old target filled the picture and another took the arrow of the next film.
AWAY = """
 local n,said=0,{}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and (("%08x"):format(o.FormIDInstance)==arg or arg=="all" and o.FormIDInstance>=0xff000000) then
    local t=p:K2_GetActorLocation() n=n+1
    p.CharacterMovement:StopMovementImmediately() p.CharacterMovement:DisableMovement()
    local went=p:K2_TeleportTo({X=t.X+n*400,Y=t.Y,Z=t.Z+9000},p:K2_GetActorRotation())
    -- In run c9 the answer was «1 moved away» five times and all five stood in the next films, so nobody sees or touches them either.
    p:SetActorHiddenInGame(true) p:SetActorEnableCollision(false)
    local own={} pcall(function() p:GetAttachedActors(own,true,true) end)
    for _,e in ipairs(own) do local a=e:get() if valid(a) then a:SetActorHiddenInGame(true) end end
    said[#said+1]=("teleport %s hidden %s, %d things of his"):format(tostring(went),tostring(p.bHidden),#own)
   end
  end
 end
 return n.." moved away "..table.concat(said," ")
"""


def number(rows, name):
    return [float(m.group(1)) for s in rows if (m := re.search(name + r" x?([\d.]+)", s))]


def near(value, want):
    return abs(value - want) <= .05 * want


class Combat(Live):
    def __init__(self, run):
        super().__init__(run)
        self.result = []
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
        scene.channel.wait(20)  # giving the bow or the sword cost one frame of 1.4 s on 22 December
        answer = scene.send("kcscmd", line)
        assert answer == "OK submitted", answer
        time.sleep(.35)

    def press(self, action, frames=2):
        self.ask(PRESS, f"{action} {frames}")

    def track(self, part, action, first, last, total, swap=""):
        """swap: taken into the hand 4/60 s after the input ends."""
        return self.ask(TRACK, f"{self.state['target']} {part} {action} {first} {last} {total} {swap}".rstrip())

    def look(self):
        return self.ask(LOOK, str(self.state.get("target", "")))

    def log(self, pattern="."):
        with MSPR.open("rb") as f:
            f.seek(self.state["log"])
            text = f.read().decode("utf-8", "replace")
            self.keep(log=f.tell())
        lines = self.last = [s.split(" INFO  ", 1)[-1] for s in text.splitlines() if re.search(r"CombatProbe|KrinikOblivionCombat|KrinikOblivionStealth|SDK|FAULT|handler", s)]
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
        self.first_person()
        self.say(scene.send("draw"))
        time.sleep(2)
        self.say(scene.send("gear")[:300])

    def place(self, base=TARGET, distance=300, hold=True):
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
        if hold:
            self.ask(HOLD, self.state["target"])
        self.look()

    def level(self):
        """Flags, the game's and the module's last detection level of the target for the hero, None while the game did not ask."""
        with MSPR.open("rb") as f:
            f.seek(max(0, MSPR.stat().st_size - 200000))
            text = f.read().decode("utf-8", "replace")
        rows = re.findall(rf"PAIR {self.state['target'].upper()} flags (\w+) .* game (-?\d+) ours (-?\d+)", text)
        return (rows[-1][0], int(rows[-1][1]), int(rows[-1][2])) if rows else None

    def hidden_target(self, distance, side="behind", dim=95, hour=1):
        """[NOT-TESTED] A new target that has never noticed the hero. Run c3 of 23 December: a target that had seen him six seconds before
        gave no sneak bonus although it had lost him, and while an earlier target still fought him the game let nobody sneak (flag 10).
        So first the old target goes and the fight ends, then night, a dim hero and his posture, the new target comes last.
        A target that begins to fight never stops, the combat AI is off: in run c8 the hero fell from a rock behind it, it heard him and stood
        in its fight for two minutes. Such a target is given up for a new one."""
        now = away = None
        for _ in range(3):
            self.clear()
            self.quiet()
            self.console(f"set gamehour to {hour}")
            self.skill("chameleon", dim)  # with 60 at 400 units the target still saw him, level 8 on 22 December
            self.ground(distance)
            self.crouch("on")
            self.place()
            for _ in range(3):
                self.step(distance, side)
                self.crouch("on")  # the teleport ends the posture
                for _ in range(4):
                    time.sleep(1)
                    now, away = self.level(), int(re.findall(r"distance=(\d+)", self.look())[0])
                    if now and now[2] < 0 and not int(now[0], 16) & 0x10 and away < 1.5 * distance:
                        self.say("hidden", *now, "distance", away)
                        return
                if now and int(now[0], 16) & 0x10:
                    break
        raise AssertionError(f"the target still sees the hero or stands elsewhere: {now} at {away}")

    def ground(self, distance):
        """Where the hero stands before a target comes. Here: where he is."""

    def quiet(self, longest=75):
        """A fight goes on for 40 to 60 s after its last enemy is gone (run c7b), and the game lets nobody sneak in it."""
        ends = time.time() + longest
        while time.time() < ends:
            self.log("^$")
            time.sleep(2.5)
            if not any(int(f, 16) & 0x10 for s in self.log("^$") for f in re.findall(r"PAIR \w+ flags (\w+)", s)):
                return
        self.say("somebody still fights the hero after", longest, "s")

    def verdict(self, case, ok, *facts):
        self.result.append((case, bool(ok)))
        print("PASS" if ok else "FAIL", case, *facts, flush=True)

    def hidden_pair(self):
        """C2. A new target each time: the first arrow warns the one it hits. From behind at 600 units an arrow aimed 9 above the head went
        into the neck and one into the spine (runs c4 and c3), so the aim rises until the module names the head."""
        hidden, bones = {"body": [], "head": []}, []
        for part, aim in (("body", "body"), ("head", "head16"), ("head", "head22"), ("head", "head28"), ("head", "head12")):
            if hidden[part]:
                continue
            self.hidden_target(600)
            rows = self.shot(aim)
            bone = re.findall(r"arrow into «([^»]*)»", "\n".join(self.last))
            bones.append((aim, bone, number(rows, "sneak"), number(rows, "taken")))
            print("hidden shot", *bones[-1], flush=True)
            if part == "body" or bone and "head" in bone[-1].lower():
                hidden[part] = number(rows, "taken")
        self.verdict("C2 head to body, hidden", all(hidden.values()) and near(max(hidden["head"]) / max(hidden["body"]), 2), hidden, bones)

    def clear(self):
        """Takes the last target out of the world and ends every fight with the hero."""
        old = self.state.get("target")
        if old:
            self.console(f"prid {old}")
            self.console("disable")
            self.console(f'"{old}".kill')  # the living go on looking for the hero, disabled and hidden, and the game asks them all in turn (run c10)
            self.ask(AWAY, old)
            self.keep(target="")
        self.console("player.scaonactor")
        time.sleep(1.5)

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

    def first_person(self):
        """In the third person the hero's own head covers the crosshair, and the game takes the camera behind an idle hero."""
        for _ in range(4):
            view = self.ask(VIEW)
            pov, away = map(int, re.findall(r"[0-9]+", view))
            if pov == 0 and away < 40:
                return
            self.press("Actions/IA_Game_Actions_TogglePOV", 1)
            time.sleep(1.5)
        raise AssertionError("no first person: " + view)

    def shot(self, part, count=1, swap=""):
        """Full draws. Returns the HIT lines."""
        out = []
        for _ in range(int(count)):
            self.first_person()
            self.track(part, "Combat/IA_Game_Combat_Attack", 25, 155, 230, swap)
            time.sleep(155 / 60 + 2.4)
            out += [s for s in self.log("DAMAGE|SNEAK|HIT|SEND|TOUCH|touch|arrow into|headshot|sneak attack|line|crosshair|FAULT")
                    if " HIT hit" in s or s.startswith("HIT")]
        self.look()
        return out

    def twenty(self, heads=20, module=True):
        """C0 as a series. An arrow lands where it lands: the bone of its own line says what the damage has to be."""
        self.console("set gamehour to 12")
        self.place()
        self.crouch("off")
        rows, wrong, first = [], [], 0
        for n in range(60):
            distance = (250, 100, 600)[n % 3]
            self.step(distance)
            self.first_person()
            self.log("^$")
            self.track("head9", "Combat/IA_Game_Combat_Attack", 25, 155, 230)
            time.sleep(155 / 60 + 2.4)
            new = self.log("^$")
            text = "\n".join(new)
            bones = re.findall(r"arrow into «([^»]*)»", text)
            hits = [float(x) for x in re.findall(r" HIT hit .* taken ([\d.]+)", text)]
            doubled = len(re.findall(r"headshot [\d.]+ -> ", text))
            damage = [i for i, s in enumerate(new) if " DAMAGE hit" in s]
            send = [i for i, s in enumerate(new) if " SEND from" in s]
            touched = bool(damage) and (not send or damage[0] < send[0])   # counted before Unreal has sent it
            first += touched
            head = bool(bones) and "head" in bones[-1].lower()
            # A miss leaves nothing behind. A bone without damage is a lost hit.
            good = not (hits or bones) or (len(hits) == 1 and doubled == (head and module))
            rows.append((distance, bones, hits, doubled, touched))
            if not good:
                wrong.append(n)
            print("ok   " if good else "WRONG", n, distance, "bones", bones, "taken", hits, "doubled", doubled,
                  "TES first" if touched else "", flush=True)
            if not good:
                print("\n".join("      " + s[:200] for s in new if re.search("SEND|TOUCH|touch|arrow|DAMAGE|HIT|headshot", s)), flush=True)
            if sum(1 for r in rows if r[2] and r[1] and "head" in r[1][-1].lower()) >= int(heads) or (not module and n >= int(heads)):
                break
        counted = sum(1 for r in rows if r[2] and r[1] and "head" in r[1][-1].lower())
        print("TWENTY", len(rows), "arrows,", counted, "heads,", sum(len(r[2]) for r in rows), "hits,", first, "counted by the TES side first,",
              len(wrong), "wrong", flush=True)
        self.look()
        return counted, wrong, first

    def control(self, arrows=30):
        """Without the module: how often does the game count an arrow before Unreal has sent it."""
        return self.twenty(arrows, module=False)

    def swap(self):
        return self.shot("body", swap=SWORD)

    def spell(self, form=FIRE, count=1):
        """Returns the EFFECT and TAKEN lines."""
        out = []
        self.console("SelectPlayerSpell " + form)
        for _ in range(int(count)):
            self.first_person()
            self.track("body", "Combat/IA_Game_Combat_Cast", 20, 24, 75)
            time.sleep(3.2)
            out += [s for s in self.log("EFFECT|TAKEN|spell|line|AddNotification|FAULT") if "EFFECT cast" in s or "TAKEN" in s]
        return out

    def skill(self, name, value):
        """setav lands elsewhere when the skill was changed before: 5 became 96 and 96 became -25 in run c7b. So the number is read back and
        the rest is added. An effect that raises the skill is part of that number, the module counts with it too. [NOT-TESTED]"""
        self.console(f"player.setav {name} {value}")
        index, now = VALUES.get(name), None
        for _ in range(4 if index else 0):
            now = int(self.ask(VALUE, str(index)))
            if now == value:
                return
            self.console(f"player.modav {name} {value - now}")
        assert index is None or abs(int(self.ask(VALUE, str(index))) - value) <= 1, f"{name} was {now} at last, wanted {value}"

    def walk(self, frames, pace="run"):
        if f"walking={'true' if pace == 'walk' else 'false'}" not in self.look():
            self.press("Movement/IA_Game_Movement_ToggleWalk")
            time.sleep(.4)
        self.press("Movement/IA_Game_Movement_MovementForward", int(frames))
        time.sleep(int(frames) / 65 + .5)
        self.look()
        self.log("PAIR|MIRROR")

    def loot(self, aim, base=VICTIM, most=24):
        """C14 to C16: arrows at one part of a mortal man until he falls, pictures of him alive and dead, then his pockets."""
        self.place(base)
        hits, name = 0, re.sub(r"[^a-z]", "", aim)
        for n in range(most):
            self.step(250)
            hits += len(self.shot(aim))
            state = self.look()
            if n == 1:
                self.step(130)
                self.first_person()
                self.track(aim, "Combat/IA_Game_Combat_Attack", 900, 901, 60)
                time.sleep(.8)
                self.still(f"alive_{name}", 1920)
            if "dead=true" in state:
                break
        time.sleep(3)
        self.step(110)
        self.first_person()
        self.track("spine_02", "Actions/IA_Game_Actions_Activate", 90, 93, 100)
        time.sleep(1)
        self.still(f"dead_{name}", 1920)
        time.sleep(2.5)
        self.still(f"pockets_{name}", 1920)
        self.key(27)
        print("LOOT", aim, "arrows that hit him:", hits, state, flush=True)
        return hits

    def first(self):
        """The first game run in one go. A failed case is reported and the next one goes on."""
        self.result = []
        film = self.record(f"combat_first{len(list(self.run.glob('combat_first*.mp4'))) + 1}", 170)
        self.log("SETTING|watching|point|refused")
        self.ready_up()
        self.console("set gamehour to 12")
        self.place()
        self.crouch("off")
        self.step(250)
        taken = {}
        for part, aim in (("body", "body"), ("head", "head9")):
            rows = self.shot(aim, 2)
            taken[part] = number(rows, "taken")
        ok = all(taken.values())
        self.verdict("C0 head to body, seen", ok and near(max(taken["head"]) / max(taken["body"]), 2), taken)
        self.hidden_pair()
        self.hidden_target(1100)
        rows = self.swap()
        self.verdict("C3 sword drawn in flight", any(x > 1 for x in number(rows, "sneak")), number(rows, "sneak"))
        self.console(f"player.equipitem {BOW}")
        self.hidden_target(400)
        unseen = number([s for s in self.spell() if "EFFECT cast" in s and "FIDG" in s], "left")
        skills = [tuple(map(float, m)) for s in self.last for m in re.findall(r"Destruction (\d+) Sneak (\d+) -> x([\d.]+)", s)]
        factor = 1 + math.log2(1 + skills[-1][0] / 100) + math.log2(1 + skills[-1][1] / 100) if skills else 0
        self.crouch("off")
        self.skill("chameleon", 0)
        self.step(250)
        time.sleep(2)
        seen = number([s for s in self.spell() if "EFFECT cast" in s and "FIDG" in s], "left")
        self.verdict("C5 hidden spell to seen", bool(unseen and seen) and near(unseen[0] / seen[0], factor), unseen, seen, "wanted", factor, skills)
        self.walk(150, "walk")
        self.walk(150)
        text = MSPR.read_text("utf-8", "replace")
        calls, wrong = max(((int(a), int(b)) for a, b in re.findall(r"calls (\d+), mirror wrong (\d+)", text)), default=(0, 0))
        self.verdict("C1 mirror of the detection formula", calls > 50 and not wrong, f"{calls} calls, {wrong} different")
        for s in re.findall(r".*(?:FAULT|worst).*", text)[-6:]:
            print("   ", s[-200:])
        self.ask("controller():SetIgnoreLookInput(false) return 'look input on'")
        film.wait(180)
        print("RESULT", sum(ok for _, ok in self.result), "of", len(self.result), flush=True)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    g = Combat(sys.argv[1])
    getattr(g, {"ready": "ready_up"}.get(sys.argv[2], sys.argv[2]))(*sys.argv[3:])
