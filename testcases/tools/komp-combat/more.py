"""The open cases of KrinikOblivionCombat: creatures, spells, staffs, stealth, a save, the cost. Steps of cases.py, played by run.py.

  attacks          C20 C21   shots from hiding with Sneak 5, 50, 100 and 200, then a sword, a dagger and a claymore from behind, each against the curve
  apart            C22  what the module that runs alone does, and that the other one's work stays the game's
  clips            no case: a head shot with the arrow in the head, a hidden spell and a hidden shot with their lines, by day, for the release notes
  window           the stand's own case: a reward opens the window of its quest, the stand has to see and close it
  flank            C4   a bear that may not turn, shot from four sides, the module's bone beside the game's own trace
  beast            C4   a bear: the head from the front, the body from its flank, a miss, then an archer's arrow in the hero
  spells           C6 C7   (C7 alone: area) touch, over time, two damage effects, an area spell on one who sees the hero and one who does not
  tools            C8   a staff, an enchanted sword, a healing spell, a reflected spell
  posture          C9   standing, walking, running, each crouched or not, every detection line against the table of the plan
  watcher          C10 C18 C19  a person far away, the hero comes nearer crouched, on foot, running, in heavy boots, by night, then crouched with
                   Sneak 100, 150 and 200. Wants `field` before it. rat: the same with a rat
  lake, field      no case: where the steps after it play, before the lake and the mountains or on the open field
  message          C12 C23  films of the lines of a hidden spell, a hidden shot and a shot with a whole number
  again            C11  quicksave, death, load, then one arrow in the body, one in the head and the mirror of the formula
  slider           D3 D10  the difficulty slider of the pack, blows of an enemy and the page. The last step of a run
  plain            K1   with the probe alone: body, head, from hiding, a sword drawn in flight, a hidden spell: the game's own numbers
  cost             C13  20 s without people around and 20 s with six of them, frame times
The numbers a line is compared with are typed from the table of the plan and the formula on the game map, not taken from rules.hpp.
`more.py check <MSPR.log>...` compares that table with old logs, without the game.
[NOT-TESTED] in the game
"""
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import time

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
from komp_live import user  # noqa: E402
from cases import ARROWS, FIND, FIRE, MSPR, TARGET, VICTIM, BOW, SWORD, Combat, near, number  # noqa: E402

BEAR, RAT = "00097A16", "00185412"
TOUCH, LONG, TWO, AREA, HEAL = "000A97E6", "000359BA", "0004DC27", "000A97E8", "000A9822"
# StaffofFireDamage, 40 of fire at once. Nothing hangs on it: komp_item_ties.py, run.py asks it for every item of GIVEN before the game starts.
STAFF, FLAMING, REFLECT, BOOTS = "00091325", "0008E9FE", "0000CF4B", "0003E9B6"
DAGGER, CLAYMORE = "00019171", "0001C6CD"
REWARD = "000E944B"  # MG08RewardStaffFire15 ends the quest «Посох мага» in his save, for the step `window` alone
ARCHER = "00027064"  # TestHawkeye: 200 health, a bow and arrows and nothing else (komp_people.py), no script, no crime to report
GIVEN = (BOW, ARROWS, SWORD, FIRE, TOUCH, LONG, TWO, AREA, HEAL, STAFF, FLAMING, REFLECT, BOOTS, DAGGER, CLAYMORE)
# On foot, on foot walking, crouched, crouched walking. Order: base, boots, boots x, reach, reach outside x, running x, skill x,
# without sight x, fight, light x, sleep, attack.
TABLE = ((-25, 14, 1.5, 2000, 2.5, 1.3, .5, .5, 75, 1.4, -10, 100), (-30, 14, 1.5, 2000, 2.5, 1.3, .5, .5, 75, 1.4, -10, 100),
         (-10, 20, 4, 2000, 1.7, 1.5, .6, .3, 50, 2.5, -10, 100), (-15, 15, 3, 2000, 1.5, 1.5, .5, .2, 50, 2.5, -15, 100))
SOUND, LIGHT = (2.0, 1.6, 1.6, .8, .8, .8), 15.0  # not sneaking, then by rank of Sneak. SETTING lines of run c4
LINE = re.compile(r"PAIR (\w+) flags (\w+) distance (\d+) light (-?\d+) boots (\d+) sight (\d+) chameleon (\d+) Sneak (\d+) against (\d+) "
                  r".*game (-?\d+) ours (-?\d+)")
