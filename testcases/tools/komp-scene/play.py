"""One player for every quest, person, chest and door: play.py RUN FILE.play [--from N] [--name NAME]

RUN is a protected run whose loaded world is checked, .work/coord33/runs/RUN/world19.json. A play is a text, one step a line,
`#` begins a comment. Things are named PLUGIN:NUMBER, LI_EmpireHeart:4775 or Oblivion:F, the order of the installed pack gives the
rest. In cmd and sites the same names stand in braces, {LI_EmpireHeart:4772}. made:80E is what the game itself has made, FF00080E.

  limits VERB=SECONDS ...   report SLOW above the limit, without changing deadlines
  case ID NAME ...    the case and the files it depends on, a pass is kept in komp_evidence.json, the next case line ends it
                      with pictures it stays open until «komp_evidence.py seen ID WORDS»
  reject use|enter|say ... => REASON   require that exact pre-input refusal
  rays                require both reflection switches before a 4K shot
  turn THING          look towards it from any distance   face RECORD   towards the nearest creature of it   disabled THING
  cmd LINE            a console line                      go LINE             a travel, 45 s and 30 s from the load, inside Tamriel 45 s without a load
  jump LINE           the same without waiting for a load, for another world than Tamriel
  near THING          stand beside it and look at it      aim THING    only look      enter THING | CAPTION | VERB [| key | gate | short]   a door with a load
  who [METRES] [| THING, THING]    who is around, these records have to be      gold N       the purse holds exactly N
                                                          use THING | CAPTION | VERB | loot|dialogue|message|quest|gone|toast
  hold THING | CAPTION | steal|lock     it is seen and it is not to be touched
  menu Inventory|Magic|Map|Journal   pick EXACT NAME    back    window hero
  delete NAME | No     photograph the English Magic question and cancel        delete NAME | Yes or Да [| leave]     confirm it, the spell leaves the book, leave: Magic is closed at once
  say [SPEAKER |] WORDS           a reply, waits for the answer       offer A | B         exactly these replies     heard WORDS   was said since
  take NAME [n]       from the container                  put NAME [n]        into it, moves the whole row, n is its count
  continue QUEST      close the quest popup               continue? QUEST     if one comes within 3 s
  message WORDS [| BUTTON [| load]]    load when the button leads to another cell    toast WORDS                close  close?       the loot or the talk, the world comes back
  window NAME   cell THING   stage QUEST n   running QUEST 0|1   have player|THING ITEM n   dry   walk SECONDS
  clock DAY HOUR      the clock of the game runs fast to it, GameDaysPassed counts the days
  camera X Y Z HEADING PITCH | stop    a view without hero and interface, before a shot
  sites route|places46 ARGS   view NAME   the film, no operation   shot NAME   one 4K picture   note WORDS

The step after an action begins with the first reply of the game that fits. A refusal, another window, a wrong count or a lost
answer ends the play, nothing is sent twice. Everything read goes to .work/plays/RUN/NAME.jsonl, pictures are looked at afterwards.
[NOT-TESTED] Changes since d20ru61a need a fresh live check. Archive evidence covers only the observed steps.
"""
import argparse
import json
import math
from pathlib import Path
import re
import struct
import shutil
import subprocess
import sys
import time
import uuid

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import komp_evidence  # noqa: E402

SCREEN = (HERE/"screen.lua").read_text("utf8")
FILM = Path("F:/ai_sandbox/KUMM_TEMP/coord34")  # the recording of every protected run
LOCKS = {"Очень легкий", "Очень лёгкий", "Легкий", "Лёгкий", "Средний", "Тяжелый", "Тяжёлый", "Сложный", "Очень тяжелый", "Очень тяжёлый",
         "Очень сложный", "Нужен ключ", "Very Easy", "Easy", "Average", "Hard", "Very Hard", "Needs a key", "Needs a Key", "Requires a Key"}
WALK = """local pc=controller() local h=pc:K2_GetPawn() local m=h.CharacterMovement local p=h:K2_GetActorLocation()
local s=h.OblivionActorStatePairingComponent
return ("%.1f %.1f %.1f %d %s %s"):format(p.X,p.Y,p.Z,m.MovementMode,tostring(m.CurrentFloor.bWalkableFloor),tostring(s.bIsSwimming))"""
# An injected value lives for one frame. Sent every 33 ms it gave 162 cm in a heavy scene and 6 to 15 cm at 75 frames a second, d20ru61a and
# d20rufull62a. So it is sent every frame until the time is over, as komp-camera/run.py does it.
STEP = """local till=os.clock()+tonumber(arg) local pc=controller()
local sub=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Movement/IA_Game_Movement_MovementForward.IA_Game_Movement_MovementForward")
assert(valid(sub) and valid(ia) and not pc:IsMoveInputIgnored(),"no movement")
local h h=LoopInGameThreadAfterFrames(1,function() local on=valid(sub) and valid(ia)
 if on then sub:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) end if not on or os.clock()>=till then CancelDelayedAction(h) end end)
return "walking" """


# The remote refuses a second travel within 45 s of the first and the host ends on the refusal, d21rugate63a op031.
PAUSE = 46  # seconds from one travel to the next, one more than the host asks for
TRAVEL = re.compile(r"(?i)(?:player\.(?:positionworld|positioncell|moveto|setpos)|coc|cow|centeronexterior|centeronworld)\b")


class Stop(Exception):
    """The play ends here. What was seen stands in the message."""


def check(fits, words):
    if not fits:
        raise Stop(words)


def parse(text):
    """[(line number, verb, rest)] of a play."""
    rows = []
    for number, line in enumerate(text.splitlines(), 1):
        line = re.split(r"(?:^|\s)#", line, maxsplit=1)[0].strip()
        if line:
            verb, _, rest = line.partition(" ")
            if not hasattr(Player, "do_" + verb.replace("?", "_maybe")):
                raise ValueError(f"line {number}: no command {verb}")
            if verb == "cmd" and TRAVEL.match(rest.strip()):
                raise ValueError(f"line {number}: a travel goes by go or jump, they wait for the ground")
            rows.append((number, verb, rest.strip()))
    return rows