TURN = FIND + """
 if not best then return "gone" end
 local a,b=h:K2_GetActorLocation(),best:K2_GetActorLocation()
 local yaw=math.deg(math.atan(a.Y-b.Y,a.X-b.X))
 best:K2_SetActorRotation({Pitch=0,Yaw=yaw,Roll=0},false) return "it faces the hero"
"""
# The first one beside the second, so that both stand inside the area of one spell. Answers with their distance.
BESIDE = FIND + """
 local other
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==part then other=p end
  end
 end
 if not best or not other then return "gone" end
 local b,way=other:K2_GetActorLocation(),math.rad(other:K2_GetActorRotation().Yaw)
 for _,turn in ipairs({90,-90,60,-60,120,-120}) do
  for _,up in ipairs({10,60,130}) do
   local a=way+math.rad(turn)
   if best:K2_TeleportTo({X=b.X+math.cos(a)*120,Y=b.Y+math.sin(a)*120,Z=b.Z+up},best:K2_GetActorRotation()) then
    local n=best:K2_GetActorLocation()
    return ("apart %.0f"):format(math.sqrt((n.X-b.X)^2+(n.Y-b.Y)^2+(n.Z-b.Z)^2))
   end
  end
 end
 return "no free place beside it"
"""
# The target keeps its rotation for so many sixtieths of a second. A creature turns to the hero while he draws.
STAY = FIND + """
 if not best then return "gone" end
 local turned,began,left=best:K2_GetActorRotation(),os.clock(),tonumber(part)/60
 local function frame()
  if os.clock()-began>left or not valid(best) then return end
  best:K2_SetActorRotation(turned,false) ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return ("yaw %.0f held"):format(turned.Yaw)
"""
# The question of the module, asked from outside: which bone lies first on a level line through the middle of the back, from four sides.
LINES = FIND + """
 if not best then return "gone" end
 local mesh=best.Mesh local at,yaw=mesh:GetSocketLocation(FName("Spine2_M")),best:K2_GetActorRotation().Yaw
 local head=mesh:GetSocketLocation(FName("Head_M"))
 local out={("yaw %.0f head at %.0f"):format(yaw,math.deg(math.atan(head.Y-at.Y,head.X-at.X)))}
 for _,side in ipairs({{"front",0},{"left",-90},{"right",90},{"behind",180}}) do
  local a=math.rad(yaw+side[2]) local x,y=math.cos(a)*300,math.sin(a)*300
  local where,normal,bone,hit={},{},{},{}
  local met=mesh:K2_LineTraceComponent({X=at.X+x,Y=at.Y+y,Z=at.Z},{X=at.X-x,Y=at.Y-y,Z=at.Z},false,false,false,where,normal,bone,hit)
  local name=bone.BoneName out[#out+1]=side[1].." "..tostring(met).." "..(name and name:ToString() or "?")
 end
 return table.concat(out," | ")
"""
# The hero to a place, his eyes along yaw. A target that comes then stands before him with its back to him.
STAND_AT = """
 local x,y,z,yaw=arg:match("^(%S+) (%S+) (%S+) (%S+)$") x,y,z,yaw=tonumber(x),tonumber(y),tonumber(z),tonumber(yaw)
 local pc=controller() local h=pc:K2_GetPawn()
 pc:SetControlRotation({Pitch=0,Yaw=yaw,Roll=0})
 for _,up in ipairs({10,60,130,260}) do
  if h:K2_TeleportTo({X=x,Y=y,Z=z+up},{Pitch=0,Yaw=yaw,Roll=0}) then
   local a=h:K2_GetActorLocation() return ("stands at %.0f %.0f %.0f"):format(a.X,a.Y,a.Z)
  end
 end
 return "no free place"
"""
WHERE = "local a=controller():K2_GetPawn():K2_GetActorLocation() return ('%.0f %.0f %.0f'):format(a.X,a.Y,a.Z)"
# Where a target stands and which way it looks, in centimetres of Unreal. LAKE: his save at the lake Rumare, the water and the snow of the
# mountains behind the target. FIELD: komp_open_ground.py 5400, 76 m without a tree or a rock, cell 16 -10.
LAKE, FIELD, FIELD_CELL = (86137, -66942, 407, -90), (97658, 56327, 1063, -59.8), "16 -10"
HEALTH = "return tostring(controller():K2_GetPawn().ActorValuesPairingComponent:GetIntModifiedActorValue(8))"


def wanted(flags, distance, light, boots, sight, chameleon, sneak, against, ranks=False):
    """The level Better Sneak's table gives, by the formula on the game map. The hero's Sneak counts by 100 * log2(1 + S / 100) and makes his
    steps quieter in the same curve. ranks: a log of KrinikOblivionCombat up to build 3, with the game's limit of 100 and its steps."""
    crouched, running, moving = flags & 4, flags & 8, flags & 2
    n = TABLE[(2 if crouched else 0) + (0 if running else 1)]
    reach = n[3] * (n[4] if flags & 0x100 else 1)
    if distance > reach:
        return -50 if flags & 1 else 0
    way = (reach - distance) / reach
    hides, loud = 100 * math.log2(1 + sneak / 100), SOUND[1] / (1 + sneak / 100)
    if ranks:
        hides, loud = min(100, sneak), SOUND[1 + min(4, sneak // 25)]
    noise = (n[1] + n[2] * boots) * (n[5] if running else 1) if moving else 0
    sound = max(0, noise * way * (1 if sight else n[7]) * (loud if crouched else SOUND[0]))
    seen = max(0, n[9] * (light + LIGHT) * way * (1 if sight else 0) * (100 - chameleon) / 100)
    skill = n[6] * (min(100, against) * way - (hides if crouched else 0))
    level = n[0] + sound + seen + skill
    return 1 if 0 < level < 1 else int(level)


class More(Combat):
    def ready_up(self):
        """setav health 5000 left him at 186. In run c7 an archer took 102 of them and his own reflected spell the rest: the load menu opened and
        six steps blamed the posture. God mode keeps him alive, the damage of others is still written down by the probe."""
        super().ready_up()
        self.console("tgm")
        self.console("player.setcrimegold 0")

    def look(self):
        """Posture and distance. A window that stops the world is closed first: with it open no answer below means anything (EXP-0769)."""
        answer = super().look()
        if "frozen=true" in answer:
            self.world()
            answer = super().look()
        return answer

    spot = None

    def ground(self, distance):
        if self.spot:
            x, y, z, yaw = self.spot
            way = math.radians(yaw)
            answer = self.ask(STAND_AT, f"{x - math.cos(way) * distance:.0f} {y - math.sin(way) * distance:.0f} {z} {yaw}")
            assert answer.startswith("stands"), answer
            time.sleep(1.5)

    def lake(self):
        """A step of its own: everything after it happens before the lake and the mountains."""
        self.spot = LAKE

    def field(self):
        """A step of its own: the open field. The first time the hero travels, `cow` may drop him under the ground, he cannot die (tgm)."""
        self.clear()
        self.spot = FIELD
        x, y = map(float, self.ask(WHERE).split()[:2])
        if math.hypot(x - FIELD[0], y - FIELD[1]) > 9000:
            self.console(f"cow Tamriel {FIELD_CELL}")
            time.sleep(50)  # the remote takes no command for 45 s after a travel
        for _ in range(2):  # the ground may come only after the first one
            self.ground(0)
            time.sleep(6)
        x, y, z = map(float, self.ask(WHERE).split())
        assert math.hypot(x - FIELD[0], y - FIELD[1]) < 300 and abs(z - FIELD[2]) < 500, f"he stands at {x} {y} {z}"
        self.console("set gamehour to 12")
        self.console("fw 00038EEE")
        time.sleep(4)
        self.first_person()
        self.still(f"field_{int(time.time())}", 1920)

    def frozen(self):
        return self.ask("return FindFirstOf('VFreezeInMenuSubsystem'):IsFreezing()") == "true"

    def world(self):
        """The world has to run. The window of a finished quest has one button in the middle, the one of a new quest «Continue» on the right,
        lower when the text is longer. Each window is kept as a picture, the report has to name what opened it."""
        if not self.frozen():
            return
        if int(self.ask(HEALTH)) <= 0:
            self.still(f"dead_{int(time.time())}", 1200)
            raise AssertionError("the hero is dead, the load menu is open")
        self.windows = getattr(self, "windows", 0) + 1
        self.still(f"window_{int(time.time())}", 1200)
        for x, y in ((1920, 1397), (2541, 1428), (2541, 1586), (2541, 1507), (1920, 1500), (1920, 1300)):
            self.click(x, y)
            time.sleep(1.5)
            if not self.frozen():
                print("WINDOW closed at", x, y, "the world runs again", flush=True)
                return
        self.still(f"window_stays_{int(time.time())}", 1200)
        raise AssertionError("a window stops the world and does not close")

    def film(self, label):
        """Until communicate(b"q"): the length of a way is not known before. terminate() leaves a file of 36 bytes, EXP-0763."""
        self.focus()
        return subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-filter_complex",
                                 f"gfxcapture=hwnd={user.GetForegroundWindow()}:capture_cursor=0:max_framerate=30", "-r", "30", "-fps_mode", "cfr",
                                 "-c:v", "h264_nvenc", "-preset", "p4", "-cq", "28", "-b:v", "0", str(self.run / (label + ".mp4"))],
                                stdin=subprocess.PIPE, creationflags=subprocess.CREATE_NO_WINDOW)

    def pairs(self, ref=None):
        """Detection lines since the last log(): flags, distance, light, boots, sight, chameleon, Sneak, against, game, ours."""
        rows = []
        for s in self.last:
            if (m := LINE.search(s)) and (ref is None or m[1].lower() == ref):
                rows.append((int(m[2], 16), *map(int, m.groups()[2:])))
        return rows

    def held(self, rows):
        """Lines outside a fight whose level is not the table's. The distance is written without its fraction, one point is that."""
        return [r for r in rows if not r[0] & 0xF0 and abs(wanted(*r[:8]) - r[9]) > 1]

    def clips(self, only=()):
        """Three short films of an open view, the hero visible, no menu. From behind nobody notices a crouched hero in light boots, so no spell hides him."""
        self.clear()
        self.console("set gamehour to 11")
        self.console("fw 00038EEE")  # the clear sky of Oblivion.esm
        self.skill("chameleon", 0)
        self.skill("sneak", 96)
        self.console(f"player.equipitem {BOW}")  # run c7b filmed him with the claymore of the step before
        time.sleep(2)
        if not only or "clip_head" in only:
            self.head_clip()
        for name, act in (("clip_spell", lambda: self.spell(FIRE)), ("clip_shot", self.draw)):
            if only and name not in only:
                continue
            # By day and without chameleon, or the film shows a hero of glass. From 3 m the eyes are level and the view stays in the picture.
            self.hidden_target(300, dim=0, hour=11)
            self.first_person()
            self.track("body", "Combat/IA_Game_Combat_Attack", 900, 901, 60)  # the film begins with the eyes on him
            time.sleep(1.2)
            if not self.seen_fit(name):
                continue
            film = self.record(name, 11)
            time.sleep(1)
            act()
            film.wait(30)
            self.log("sneak attack|line|spell|FAULT")
            self.frames(name)
        self.crouch("off")
        self.skill("sneak", 50)

    def head_clip(self):
        self.crouch("off")
        self.ground(420)
        self.place()
        self.ask(TURN, self.state["target"])
        self.step(300)
        self.first_person()
        self.track("head", "Combat/IA_Game_Combat_Attack", 900, 901, 60)
        time.sleep(1.2)
        if not self.seen_fit("clip_head"):
            return
        film = self.record("clip_head", 14)
        time.sleep(1)
        self.shot("head9")
        self.step(120)
        self.track("head", "Combat/IA_Game_Combat_Attack", 900, 901, 240)
        film.wait(30)

    def window(self):
        """The window that broke run c6, opened on purpose: seen, closed, and the hero moves again."""
        self.console(f"player.additem {REWARD} 1")
        time.sleep(4)
        opened = self.frozen()
        self.world()
        self.console(f"player.equipitem {BOW}")
        self.crouch("on")
        self.crouch("off")
        self.verdict("STAND the window of a quest is seen and closed", opened and not self.frozen(), "opened", opened, "windows", getattr(self, "windows", 0))

    # ------------------------------------------------------------------ C4

    def beast(self):
        self.console("set gamehour to 12")
        self.crouch("off")
        self.place(BEAR)
        doubled, plain, wrong = [], [], []
        # From the front every arrow at the spine goes into the head that hangs before it (run c6), so the body is shot from the flank.
        for aim, side in (("head9", "front"), ("body", "left"), ("head16", "front"), ("body", "right"), ("body", "behind"), ("head4", "front"),
                          ("body", "left"), ("head12", "front"), ("body", "right")):
            self.step(230, side)
            self.shot(aim)
            text = "\n".join(self.last)
            bones = re.findall(r"arrow into «([^»]*)»", text)
            for before, after in re.findall(r"DAMAGE hit .* game ([\d.]+) left ([\d.]+)", text):
                ratio, head = float(after) / float(before), bool(bones) and "head" in bones[-1].lower()
                (doubled if head else plain).append(round(ratio, 3))
                if not near(ratio, 2 if head else 1):
                    wrong.append((aim, bones, ratio))
            print("bear", aim, side, bones, flush=True)
            if len(doubled) >= 2 and len(plain) >= 2:
                break
        self.verdict("C4 a creature", len(doubled) >= 2 and len(plain) >= 2 and not wrong, "head", doubled, "elsewhere", plain, wrong)
        self.step(250)
        self.shot("head160")
        text = "\n".join(self.last)
        self.verdict("C4 a miss", " HIT hit" not in text and "headshot" not in text, re.findall(r"HIT hit.*|headshot.*", text))
        self.archer()

    def flank(self):
        """C4, the body of a creature: its rotation held, the bone by the game's own trace beside the bone the module names."""
        self.console("set gamehour to 12")
        self.crouch("off")
        self.place(BEAR)
        rows = []
        for side in ("left", "right", "behind", "front"):
            self.step(230, side)
            print("lines", side, self.ask(LINES, self.state["target"]), flush=True)
            self.ask(STAY, f"{self.state['target']} 330")
            self.shot("body")
            text = "\n".join(self.last)
            bones = re.findall(r"arrow into «([^»]*)»", text)
            damage = [round(float(b) / float(a), 2) for a, b in re.findall(r"DAMAGE hit .* game ([\d.]+) left ([\d.]+)", text)]
            rows.append((side, bones, damage))
            if side == "left":
                self.still("flank", 1600)
            print("flank", rows[-1], flush=True)
        body = [r for r in rows if r[1] and "head" not in r[1][-1].lower()]
        self.verdict("C4 the body of a creature", len(body) >= 2 and all(r[2] == [1.0] for r in body), rows)

    def archer(self):
        """An arrow of somebody else in the hero. The fight AI is off since ready_up, so it is switched on for this case. The guard of run c6
        owned a sword too and was held in his place, he never shot. This one has a bow alone, walks freely and is shot at first."""
        self.clear()
        self.place(ARCHER, hold=False)
        ref = self.state["target"]
        self.step(700)
        self.shot("body")
        self.console("tcai")
        before = int(self.ask(HEALTH))
        self.log("^$")
        self.console(f"prid {ref}")
        self.console("startcombat player")
        arrows = []
        for _ in range(25):
            time.sleep(2)
            arrows += [s for s in self.log("^$") if re.search(r"SEND|TOUCH|headshot|arrow into|sneak attack", s)]
            if sum("TOUCH" in s or "SEND" in s for s in arrows) >= 3:
                break
        lost = before - int(self.ask(HEALTH))
        self.console("tcai")
        self.clear()
        foreign = [s for s in arrows if "player 0" in s]
        ours = [s for s in arrows if re.search("headshot|arrow into|sneak attack", s)]
        if not foreign:
            print("NOT REACHED C4 an archer's arrow: nobody shot", "health lost", lost, flush=True)
        else:
            self.verdict("C4 an archer's arrow", not ours, len(foreign), "arrows of the archer, health lost", lost, "lines of the module", ours)

    # ------------------------------------------------------------------ C6, C7

    def effects(self):
        """Of the last casts: code, item, type, flags, shot, the game's strength, what is left."""
        return [(m[1], m[2], int(m[3]), int(m[4], 16), int(m[5], 16), float(m[6]), float(m[7])) for s in self.last
                if (m := re.search(r"EFFECT cast \d+ (\w+) item (\w+) type (\d+) range \d+ flags (\w+) shot (\w+) game ([\d.]+) left ([\d.]+)", s))]

    def factor(self):
        found = [float(x) for s in self.last for x in re.findall(r"seen \d+ Destruction \d+ Sneak \d+ -> x([\d.]+)", s)]
        return found[-1] if found else 0

    def hidden_cast(self, case, form, distance, codes, dim=95):
        self.hidden_target(distance, dim=dim)
        self.spell(form)
        rows, want = [e for e in self.effects() if e[0] in codes], self.factor()
        ok = want > 1 and {e[0] for e in rows} == set(codes) and all(near(e[6] / e[5], want) for e in rows)
        self.verdict(case, ok, "factor", want, [(e[0], e[5], e[6]) for e in rows])

    def spells(self):
        for form in (TOUCH, LONG, TWO, AREA, HEAL):
            self.console("player.addspell " + form)
        self.hidden_cast("C6 by touch", TOUCH, 130, ("FIDG",), 99)
        self.hidden_cast("C6 over five seconds", LONG, 500, ("FIDG",))
        self.hidden_cast("C6 fire and frost at once", TWO, 400, ("FIDG", "FRDG"))
        self.area()

    def area(self):
        """C7. One stands with his back to the hero, one between them faces him. The hero is dimmed until only that one sees him."""
        self.console("player.addspell " + AREA)
        self.hidden_target(520)
        blind = self.state["target"]
        self.place()
        sees = self.state["target"]
        apart = self.ask(BESIDE, f"{sees} {blind}")
        self.console("set gamehour to 12")
        states = {}
        for dim in (80, 60, 40, 20, 0):
            self.skill("chameleon", dim)
            self.crouch("on")
            self.ask(TURN, sees)
            time.sleep(2.5)
            self.log("^$")
            rows = {ref: self.pairs(ref)[-1:] for ref in (blind, sees)}
            states = {ref: r[0][9] for ref, r in rows.items() if r}
            print("area, chameleon", dim, states, flush=True)
            if states.get(sees, -99) > 0 >= states.get(blind, -99):
                break
        self.spell(AREA)
        text = "\n".join(self.last)
        said = re.findall(r"on a target: sneaking (\d) seen (\d) .* -> x([\d.]+)", text)
        lines = text.count("AddNotification refused")
        rows = [(e[5], e[6]) for e in self.effects() if e[0] == "FIDG"]
        both = {s[1] for s in said} == {"0", "1"}
        if not both:
            print("NOT REACHED C7: the spell did not reach both", apart, said, states, rows, flush=True)
            return
        ok = all((float(x) > 1) == (seen == "0") for _, seen, x in said) and not lines
        self.verdict("C7 an area spell", ok, apart, said, rows)

    # ------------------------------------------------------------------ C8

    def tools(self):
        self.console(f"player.additem {STAFF} 1")
        self.console(f"player.equipitem {STAFF}")
        time.sleep(2)
        self.hidden_target(400)
        self.first_person()
        self.track("body", "Combat/IA_Game_Combat_Attack", 20, 24, 90)
        time.sleep(3.5)
        self.log("EFFECT|spell|FAULT")
        rows, want = [e for e in self.effects() if e[0] == "FIDG"], self.factor()
        self.verdict("C8 a staff grows", want > 1 and bool(rows) and all(near(e[6] / e[5], want) for e in rows), "factor", want, rows)

        self.console(f"player.additem {FLAMING} 1")
        self.console(f"player.equipitem {FLAMING}")
        time.sleep(2)
        self.hidden_target(110, dim=99)
        self.first_person()
        self.track("body", "Combat/IA_Game_Combat_Attack", 20, 24, 90)
        time.sleep(3)
        self.log("EFFECT|HIT|spell|FAULT")
        rows = [e for e in self.effects() if e[0] in ("FIDG", "ABHE")]
        self.verdict("C8 an enchanted sword does not", bool(rows) and all(e[5] == e[6] for e in rows), rows)

        self.crouch("on")
        self.spell(HEAL)
        rows = [e for e in self.effects() if e[0] == "REHE"]
        self.verdict("C8 healing does not", bool(rows) and all(e[5] == e[6] for e in rows), rows)

        self.console(f"player.equipitem {BOW}")
        self.hidden_target(400)
        self.console(f"prid {self.state['target']}")
        self.console("addspell " + REFLECT)
        before = int(self.ask(HEALTH))
        self.spell(FIRE)
        rows = [e for e in self.effects() if e[0] == "FIDG"]
        back = [e for e in rows if e[3] & 2]
        if back:
            self.verdict("C8 a reflected spell does not", all(e[5] == e[6] for e in back), back, "health lost", before - int(self.ask(HEALTH)))
        else:
            print("NOT REACHED C8 a reflected spell: nothing came back", rows, flush=True)

    # ------------------------------------------------------------------ C20, C21, C22

    def from_hiding(self, distance, act, dim=95):
        """One attack nobody saw coming: the module's own line (kind, Sneak, the game's number, ours) and what the hit was multiplied with."""
        self.hidden_target(distance, dim=dim)
        self.log("^$")
        act()
        self.log("sneak attack|line|HIT hit|FAULT")
        text = "\n".join(self.last)
        said = re.findall(r"sneak attack kind (\d) Sneak (\d+) x([\d.]+) -> x([\d.]+)", text)
        hit = [float(x) for x in re.findall(r" HIT hit .* sneak x([\d.]+)", text)]
        return said[-1] if said else None, hit, re.findall(r"line «([^»]*)»", text)

    def draw(self):
        self.first_person()
        self.track("body", "Combat/IA_Game_Combat_Attack", 25, 155, 230)
        time.sleep(155 / 60 + 2.4)

    def strike(self):
        self.first_person()
        self.track("body", "Combat/IA_Game_Combat_Attack", 20, 24, 90)
        time.sleep(3)

    def attacks(self):
        """The number is typed from the formula Nikolai approved: novice + (master - novice) * log2(1 + S / 100), bow and one hand 2 to 3, dagger 5 to 8."""
        wrong, rows = [], []
        ways = [(BOW, 500, self.draw, 95, s, 2, 3) for s in (5, 50, 100, 200)]
        ways += [(SWORD, 110, self.strike, 99, 50, 2, 3), (DAGGER, 110, self.strike, 99, 50, 5, 8), (CLAYMORE, 110, self.strike, 99, 50, 1, 1)]
        for thing, distance, act, dim, sneak, novice, master in ways:
            self.skill("sneak", max(0, sneak - 4))
            self.console(f"player.additem {thing} 1")
            self.console(f"player.equipitem {thing}")
            time.sleep(1.5)
            said, hit, lines = self.from_hiding(distance, act, dim)
            want = novice + (master - novice) * math.log2(1 + int(said[1]) / 100) if said else 0
            ok = bool(said) and bool(hit) and abs(float(said[3]) - want) < .01 and abs(hit[-1] - want) < .01
            rows.append((thing, said, hit, lines))
            print("from hiding", thing, "wanted", round(want, 3), rows[-1], flush=True)
            if not ok:
                wrong.append((thing, sneak, round(want, 3), said, hit))
        self.console(f"player.equipitem {BOW}")
        self.skill("sneak", 50)
        self.verdict("C20 C21 attacks from hiding follow the curve", not wrong, "wrong", wrong)

    def apart(self):
        text = MSPR.read_text("utf-8", "replace")
        combat, stealth = (f"{name} 1.0.0 build" in text for name in ("KrinikOblivionCombat", "KrinikOblivionStealth"))
        self.console("set gamehour to 12")
        self.crouch("off")
        self.ground(420)
        self.place()
        ratios = {}
        for part, aims in (("body", ("body", "body")), ("head", ("head9", "head14", "head6"))):
            for aim in aims:
                self.step(250)
                rows = self.shot(aim)
                bone = re.findall(r"arrow into «([^»]*)»", "\n".join(self.last))
                # Without Combat nobody names a bone, the aim has to do.
                if rows and (not combat or bone and ("head" in bone[-1].lower()) == (part == "head")):
                    ratios[part] = number(rows, "taken")[-1]
                    break
        head = ratios.get("head", 0) / ratios.get("body", 1)
        said, hit, lines = self.from_hiding(500, self.draw)
        want = 2 + math.log2(1.54) if stealth else 3
        self.verdict(f"C22 Combat {combat}, Stealth {stealth}", near(head, 2 if combat else 1) and bool(hit) and abs(hit[-1] - want) < .02 and bool(said) == stealth,
                     "head to body", round(head, 3), "from hiding", hit, "wanted", round(want, 3), said, lines)
        wrong = self.held(self.pairs()) if stealth else [r for r in self.pairs() if r[8] != r[9]]
        self.verdict("C22 detection", not wrong, "of Stealth" if stealth else "the game's own", wrong[:3])

    # ------------------------------------------------------------------ C9, C10, C18

    def go(self, frames, pace):
        """Forward with the eyes on the target."""
        if f"walking={'true' if pace == 'walk' else 'false'}" not in self.look():
            self.press("Movement/IA_Game_Movement_ToggleWalk")
            time.sleep(.4)
        self.track("body", "Movement/IA_Game_Movement_MovementForward", 1, frames, frames)
        time.sleep(frames / 60 + .4)

    def posture(self):
        self.console("set gamehour to 12")
        self.skill("chameleon", 0)
        self.ground(0)
        self.place(ARCHER)  # a champion of the arena fights whoever he notices, and the numbers of a fight are others
        ref, wrong, seen = self.state["target"], [], {}
        for down in ("off", "on"):
            for pace in ("stand", "walk", "run"):
                self.step(1500)
                self.crouch(down)
                self.log("^$")
                if pace == "stand":
                    time.sleep(3)
                else:
                    self.go(150, pace)
                self.log("^$")
                rows = self.pairs(ref)
                wrong += self.held(rows)
                name = ("crouched " if down == "on" else "") + pace
                want = {"stand": 0, "walk": 2, "run": 10}[pace] | (4 if down == "on" else 0)
                hit = [r for r in rows if r[0] & 0xE == want]
                seen[name] = [(r[1], r[8], r[9]) for r in hit[:2]]
                print("posture", name, "distance, game, ours", seen[name], "of", len(rows), "lines", flush=True)
        self.verdict("C9 the table of the plan", all(seen.values()) and not wrong, {k: v[:1] for k, v in seen.items()}, "wrong", wrong[:4])
        self.crouch("off")

    def rat(self):
        self.approach(RAT)

    def watcher(self):
        """A grown person on the open field, eyes above the grass, who fights nobody. The rat of run c7b had the hero in view in 2 of 411 lines."""
        self.approach(ARCHER)

    def brief(self):
        """What the notes say and no metre more, the coordinator's order of 23 December 16:51: seen in the open (the first way of `watcher`), not
        noticed from behind, heavy boots give him away earlier. By night the boots count for more than the light."""
        self.approach(ARCHER, ("crouched, walking, night", "crouched, walking, night, heavy boots", "crouched, walking, from behind"))

    def approach(self, base, only=()):
        """[OWNER] 23 December 2026: put a rat far away and let the hero crouch. Each way starts at the same place with a new observer, one that
        has noticed the hero once is no judge of the next way. The distances of the log are units of the game, 1.42875 cm each."""
        found = re.findall(r"SneakSeenMin (-?[\d.]+)", MSPR.read_text("utf-8", "replace"))
        least = float(found[-1]) if found else 0  # above it the game calls the target seen
        self.skill("chameleon", 0)
        self.console("fw 00038EEE")
        notice, wrong, marks = {}, [], []
        # name, posture, pace, hour, way of the page, Sneak. The boots come last: taken off they leave him barefoot.
        ways = (("crouched, walking", "on", "walk", 12, 4, 50), ("crouched, running", "on", "run", 12, 5, 50), ("walking", "off", "walk", 12, 1, 50),
                ("running", "off", "run", 12, 2, 50), ("crouched, walking, night", "on", "walk", 1, 4, 50),
                ("crouched, walking, Sneak 100", "on", "walk", 12, 4, 100), ("crouched, walking, Sneak 150", "on", "walk", 12, 4, 150),
                ("crouched, walking, Sneak 200", "on", "walk", 12, 4, 200), ("crouched, walking, from behind", "on", "walk", 12, 4, 50),
                ("crouched, walking, night, heavy boots", "on", "walk", 1, 4, 50), ("crouched, walking, heavy boots", "on", "walk", 12, 4, 50))
        for name, down, pace, hour, way, sneak in ways:
            if only and name not in only:
                continue
            behind = "behind" in name
            self.clear()
            self.quiet()
            self.console(f"set gamehour to {hour}")
            self.skill("sneak", sneak)
            if "boots" in name:
                self.console(f"player.additem {BOOTS} 1")
                self.console(f"player.equipitem {BOOTS}")
            self.ground(0)
            self.place(base)
            ref = self.state["target"]
            if behind:
                self.step(1500)  # on the line that is known to be open, he looks the other way
                self.ask(TURN.replace("a.Y-b.Y,a.X-b.X", "b.Y-a.Y,b.X-a.X"), ref)
            else:
                self.step(4600 if down == "on" else 7200)  # just outside the reach of the table, 4286 and 7144 cm
                self.ask(TURN, ref)
            self.crouch(down)
            time.sleep(1.5)
            self.log("^$")
            label = re.sub("[^a-z0-9]+", "_", name.lower())
            film, rows = self.film("watch_" + label), []
            for _ in range(16):
                self.go(240, pace)
                if not behind:
                    self.ask(TURN, ref)
                self.log("^$")
                rows += self.pairs(ref)
                if behind and rows and rows[-1][1] < 200:
                    break
                both = any(r[9] > least for r in rows) and any(r[8] > least for r in rows)
                if rows and not behind and (both or rows[-1][1] < 900):
                    break
            film.communicate(b"q", timeout=20)
            wrong += self.held(rows)
            watched = [r for r in rows if r[4]]  # he has the hero in view, the page counts that
            now, old = (max((r for r in watched if r[k] > least), key=lambda r: r[1], default=None) for k in (9, 8))
            notice[name] = (now[1] if now else 0, old[1] if old else 0, min((r[1] for r in rows), default=0))
            want = self.expected(rows, least)
            if behind:
                heard = [r for r in rows if r[9] > least]
                self.verdict("C10 from behind nobody notices him", bool(rows) and not heard and rows[-1][1] < 500, "from", rows[0][1] if rows else "?", "to",
                             rows[-1][1] if rows else "?", "units, highest level", max((r[9] for r in rows), default="?"), "noticed", heard[:2])
                continue
            print("watch", name, "noticed at", notice[name][0], "· by the formula at", want, "· by the game's own numbers at", notice[name][1], "· nearest",
                  notice[name][2], "·", len(rows), "lines,", len(watched), "in view, light, boots, Sneak, against", rows[-1][2:4] + rows[-1][6:8] if rows else "?",
                  flush=True)
            for mod, at in ((1, now), (0, old)):
                if at:
                    marks.append({"way": way, "light": at[2], "boots": at[3], "sight": 1, "mod": mod, "at": at[1], "sneak": at[6]})
        self.console(f"player.unequipitem {BOOTS}")
        (self.run / "rat.json").write_text(json.dumps(marks))
        self.skill("sneak", 50)
        self.crouch("off")
        self.console("set gamehour to 12")
        if only:
            light, heavy = (notice.get(n, (0,))[0] for n in ("crouched, walking, night", "crouched, walking, night, heavy boots"))
            self.verdict("C10 heavy boots give him away earlier", heavy > light > 0 and not wrong, "heavy", heavy, "light", light, "wrong", wrong[:4])
            return
        if not all(v[0] for v in notice.values()):
            print("NOT REACHED C10 C18 C19: on some way nobody ever had him in view", notice, "lines off the formula", wrong[:4], flush=True)
            return
        near_, far = notice["crouched, walking"][0], notice["running"][0]
        self.verdict("C18 crouched is noticed later than running", near_ < far and not wrong, notice, "seen above", least, "wrong", wrong[:4])
        heavy, night = notice["crouched, walking, heavy boots"][0], notice["crouched, walking, night"][0]
        self.verdict("C10 heavy boots earlier, night later", heavy > near_ > night, "heavy", heavy, "light", near_, "night", night)
        trained = [notice[f"crouched, walking, Sneak {n}"][0] for n in (100, 150, 200)]
        self.verdict("C19 Sneak above 100 goes on hiding him", near_ > trained[0] > trained[1] > trained[2], "Sneak 50, 100, 150, 200:", near_, *trained)

    @staticmethod
    def expected(rows, least):
        """The distance the typed table gives for the light, boots and skill of these lines."""
        seen = [r for r in rows if r[4]]
        if not seen:
            return 0
        flags, _, light, boots, _, chameleon, sneak, against = seen[-1][:8]
        return next((d for d in range(6000, 0, -10) if wanted(flags & ~0xF0, d, light, boots, 1, chameleon, sneak, against) > least), 0)

    # ------------------------------------------------------------------ C12, C11, K1, C13

    def message(self):
        """C12 C23. Three films: a hidden spell, a hidden shot, and a shot at Sneak 100, where the number is whole and the game says it itself.
        The line stays two seconds, stills taken one after the other can miss it. Somebody has to READ the pictures of frames()."""
        said = {}
        for name, sneak, distance, act, seconds in (("message_spell", 50, 400, lambda: self.spell(FIRE), 8), ("message_shot", 50, 500, self.draw, 9),
                                                    ("message_whole", 100, 500, self.draw, 9)):
            self.skill("sneak", sneak)
            self.console(f"player.equipitem {BOW}")
            self.hidden_target(distance, dim=0, hour=11)
            self.first_person()
            film, before = self.record(name, seconds), len(self.lines_said())
            time.sleep(1)
            act()
            film.wait(30)
            self.log("sneak attack|line|FAULT|no place|refused")
            said[name] = self.lines_said()[before:]
            self.frames(name)
        fraction = re.compile(r"\d[.,]\d\d")
        ok = all(len(said[n]) == 1 and fraction.search(said[n][0]) for n in ("message_spell", "message_shot")) and not said["message_whole"]
        self.verdict("C12 C23 the module speaks once, and only for a fraction. READ message_*.webp", ok, said)
        self.skill("sneak", 50)

    def lines_said(self):
        """Every line the module gave the game since the start of the game."""
        return re.findall(r"line «([^»]*)»", MSPR.read_text("utf-8", "replace"))

    def frames(self, name, rate=2):
        """The film as numbered pictures, two a second, without its first second."""
        subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y", "-ss", "1", "-i", str(self.run / (name + ".mp4")),
                        "-vf", f"fps={rate},scale=1920:-2", "-c:v", "libwebp", "-quality", "88", str(self.run / (name + "_%02d.webp"))],
                       check=True, creationflags=subprocess.CREATE_NO_WINDOW)

    def again(self):
        from komp_load import main as load
        import komp_live
        self.console("set gamehour to 12")
        komp_live.scene.send("quicksave")
        time.sleep(8)
        for turn in ("first load", "second load"):
            self.console("tgm")  # he has to be able to die here
            self.console("player.kill")
            time.sleep(5)
            load(str(self.run), "quicksave", "ru", "8")
            self.keep(target="")
            self.console("tgm")
            self.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
            self.console("player.setav health 5000")
            self.console(f"player.equipitem {BOW}")
            komp_live.scene.send("draw")
            time.sleep(3)
            self.skill("chameleon", 0)
            self.place()
            self.crouch("off")
            taken = {}
            for part, aims in (("body", ("body", "body")), ("head", ("head9", "head14", "head6"))):
                for aim in aims:
                    self.step(250)
                    rows = self.shot(aim)
                    bone = re.findall(r"arrow into «([^»]*)»", "\n".join(self.last))
                    if rows and bone and ("head" in bone[-1].lower()) == (part == "head"):
                        taken[part] = number(rows, "taken")[-1]
                        break
            text = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/MSPR/logs/MSPR.log").read_text("utf-8", "replace")
            wrong = max((int(b) for b in re.findall(r"calls \d+, mirror wrong (\d+)", text)), default=-1)
            self.verdict("C11 " + turn, len(taken) == 2 and near(taken["head"] / taken["body"], 2) and wrong == 0, taken, "mirror wrong", wrong)

    def plain(self):
        """Without the module nobody names a bone, so the shots count by their aim: every ratio has to be the game's 1."""
        self.console("set gamehour to 12")
        self.place()
        self.crouch("off")
        self.step(250)
        ratios, taken = [], {}
        for aim in ("body", "head9"):
            rows = self.shot(aim, 2)
            taken[aim] = number(rows, "taken")
            ratios += [float(b) / float(a) for s in self.last for a, b in re.findall(r"DAMAGE hit .* game ([\d.]+) left ([\d.]+)", s)]
        same = all(taken.values()) and near(max(taken["head9"]) / max(taken["body"]), 1)
        self.verdict("K1 seen, head like body", same and all(near(r, 1) for r in ratios), taken)
        hidden = {}
        for aim in ("body", "head16"):
            self.hidden_target(600)
            rows = self.shot(aim)
            hidden[aim] = (number(rows, "sneak"), number(rows, "taken"))
        self.verdict("K1 hidden, head like body", all(v[1] for v in hidden.values()) and near(hidden["head16"][1][0] / hidden["body"][1][0], 1), hidden)
        self.hidden_target(1100)
        rows = self.swap()
        self.verdict("K1 the sword drawn in flight loses the bonus", bool(number(rows, "sneak")) and max(number(rows, "sneak")) <= 1, number(rows, "sneak"))
        self.console(f"player.equipitem {BOW}")
        self.hidden_target(400)
        self.spell(FIRE)
        rows = [e for e in self.effects() if e[0] == "FIDG"]
        self.verdict("K1 a hidden spell stays as it is", bool(rows) and all(e[5] == e[6] for e in rows), rows)

    def cost(self):
        self.clear()
        self.crouch("off")
        self.console("set gamehour to 12")
        time.sleep(30)  # house rule 7: the world stands still before the measurement
        n = len(list(self.run.glob("alone_*.json")))
        self.measure(f"alone_{n}", 20)
        for k in range(6):
            self.place(TARGET, 300 + 120 * k)
        time.sleep(10)
        self.measure(f"six_{n}", 20)

    def arrows_of_the_body(self):
        """C15 and C16: the same without the module, the head first. The pockets stay open, so this is the last step."""
        for aim in ("head9", "body"):
            self.loot(aim, VICTIM)

    def seen_fit(self, name, longest=90):
        """No film before somebody has read the picture: nobody in a T-pose, no old target, an open view. [OWNER] 23 December 2026 16:38 Minsk,
        his words in the release checklist. Answer with an empty file <run>/fit_<name> or no_<name>, silence means no film."""
        self.still("pose_" + name, 1600)
        ends = time.time() + longest
        while time.time() < ends:
            if (self.run / ("fit_" + name)).exists():
                return True
            if (self.run / ("no_" + name)).exists():
                break
            time.sleep(1)
        print("NO FILM", name, flush=True)
        return False

    def slider(self):
        """D3 and D10 of the difficulty slider, komp-difficulty/blows.py. The page stays at +50 for the restart after it, so this step is the last."""
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "komp-difficulty"))
        import blows
        blows.first(self)

    def swords_out(self):
        self.console(f"player.equipitem {SWORD}")


def check(files):
    """Without the game: every detection line of old logs against the table typed above."""
    lines = fights = wrong = 0
    for file in files:
        text = Path(file).read_text("utf-8", "replace")
        ranks = "KrinikOblivionStealth 1.0.0 build" not in text
        for s in text.splitlines():
            if m := LINE.search(s):
                r = (int(m[2], 16), *map(int, m.groups()[2:]))
                if r[0] & 0xF0:
                    fights += 1
                    continue
                lines += 1
                if abs(wanted(*r[:8], ranks) - r[9]) > 1:
                    wrong += 1
                    if wrong < 5:
                        print("wanted", wanted(*r[:8], ranks), s[-230:])
    print(lines, "lines,", fights, "of a fight or a sleeper left out,", wrong, "wrong")
    return wrong


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    if sys.argv[1] == "check":
        raise SystemExit(bool(check(sys.argv[2:])))
    getattr(More(sys.argv[1]), sys.argv[2])(*sys.argv[3:])