class Player:
    def __init__(self, cam, forms, order, *, travel, log=print, clock=time.monotonic, sleep=time.sleep, folder=None, run="", boot="",
                 pack=None, ledger=None, again="", profile=None, deadline=None):
        self.cam, self.forms, self.order = cam, forms, [Path(p).stem.lower() for p in order]
        self.travel, self.log, self.clock, self.sleep = travel, log, clock, sleep
        self.folder, self.run, self.boot, self.film = folder, run, boot, FILM/run
        self.said, self.last, self.after, self.look = [], None, "", []
        self.profile, self.deadline = profile, deadline
        self.limits = {}
        self.speaker = self.conversation = self.heard_in = None
        self.skip, self.rejecting, self.checked_rays = False, False, False
        self.pack, self.ledger, self.again, self.case = pack, ledger or komp_evidence.LEDGER, again, None

    # What the game says.
    def thing(self, name):
        plugin, _, number = name.strip().partition(":")
        if plugin == "made" and re.fullmatch("[0-9A-Fa-f]{1,6}", number):
            return 0xff << 24 | int(number, 16)
        check(plugin.lower() in self.order and re.fullmatch("[0-9A-Fa-f]{1,6}", number), "unknown thing " + name)
        return self.order.index(plugin.lower()) << 24 | int(number, 16)

    def fill(self, text):
        return re.sub(r"\{([^}]+)\}", lambda m: f"{self.thing(m[1]):08X}", text)

    def ask(self, verb, one="", two=""):
        if self.rejecting and verb != "read":
            raise ValueError("reject would issue " + verb)
        self.reserve(1, 1)
        ticket = uuid.uuid4().hex
        raw = self.cam.lua(SCREEN, " ".join([ticket, verb, one.encode().hex() or "-", two.encode().hex() or "-"]))
        parts = raw.split("\t")
        check(len(parts) == 4 and parts[:2] == ["screen", ticket] and parts[3] == "end", "unreadable answer " + raw[:200])
        self.last = json.loads(parts[2])
        self.log(dict(ask=verb, one=one, screen=self.last))
        return self.last

    def act(self, verb, one="", two=""):
        start = self.clock()
        seen = self.ask(verb, one, two)
        check(seen["state"] in ("ok", "sent"), f"{verb} {one}: {seen.get('why')}, window {seen['window']}")
        check(self.clock() - start <= 15, f"{verb} {one}: the answer came after {self.clock() - start:.0f} s, look before anything else")
        return seen

    def until(self, fits, words, seconds=10):
        """Ignore one late initial observation, never replay the action that preceded it."""
        end = self.clock() + seconds
        first = True
        while True:
            seen = self.ask("read")
            now = self.clock()
            if now > end and first:
                # d20enfull61a op195 took 8.5 s, including 8.1 s on the return path.
                self.log(dict(late_read_s=round(now - end + seconds, 3), next=self.cam.desk.n))
                first = False
                end = now + seconds
                continue
            check(now <= end, f"late read ({now-end:.2f}s past {seconds}s): {words}, window {seen['window']}")
            first = False
            if fits(seen):
                return seen
            self.sleep(0.15)

    def count(self, holder, item):
        """The rows of the record and of the reference together, read natively."""
        f = self.forms
        at = f.form(0x14 if holder == "player" else self.thing(holder))
        check(at, holder + " is not loaded")
        base, number = f.u64(at + 0x50), self.thing(item)
        # A chest keeps the rows of its record at +58, a person at +88. Read live in d19ru47a, instance notebook, Guild furniture.
        kind = f.kind(base)
        check(kind in (0x17, 0x23, 0x24), "unsupported inventory holder")
        rows = f.rows(base + 0x58, 0, 8) if kind == 0x17 else f.container(base)
        changes = f.holds(at)
        check(len(rows) < 200 and len(changes) < 200, "possibly truncated inventory")
        return sum(n for k, n in rows + changes if k == number)

    def quest(self, name):
        at = self.forms.form(self.thing(name))
        check(at and self.forms.kind(at) == 0x3B, "no quest " + name)
        return at

    # The commands.
    def do_limits(self, rest):
        """Per-command reporting thresholds in seconds. Never change a response deadline."""
        for pair in rest.split():
            verb, _, value = pair.partition("=")
            threshold = float(value)
            check(hasattr(self, "do_" + verb.replace("?", "_maybe")) and math.isfinite(threshold)
                  and threshold > 0, "invalid limit " + pair)
            self.limits[verb] = threshold

    def do_note(self, rest):
        return rest

    def reserve(self, seconds, operations):
        if self.deadline is None:
            return
        left = self.deadline - self.clock()
        remaining = 501 - self.cam.desk.n
        check(left >= seconds + 45 and remaining >= operations + 6,
              f"host budget: {left:.0f}s/{remaining} ops left, need {seconds}s/{operations} plus exit")

    def fit_case(self, rows):
        # Admission estimates based on the d20 desk. Keep six exit slots and one travel guard.
        costs = {"enter": (65, 12), "go": (55, 6), "jump": (50, 5), "say": (55, 35),
                 "aim": (5, 3), "turn": (2, 1), "dry": (2, 1), "window": (3, 2), "hold": (5, 2),
                 "walk": (5, 3), "cmd": (2, 1), "disabled": (1, 0), "who": (2, 1), "face": (4, 2),
                 "rays": (2, 1), "running": (1, 0), "shot": (4, 2), "gold": (5, 1), "heard": (2, 1),
                 "limits": (0, 0), "sites": (40, 0), "markers": (20, 12), "near": (10, 7), "reject": (8, 4),
                 "have": (3, 0), "stage": (5, 0), "cell": (1, 0), "note": (0, 0), "view": (2, 0)}
        seconds = operations = 0
        for _, verb, arg in rows:
            if verb == "case":
                break
            t, n = costs["enter"] if verb == "message" and arg.endswith("| load") else costs.get(verb, (10, 6))
            seconds += t
            operations += n
        self.reserve(seconds, operations)

    def do_case(self, rest):
        self.keep()
        name, *files = rest.split()
        how, words = komp_evidence.state(name, self.pack, self.ledger, self.profile, files)
        self.skip = how in ("holds", "look") and not self.again
        if self.skip:
            return "skip " + how + " " + words
        komp_evidence.files(self.pack, files, self.profile)
        self.case, self.look = (name, files), []
        return self.again or words

    def keep(self):
        if self.case and self.folder:
            komp_evidence.store(self.case[0], self.pack, f".work/plays/{self.run}", self.case[1],
                                self.ledger, self.look, self.profile)
            print(self.case[0], "awaits review" if self.look else "passed", flush=True)
        self.case = None

    def do_rays(self, rest):
        values = self.act("rays")["rays"]
        check(values == [1, 1], "reflection settings: " + repr(values))
        self.checked_rays = True
        return values

    def do_reject(self, rest):
        line, sep, expected = rest.rpartition(" => ")
        verb, _, args = line.partition(" ")
        check(sep and expected.strip() and verb in ("use", "enter", "say"), "reject syntax")
        self.rejecting = True
        self.last = None
        try:
            getattr(self, "do_" + verb)(args)
        except Stop as exc:
            screen = self.last or {}
            if verb == "say":
                ready = (screen.get("window") == "dialogue" and not screen.get("speaking")
                         and screen.get("options") and args not in screen["options"])
            else:
                focus = screen.get("focus") or {}
                ready = (screen.get("free") and focus.get("fresh") and focus.get("known")
                         and focus.get("ref") == f"{self.thing(args.partition('|')[0]):08X}")
            check(ready and not str(exc).startswith("late read") and expected in str(exc), f"wrong refusal: {exc}")
            return str(exc)
        except ValueError as exc:
            raise Stop(str(exc)) from exc
        finally:
            self.rejecting = False
        raise Stop("command was not refused")

    def do_markers(self, rest):
        """Compare world-map places and check the compass around a site, in Tamriel units."""
        import math

        before = rest == "before"
        if not before:
            x, y, radius = map(float, rest.split())
            prior = getattr(self, "_marker_start", None)
            self._marker_start = None
            check(prior and radius > 0, "missing reference for markers")
        hud = self.act("markers", "hud")
        check(hud["free"] and hud["world"] == "L_Tamriel" and hud["compass"], "no compass control")
        check(all(0 <= k <= 12 and math.isfinite(d) and d >= 0 for k, _, d in hud["compass"]), "bad compass")
        self.act("markers", "open", hud["owner"])
        end = self.clock() + 8
        while True:
            page = self.act("markers", "map", hud["owner"])
            if page.get("map"):
                break
            check(self.clock() < end, "no world map")
            self.sleep(0.2)
        self.act("markers", "close", page["menu"])
        self.until(lambda s: s["free"], "map did not close")
        check(all(0 <= k <= 15 and math.isfinite(u) and math.isfinite(v)
                  for k, _, u, v in page["map"]), "bad map")
        places = sorted(row for row in page["map"] if 1 <= row[0] <= 12)
        hero = [row[2:] for row in page["map"] if row[0] == 14]
        check(places and len(hero) == 1 and page["zoom"] > 0, "incomplete map controls")
        check(page["at"] == hud["at"], "movement during map read")
        # UE cm to Tamriel coordinates, as in komp_common047.to_world.
        at = [hud["at"][0] / 1.42875, -hud["at"][1] / 1.42875]
        snapshot = (hud["owner"], page["zoom"], places, hero[0], at)
        if before:
            self._marker_start = snapshot
        else:
            check(snapshot[:2] == prior[:2], "different player, world or zoom")
            check(places == prior[2], "world map places changed")
            check(math.dist(at, (x, y)) <= radius, "not at the site")
            # Calibrate each map axis against the two readings of the player icon.
            scale = []
            for i in range(2):
                step = at[i] - prior[4][i]
                delta = hero[0][i] - prior[3][i]
                check(abs(step) > 50 and abs(delta) > 1e-8, "map calibration failed")
                scale.append(step / delta)
            for _, name, u, v in places:
                pos = [at[i] + (p - hero[0][i]) * scale[i] for i, p in enumerate((u, v))]
                check(math.dist(pos, (x, y)) > radius, "map marker at site " + name)
            for _, name, distance in hud["compass"]:
                check(distance > radius + math.dist(at, (x, y)), "compass marker near site " + name)
        return dict(map=len(places), compass=len(hud["compass"]), zoom=page["zoom"], position=at)

    def do_turn(self, rest):
        """Look towards it, near or far, nothing is asked of the caption."""
        return f"{self.act('aim', f'{self.thing(rest):08X}')['range']} cm"

    def do_disabled(self, rest):
        at = self.forms.form(self.thing(rest))
        check(at and self.forms.u32(at + 12) & 0x800, f"{rest} is not disabled")

    def owed(self, now):
        """Seconds until the host takes the next travel. The last one may belong to the play before this one, which was cut or has just ended, so the requests of the run
        are asked, the newest first, no further back than the pause: d60rukey74c op012 and op016."""
        run = getattr(self.cam.desk, "run", None)
        for path in sorted(run.glob("op*.intent"), reverse=True) if isinstance(run, Path) else ():
            age = now - path.stat().st_mtime
            if age >= PAUSE:
                break
            arg = json.loads(path.read_text("utf8")).get("arg") or []
            if len(arg) == 2 and arg[0] == "kcscmd" and TRAVEL.match(arg[1]):
                return PAUSE - age
        return 0

    def do_cmd(self, rest):
        check(self.cam.desk.call("send", ["kcscmd", self.fill(rest)]) == "submitted", "command not confirmed")

    def do_go(self, rest):
        self.until(lambda s: s["free"], "the hero is not free")
        cell = self.forms.u64(self.forms.form(0x14) + 0x80)
        outdoors = not self.forms.read(cell + 0x79, 1)[0] & 1
        self.sleep(self.owed(time.time()))
        if outdoors and self.forms.u32(self.forms.u64(cell + 0xC8) + 0x10) == 0x3C and "tamriel" in rest.lower().split():
            return self.do_jump(rest)
        timing = self.travel(self.cam.desk, lambda: self.do_cmd(rest))
        self.until(lambda s: s["free"], "no control after the travel")
        return timing

    def do_jump(self, rest):
        """A console line to a place of the same world. The game tells no load, so the ground gets 45 s, as long as the
        remote refuses the next travel anyway."""
        old = self.until(lambda s: s["free"], "the hero is not free")
        self.sleep(self.owed(time.time()))
        self.do_cmd(rest)
        self.sleep(45)
        new = self.until(lambda s: s["free"], "no control after the jump", 30)
        check(new["world"] == old["world"] and new["at"] != old["at"], "jump did not move in this world")
        return "same world, no load"

    def do_near(self, rest):
        seen = self.act("near", f"{self.thing(rest):08X}")
        self.sleep(1)
        self.act("aim", f"{self.thing(rest):08X}")
        self.until(lambda s: s.get("focus", {}).get("ref") == f"{self.thing(rest):08X}", "it is not looked at", 5)
        return f"{seen['away']} cm, turn {seen['turn']}"

    def words(self, rest):
        thing, *words = [p.strip() for p in rest.split("|")]
        ref = f"{self.thing(thing):08X}"
        def matches(s):
            focus = s.get("focus") or {}
            if self.rejecting and s["free"] and focus.get("ref") == ref and focus.get("fresh") and focus.get("known"):
                check(words[0] in focus["words"], "wrong caption")
            return (s["window"] == "world" and s["free"] and focus.get("ref") == ref
                    and focus.get("fresh") is True
                    and focus.get("known") is True and focus["words"].count(words[0]) == 1)
        check(len(words) in (2, 3) and all(words), "expected caption and action")
        seen = self.until(matches, f"wrong caption or target: {words[0]}", 5)
        return ref, words, seen["focus"]

    def do_use(self, rest):
        ref, words, focus = self.words(rest)
        check(len(words) == 3 and words[2] in ("loot", "dialogue", "quest", "message", "gone", "toast", "moved"),
              "use requires an expected result")
        title, action, desired = words
        check(focus["words"].count(action) == 1, f"another action {focus['words']}")
        unsafe = []
        if focus["steal"]:
            unsafe.append("red")
        if LOCKS & set(focus["words"]):
            unsafe.append("locked")
        check(not unsafe, " and ".join(unsafe))
        check(set(focus["words"]) == {"E", title, action}, "unexpected HUD text")
        check(desired != "toast" or self.after == "toast", "name the following toast")
        start = self.ask("read") if desired == "moved" else None
        self.act("use", ref, "\t".join(sorted(focus["words"])))
        self.speaker = self.conversation = self.heard_in = None
        if desired == "toast":
            return "waiting for toast"
        if desired == "moved":
            # A ladder whose script moves the hero inside one world, bug 356: a loading screen of two seconds, no load event. It has to end by itself.
            pressed = self.clock()
            seen = self.until(lambda s: s["free"] and s["world"] == start["world"] and max(abs(a - b) for a, b in zip(s["at"], start["at"])) > 100, "the hero is not at another place or the screen stays", 20)
            return f"{max(abs(a - b) for a, b in zip(seen['at'], start['at'])) / 100:.1f} m, control after {self.clock() - pressed:.1f} s"

        def arrived(s):
            check(not s.get("dead"), "hero died after use")
            window = s["window"]
            if desired == "gone":
                obj = self.forms.form(int(ref, 16))
                return bool(s["free"] and obj and self.forms.u32(obj+12) & 0x820)
            if window == desired:
                if desired == "dialogue":
                    check(s["speaker"] == title, "different speaker")
                return desired != "loot" or s["active"]
            if (window == "quest" and desired == "loot" and self.after == "continue?"
                    and s.get("overLoot")):
                return True
            check(window == "world" or (desired == "quest" and window == "loot"), "unexpected window " + window)
            return False

        seen = self.until(arrived, "expected " + desired, 8)
        if desired == "dialogue":
            self.speaker, self.conversation = title, seen.get("conversation")
        return seen["window"]

    def do_enter(self, rest):
        """A door with a load behind it: the same press, then the holds of a travel."""
        ref, words, focus = self.words(rest)
        if words[2:] == ["gate"]:       # a random gate of Oblivion leads to no named place, d21rugate63b op017
            check(focus["door"] == "" and focus["label"] == words[0], f"no gate without a destination: {focus}")
        elif words[2:] == ["short"]:    # the title lost its destination, the model still names one, d31rudaedra54a op198. The cell behind it is asked next.
            check(focus["door"] and focus["label"] == words[0], f"no short title: {focus}")
        else:
            check(focus["door"] and words[0].endswith((": " + focus["door"], " to " + focus["door"])), "different door destination")
        fits = (words[2:] in ([], ["key"], ["gate"], ["short"]) and focus["words"].count(words[1]) == 1 and not focus["steal"]
                and not (set(focus["words"]) - {"E", *words[:2]} - LOCKS))
        locked = bool(LOCKS & set(focus["words"]))
        check(fits and (words[2:] == ["key"] or not locked), f"closed: {focus}")

        def press():
            self.act("use", ref, "\t".join(sorted(focus["words"])))
            if locked:
                # The game names the key it has used and waits for the button. d20ru61a op060, frame 0794.
                seen = self.until(lambda s: s["window"] == "message", "no word about the key", 8)
                self.log(dict(key=seen["labels"]))
                self.act("press", "")
        if self.rejecting:
            raise ValueError("door would open")
        timing = self.travel(self.cam.desk, press)
        self.until(lambda s: s["free"], "no control behind the door")
        return timing

    def do_aim(self, rest):
        ref = f"{self.thing(rest):08X}"
        seen = self.act("aim", ref)
        self.until(lambda s: s.get("focus", {}).get("ref") == ref, "it is not looked at", 5)
        return f"{seen['range']} cm"

    def do_who(self, rest):
        """Everybody alive or dead within so many metres. With names after | one of these records has to be there."""
        reach, _, wanted = rest.partition("|")
        f, near = self.forms, []
        for p in self.act("who")["people"]:
            at = f.form(int(p["ref"], 16))
            if p["away"] <= float(reach or 60) * 100 and at:
                # base is the model Unreal shows, record is the person of the plugin. They may differ, EXP-0921.
                near.append(dict(p, record=f"{f.u32(f.u64(at + 0x50) + 0x10):08X}"))
        wanted = {f"{self.thing(x):08X}" for x in wanted.split(",") if x.strip()}
        check(not wanted or wanted <= {p["record"] for p in near if not p["hidden"]}, f"only {near}")
        return near

    def do_face(self, rest):
        """Look at the nearest creature of this record. One made by a command has no name of its own to turn to."""
        near = [p for p in self.do_who("40") if int(p["record"], 16) == self.thing(rest) and not p["hidden"]]
        check(near, f"nobody of {rest} within 40 m")
        one = min(near, key=lambda p: p["away"])
        return f"{one['ref']} at {self.act('aim', one['ref'])['range']} cm, {'dead' if one['dead'] else 'alive'}"

    def do_gold(self, rest):
        change = int(rest) - self.count("player", "Oblivion:F")
        if change:
            self.do_cmd(f"player.{'additem' if change > 0 else 'removeitem'} 0000000F {abs(change)}")
        self.do_have(f"player Oblivion:F {rest}")

    def do_hold(self, rest):
        _, words, focus = self.words(rest)
        check(len(words) == 2 and words[1] in ("steal", "lock"), "hold needs steal or lock")
        check(focus["steal"] if words[1] == "steal" else LOCKS & set(focus["words"]), f"expected {words[1]}, seen {focus}")
        return focus

    def settled(self, before, seconds=40):
        """Collect the lines until the person is silent again. The talk may end by itself."""
        def silent(s):
            if s["window"] != "dialogue":
                check(s["window"] in ("world", "quest") and self.said, "no spoken answer or another window")
                return True
            check(s["speaker"] == self.speaker and s.get("conversation") == self.conversation, "speaker changed")
            if s["line"] and s["line"] != before and s["line"] not in self.said:
                self.said.append(s["line"])
            return not s["speaking"] and bool(self.said) and bool(s["options"])
        return self.until(silent, "the answer does not end", seconds)

    def do_say(self, rest):
        name, sep, answer = rest.partition("|")
        speaker = name.strip() if sep else self.speaker
        line = answer.strip() if sep else rest
        check(speaker and line, "name the expected speaker")

        def offered(s):
            if s["window"] != "dialogue":
                return False
            check(s["speaker"] == speaker, "different speaker")
            if self.conversation is not None:
                check(self.conversation == s.get("conversation"), "different conversation")
            if self.rejecting and not s["speaking"] and s["options"]:
                check(line in s["options"], "not offered")
            return not s["speaking"] and s["options"].count(line) == 1
        seen = self.until(offered, f"«{line}» is not offered", 15)
        self.speaker, self.conversation = speaker, seen.get("conversation")
        self.said = []
        self.act("say", line, speaker)
        self.settled(seen["line"])
        self.heard_in = self.conversation
        return self.said

    def do_offer(self, rest):
        wanted = sorted(p.strip() for p in rest.split("|"))
        seen = self.until(lambda s: s["window"] == "dialogue" and not s["speaking"] and s["options"], "no replies", 15)
        check(sorted(seen["options"]) == wanted, f"offered {seen['options']}")

    def do_heard(self, rest):
        now = self.ask("read")
        check(now["window"] == "dialogue" and now["speaker"] == self.speaker
              and now.get("conversation") == self.heard_in, "different talk")
        check(rest and any(rest in line for line in self.said), f"heard {self.said}")

    def move(self, verb, rest):
        name, n = (re.fullmatch(r"(.+?)(?:\s+(\d+))?", rest).groups())
        side, own = ("container", "inside") if verb == "take" else ("hero", "mine")
        self.until(lambda s: s["window"] == "loot" and s["active"], "no open container")
        box = self.last["box"]

        def panel(s):
            check(s["window"] == "loot" and s["box"] == box, "changed container")
            return s["active"] and s["expanded"]

        if self.last["tab"] != side and not self.last["expanded"]:
            self.act("expand", side, box)
            self.until(panel, "transfer panels did not open", 5)
        if self.last["tab"] != side:
            self.act("tab", side, box)
            self.until(lambda s: panel(s) and s["tab"] == side, "the side does not change", 5)
        def rows(s, key):
            return sum(r["n"] for r in s[key] if r["name"] == name)
        before = self.last
        check(rows(before, own) == int(n or 1), f"{name}: {rows(before, own)} there")
        self.act(verb, name, box)
        other = "mine" if own == "inside" else "inside"
        seen = self.until(lambda s: s["window"] != "loot" or rows(s, own) == 0, f"{name} does not move", 6)
        if seen["window"] == "loot":
            check(seen["box"] == box, "different list after transfer")
            check(rows(seen, other) == rows(before, other) + int(n or 1), f"{name} is not on the other side")
            return f"{name} moved, both sides counted"
        # A quest popup may cover the list. Then only the native count of the next line can tell where the thing is.
        check(seen["window"] == "quest" and self.after == "have", f"{name}: the list is gone uncounted, window {seen['window']}")
        return f"not counted here, window {seen['window']}"

    def do_take(self, rest):
        return self.move("take", rest)

    def do_put(self, rest):
        return self.move("put", rest)

    def do_continue(self, rest, seconds=10):
        seen = self.until(lambda s: s["window"] == "quest", "no quest popup", seconds)
        self.act("continue", rest)
        self.until(lambda s: s["window"] != "quest", "the popup stays", 6)
        return seen["labels"]

    def do_continue_maybe(self, rest):
        end = self.clock() + 3
        while self.clock() < end:
            if self.ask("read")["window"] == "quest":
                return self.do_continue(rest)
            self.sleep(0.15)
        return "no popup"

    def do_message(self, rest):
        words, button, load = ([p.strip() for p in rest.split("|")] + ["", ""])[:3]
        seen = self.until(lambda s: s["window"] == "message", "no message")
        check(words in [x.strip() for x in seen["labels"]], f"another message {seen['labels']}")  # the game leaves a space behind
        if load:
            check(load == "load", "only the word load may stand there")
            timing = self.travel(self.cam.desk, lambda: self.act("press", button, words))
            self.until(lambda s: s["free"], "no control after the load")
            return timing
        self.act("press", button, words)
        self.until(lambda s: s["window"] != "message" or words not in [x.strip() for x in s["labels"]], "the message stays", 6)

    def do_toast(self, rest):
        # d20ru61a: money, key, then the script notice seven seconds after purchase.
        end = self.clock() + 12
        while self.clock() < end:
            self.reserve(1, 1)
            found = self.cam.lua('local t=actions.widgets(arg) return t ~= "" and t or "none"', rest)
            if self.clock() <= end and any(line.endswith("\t" + rest) for line in found.splitlines()):
                return found[:300]
            self.sleep(0.1)
        raise Stop("not shown: " + rest)

    def do_close(self, rest):
        self.until(lambda s: s["window"] in ("loot", "dialogue") and not s.get("speaking"), "nothing to close")
        self.act("close")
        self.speaker = self.conversation = self.heard_in = None
        self.until(lambda s: s["free"], "the world does not come back", 8)

    def do_close_maybe(self, rest):
        if self.ask("read")["window"] != "world":
            self.do_close(rest)

    def do_menu(self, rest):
        check(rest in ("Inventory", "Magic", "Map", "Journal"), "unknown menu")
        self.act("menu", rest)
        return self.until(lambda s: s["window"] == "hero" and s["page"] == rest,
                          "wrong hero page")["page"]

    def do_pick(self, rest):
        seen = self.ask("read")
        check(seen["window"] == "hero" and seen["page"] in ("Inventory", "Magic") and rest, "no item list")
        end = self.clock() + 15
        page, menu = seen["page"], seen["menu"]
        # Search the current filter first. Magic has All, Inventory has six tabs.
        for i in range(2 if page == "Magic" else 6):
            row = self.act("pick", rest, menu)
            if row["state"] == "sent":
                while self.clock() < end:
                    current = self.act("picked", rest, menu)
                    check(current.get("item") == row["item"] and current["page"] == page, "changed item")
                    if current.get("selected"):
                        return current["row"]
                    self.sleep(.15)
                raise Stop("no selection feedback")
            if i < (1 if page == "Magic" else 5):
                self.act("filter", "", menu)
                self.sleep(.15)
        raise Stop("missing row: " + rest)

    def do_delete(self, rest):
        """Use the verified Delete footer for a highlighted spell. No cancels its question, Yes or Да takes the spell from this disposable hero."""
        name, answer, leave = ([x.strip() for x in rest.split("|")] + ["", ""])[:3]
        check(answer in ("No", "Yes", "Да") and name and leave in ("", "leave"), "only No, Yes or Да is allowed")
        screen = self.ask("read")
        check(screen["window"] == "hero" and screen["page"] == "Magic", "open Magic first")
        menu = screen["menu"]
        if answer == "No" and not self.checked_rays:
            self.do_rays("")
        press = self.act("delete", name, menu)
        check(press["state"] == "sent", "not selected")
        prompt = f"Удалить заклинание «{name}»?" if answer == "Да" else f"Delete the spell “{name}”?"
        question = self.until(lambda s: s["window"] == "message", "no delete question")
        labels = [word.strip() for word in question["labels"]]
        check(labels.count(prompt) == labels.count(answer) == 1, "wrong deletion question")
        if answer != "No":
            self.act("press", answer, prompt)
            if leave:
                self.until(lambda s: s["window"] == "hero" and s["menu"] == menu, "Magic did not resume")
                return self.do_back("")
            self.until(lambda s: s["window"] == "hero" and s["page"] == "Magic" and s["menu"] == menu
                       and not self.act("picked", name, menu).get("item"), "the spell is still in the book")
            return prompt
        self.do_shot("magic_delete_en")
        self.act("cancel", prompt, "No")
        self.until(lambda s: s["window"] == "hero" and s["page"] == "Magic"
                   and s["menu"] == menu, "Magic did not resume")
        check(self.act("picked", name, menu).get("item") == press["item"], "spell missing after No")
        return prompt

    def do_back(self, rest):
        seen = self.ask("read")
        check(seen["window"] == "hero", "not a hero menu")
        self.act("back", seen["page"], seen["menu"])
        self.until(lambda s: s["free"] and s["window"] == "world", "hero menu stays open")

    def do_window(self, rest):
        self.until(lambda s: s["window"] == rest, "not " + rest, 5)

    def do_cell(self, rest):
        f, wanted = self.forms, self.thing(rest)
        cell = f.u32(f.u64(f.form(0x14) + 0x80) + 0x10)
        check(cell == wanted, f"the hero is in {cell:08X}")

    def do_stage(self, rest):
        name, wanted = rest.split()
        end = self.clock() + 5
        while (stage := self.forms.read(self.quest(name) + 0xB8, 1)[0]) != int(wanted):
            check(self.clock() < end, f"{name} is at {stage}")
            self.sleep(0.2)

    def do_running(self, rest):
        name, wanted = rest.split()
        flag = self.forms.read(self.quest(name) + 0x78, 1)[0] & 1
        check(flag == int(wanted), f"{name} running {flag}")

    def do_have(self, rest):
        holder, item, wanted = rest.split()
        end = self.clock() + 3
        while (n := self.count(holder, item)) != int(wanted):
            check(self.clock() < end, f"{holder} has {n} of {item}")
            self.sleep(0.2)

    def footing(self):
        x, y, z, mode, floor, swim = self.cam.lua(WALK, "").split()
        return (float(x), float(y), float(z)), mode == "1" and floor == "true" and swim == "false"

    def do_dry(self, rest):
        check(self.footing()[1], "no ground under the hero or water")

    def do_walk(self, rest):
        before, ground = self.footing()
        check(ground and 0 < float(rest) <= 10, "unsafe walk")
        check(self.cam.lua(STEP, str(float(rest))) == "walking", "no step")
        self.sleep(float(rest) + 0.5)
        after, dry = self.footing()
        way = sum((a - b) ** 2 for a, b in zip(before[:2], after[:2])) ** 0.5
        check(dry, "no ground after the step")
        check(way > 20, f"the hero moved {way:.0f} cm")
        return f"{way:.0f} cm, {'dry' if dry else 'NOT DRY'}"

    @staticmethod
    def whole(raw):
        return (raw[:4] == b"RIFF" and raw[8:12] == b"WEBP" and len(raw) >= 20
                and len(raw) == int.from_bytes(raw[4:8], "little") + 8)

    def clock_now(self):
        """(day, hour, speed) out of the globals 39, 38 and 3A, value at +44. Days and hours as one number of hours in front."""
        hour, day, speed = (struct.unpack("<f", self.forms.read(self.forms.form(n) + 0x44, 4))[0] for n in (0x38, 0x39, 0x3A))
        return day * 24 + hour, speed

    def do_clock(self, rest):
        """The clock of the game runs fast to DAY HOUR and has its own speed again. Never backwards, every midnight on the way is a real one."""
        day, hour = (float(v) for v in rest.split())
        now, own = self.clock_now()
        target = day * 24 + hour
        check(0 < target - now <= 24 * 40 and 0 <= hour < 24 and 0 < own <= 60, f"clock at {now/24:.2f} days, speed {own}")
        end, speed = self.clock() + 120, 0
        try:
            while now < target:
                check(self.clock() < end, "the clock does not arrive")
                want = 20000 if target - now > 8 else 3000
                if want != speed:
                    self.do_cmd(f"set timescale to {want}")
                    speed = want
                self.sleep(0.1)
                now = self.clock_now()[0]
        finally:
            self.do_cmd(f"set timescale to {own:g}")
        self.sleep(0.5)
        now, speed = self.clock_now()
        check(speed == own, f"the speed stands at {speed}")
        return f"day {int(now // 24)}, {now % 24:.2f} h"

    def do_camera(self, rest):
        """A camera without hero and interface for a picture, REMOTE.md wcam. Numbers of the game: x y z, heading, pitch. «camera stop» gives the view back."""
        said = "stop"
        if rest != "stop":
            x, y, z, heading, pitch = (float(v) for v in rest.split())
            check(all(map(math.isfinite, (x, y, z, heading, pitch))) and abs(pitch) <= 89, "bad camera")
            said = f"{x*1.42875:.0f} {-y*1.42875:.0f} {z*1.42875:.0f} {heading-90:.1f} {pitch:.1f}"
        answer = self.cam.lua("return actions.wcam(arg)", said)
        check(rest == "stop" or "moved" in str(answer), f"camera: {answer}")
        self.cam.lua('for _,c in ipairs(FindAllOf("PlayerCameraManager") or {}) do if valid(c) then pcall(function() c:StopAllCameraShakes(true) end) end end return "still"', "")
        self.sleep(3)
        return answer

    def do_view(self, rest):
        """The stand records the hidden desktop all the time, so a picture is the newest frame of it. No operation is spent."""
        since = time.time()
        time.sleep(1.2)
        # The newest file may still be written, 1294.webp of d20ru61a was copied empty. A whole one names its own length.
        for frame in sorted(self.film.glob("*.webp"), key=lambda p: p.stat().st_mtime, reverse=True)[:6]:
            raw = frame.read_bytes()
            if frame.stat().st_mtime >= since and self.whole(raw):
                (self.folder/f"{rest}.webp").write_bytes(raw)
                self.look.append(rest + ".webp")
                return frame.name
        raise Stop("no whole picture since the line began")

    def do_shot(self, rest):
        """One 4K picture for the notes or the gallery, the host makes it. It costs an operation."""
        if not self.checked_rays:
            self.do_rays("")
        desk = self.cam.desk
        made = desk.run/f"op{desk.n:03}.webp"
        check(not made.exists(), "stale picture")
        captured = False
        try:
            desk.call("view", [])
        except Exception as why:
            # The host answers «captured» to a picture, the client lets only «OK …» pass. Identity and intent it has checked before that.
            check(str(why) == "refused operation captured", f"no picture: {why}")
            captured = True
        check(made.is_file(), "missing picture")
        raw = made.read_bytes()
        check(self.whole(raw), "partial picture")
        if captured:
            desk.n, desk.blocked = desk.n + 1, False
        (self.folder/f"{rest}.webp").write_bytes(raw)
        self.look.append(rest + ".webp")
        return f"{made.name}, {made.stat().st_size >> 10} KiB"

    def do_sites(self, rest):
        what, *args = self.fill(rest).split()
        out = self.folder/f"{uuid.uuid4().hex}.json"
        root = HERE.parents[2]
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(root/"testcases/tools/komp_hidden.py"), "--join", "kumm-pack15", str(out),
                        sys.executable, "-B", "-I", "-u", "-X", "utf8", str(root/".work/coord48/sites48.py"), self.run[:3], what,
                        "read", self.run, self.boot, *args], cwd=root, check=True, timeout=120)
        return out.read_text("utf8")[-1500:]

    def play(self, rows):
        for at, (_, verb, rest) in enumerate(rows):
            if verb == "case" and (len(rest.split()) < 2 or at + 1 == len(rows) or rows[at+1][1] == "case"):
                self.log(dict(step="case " + rest, line=rows[at][0], stopped="missing files or steps", next=self.cam.desk.n))
                return False
        for at, (number, verb, rest) in enumerate(rows):
            if self.skip and verb != "case":
                continue
            self.after = rows[at + 1][1] if at + 1 < len(rows) else ""
            start, first = self.clock(), self.cam.desk.n
            try:
                if at == 0 and verb != "case":
                    self.fit_case(rows)
                seen = getattr(self, "do_" + verb.replace("?", "_maybe"))(rest)
                if verb == "case" and not self.skip:
                    self.fit_case(rows[at+1:])
            except (Stop, ValueError, RuntimeError, OSError, subprocess.SubprocessError, AssertionError, KeyError) as why:
                self.log(dict(line=number, step=f"{verb} {rest}", stopped=str(why), next=self.cam.desk.n))
                print(f"{number:3} STOP {verb} {rest}\n    {why}", flush=True)
                return False
            elapsed = self.clock() - start
            took, limit = round(elapsed, 2), self.limits.get(verb)
            mark = "SLOW" if limit is not None and elapsed > limit else "ok"
            self.log(dict(line=number, step=f"{verb} {rest}", seen=seen, seconds=took,
                          ops=[first, self.cam.desk.n], timing=mark, limit_s=limit))
            print(f"{number:3} {mark} {elapsed:5.2f} s  {verb} {rest}" + (f"  → {str(seen)[:160]}" if seen else ""), flush=True)
        self.keep()
        return True


def quick(cam):
    """Camera.lua gives the same script to luac before every request, 128 ms each. Once for each script is enough."""
    known, plain = set(), cam.lua

    def lua(body, arg=""):
        if body not in known:
            known.add(body)
            return plain(body, arg)
        return cam.desk.call("lua", ["local function photo(arg)\n" + body + "\nend\n"
                             "local ok,res=pcall(photo,arg) if not ok then return 'ERROR '..tostring(res) end return res", arg])
    cam.lua = lua
    return cam


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("run")
    cli.add_argument("play", type=Path)
    cli.add_argument("--from", dest="n", type=int, default=1, help="the next free operation of the run")
    cli.add_argument("--name")
    cli.add_argument("--case", help="only this case of the file")
    cli.add_argument("--again", default="", help="why a proven case is played once more")
    cli.add_argument("--copies", type=Path, help="the protected receipt pair, coord47/pair20 of .work by default")
    cli.add_argument("--voice", default="SynthVoiceRu")
    cli.add_argument("--catalog-sha")
    a = cli.parse_args()
    rows = parse(a.play.read_text("utf8"))
    if a.case:
        first = [i for i, r in enumerate(rows) if r[1] == "case" and r[2].split()[0] == a.case]
        if not first:
            raise SystemExit("no such case in the file")
        last = [i for i, r in enumerate(rows) if r[1] == "case" and i > first[0]]
        rows = rows[first[0]:last[0] if last else None]
    from route_stand import Stand, WORK, digest, pre
    from route_agni_start import travel
    from komp_forms import Forms
    if shutil.disk_usage(WORK).free <= 120 << 30:
        raise SystemExit("less than 120 GiB on the drive")
    world_file = WORK/"coord33/runs"/a.run/"world19.json"
    world = json.loads(world_file.read_text("utf8"))
    start = min(world_file.stat().st_mtime, world_file.with_name("active").stat().st_mtime)
    age = time.time() - start
    check(0 <= age < 2100 and 1 <= a.n <= 400, "outside the desk start budget")
    deadline = time.monotonic() + 2100 - age
    copies = (a.copies or WORK/"coord47/pair20").absolute()
    stand = Stand(a.run, a.run[3:5], a.voice, catalog_sha=a.catalog_sha)
    cam = quick(stand.camera(copies, digest((copies/"installation.json").read_bytes()), world["session"], world["pid"], world["started"], a.n))
    order = pre.variants(pre.pinned(stand.pack/"catalog.json", stand.recipe))["full", stand.lang, stand.voice]["plugins"]
    folder = WORK/"plays"/a.run
    folder.mkdir(parents=True, exist_ok=True)
    with (folder/((a.name or a.play.stem) + ".jsonl")).open("x", encoding="utf8") as out:
        def log(row):
            out.write(json.dumps(dict(row, at=time.strftime("%H:%M:%S")), ensure_ascii=False) + "\n")
            out.flush()
        player = Player(cam, Forms(world["pid"]), order, travel=travel, log=log, folder=folder, run=a.run, boot=world["session"],
                        pack=stand.pack, again=a.again, profile=("full", stand.lang, stand.voice), deadline=deadline)
        done = player.play(rows)
    print("next", cam.desk.n)
    raise SystemExit(0 if done else 1)


if __name__ == "__main__":
    main()
