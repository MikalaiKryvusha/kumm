"""One player for every quest, person, chest and door: play.py RUN FILE.play [--from N] [--name NAME]

RUN is a protected run whose loaded world is checked, .work/coord33/runs/RUN/world19.json. A play is a text, one step a line,
`#` begins a comment. Things are named PLUGIN:NUMBER, LI_EmpireHeart:4775 or Oblivion:F, the order of the installed pack gives the
rest. In cmd and sites the same names stand in braces, {LI_EmpireHeart:4772}.

  case ID NAME ...    the case and the files it depends on, a pass is kept in komp_evidence.json, the next case line ends it
                      with pictures it stays open until «komp_evidence.py seen ID WORDS»
  turn THING          look towards it from any distance   face RECORD   towards the nearest creature of it   disabled THING
  cmd LINE            a console line                      go LINE             a travel, 45 s and 30 s from the load, inside Tamriel 45 s without a load
  jump LINE           the same without waiting for a load, for another world than Tamriel
  near THING          stand beside it and look at it      aim THING    only look      enter THING | CAPTION | VERB   a door with a load
  who [METRES] [| THING, THING]    who is around, these records have to be      gold N       the purse holds exactly N
                                                          use THING | CAPTION | VERB    press E on it, the words have to fit
  hold THING | CAPTION | steal|lock     it is seen and it is not to be touched
  say WORDS           a reply, waits for the answer       offer A | B         exactly these replies     heard WORDS   was said since
  take NAME [n]       from the container                  put NAME [n]        into it, moves the whole row, n is its count
  continue QUEST      close the quest popup               continue? QUEST     if one comes within 3 s
  message WORDS [| BUTTON [| load]]    load when the button leads to another cell    toast WORDS                close  close?       the loot or the talk, the world comes back
  window NAME   cell THING   stage QUEST n   running QUEST 0|1   have player|THING ITEM n   dry   walk SECONDS
  sites route|places46 ARGS   view NAME   the film, no operation   shot NAME   one 4K picture   note WORDS

The step after an action begins with the first reply of the game that fits. A refusal, another window, a wrong count or a lost
answer ends the play, nothing is sent twice. Everything read goes to .work/plays/RUN/NAME.jsonl, pictures are looked at afterwards.
[TESTED: 2026-12-30 · d20ru60a op047 to op056: cell, dry, view, sites, who, cmd, go · testcases/reports/2026-12-30_coord060.md]
[NOT-TESTED] in the game as commands of this file: near, use, enter, say, take, put, continue, message, toast, close, walk, gold, jump. Their
handlers were used by the clients of the same day in d20ru60a, the first play decides.
"""
import argparse
import json
from pathlib import Path
import re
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
         "Очень сложный", "Нужен ключ", "Very Easy", "Easy", "Average", "Hard", "Very Hard", "Needs a Key", "Requires a Key"}
WALK = """local pc=controller() local h=pc:K2_GetPawn() local m=h.CharacterMovement local p=h:K2_GetActorLocation()
local s=h.OblivionActorStatePairingComponent
return ("%.1f %.1f %.1f %d %s %s"):format(p.X,p.Y,p.Z,m.MovementMode,tostring(m.CurrentFloor.bWalkableFloor),tostring(s.bIsSwimming))"""
STEP = """local n=tonumber(arg) local pc=controller() local h=pc:K2_GetPawn()
local sub=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Movement/IA_Game_Movement_MovementForward.IA_Game_Movement_MovementForward")
assert(valid(sub) and valid(ia) and not pc:IsMoveInputIgnored(),"no movement")
local left=n LoopAsync(33,function() ExecuteInGameThread(function() if left>0 and valid(sub) then
 sub:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{}) end end) left=left-1 return left<=0 end) return "walking" """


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
            rows.append((number, verb, rest.strip()))
    return rows


class Player:
    def __init__(self, cam, forms, order, *, travel, log=print, clock=time.monotonic, sleep=time.sleep, folder=None, run="", boot="",
                 pack=None, ledger=None, again=""):
        self.cam, self.forms, self.order = cam, forms, [Path(p).stem.lower() for p in order]
        self.travel, self.log, self.clock, self.sleep = travel, log, clock, sleep
        self.folder, self.run, self.boot, self.film = folder, run, boot, FILM/run
        self.said, self.last, self.after, self.look = [], None, "", []
        self.pack, self.ledger, self.again, self.case = pack, ledger or komp_evidence.LEDGER, again, None

    # What the game says.
    def thing(self, name):
        plugin, _, number = name.strip().partition(":")
        check(plugin.lower() in self.order and re.fullmatch("[0-9A-Fa-f]{1,6}", number), "unknown thing " + name)
        return self.order.index(plugin.lower()) << 24 | int(number, 16)

    def fill(self, text):
        return re.sub(r"\{([^}]+)\}", lambda m: f"{self.thing(m[1]):08X}", text)

    def ask(self, verb, one="", two=""):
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
        """The first reading that fits. An answer behind the deadline decides nothing, however well it fits."""
        end = self.clock() + seconds
        while True:
            seen = self.ask("read")
            late = self.clock() > end
            if fits(seen) and not late:
                return seen
            check(not late, f"{words}, window {seen['window']}")
            self.sleep(0.15)

    def count(self, holder, item):
        """The rows of the record and of the reference together, read natively."""
        f = self.forms
        at = f.form(0x14 if holder == "player" else self.thing(holder))
        check(at, holder + " is not loaded")
        base, number = f.u64(at + 0x50), self.thing(item)
        # A chest keeps the rows of its record at +58, a person at +88. Read live in d19ru47a, instance notebook, Guild furniture.
        rows = f.rows(base + 0x58, 0, 8) if f.kind(base) == 0x17 else f.container(base) if f.kind(base) in (0x23, 0x24) else []
        return sum(n for k, n in rows + f.holds(at) if k == number)

    def quest(self, name):
        at = self.forms.form(self.thing(name))
        check(at and self.forms.kind(at) == 0x3B, "no quest " + name)
        return at

    # The commands.
    def do_note(self, rest):
        return rest

    def do_case(self, rest):
        """A proven case is not played again while its files are the same. House rule 63."""
        name, *files = rest.split()
        how, words = komp_evidence.state(name, self.pack, self.ledger)
        check(how != "holds" or self.again, f"{name} is proven on the same files: {words}. A repeat needs --again and a reason")
        komp_evidence.files(self.pack, files)
        self.keep()
        self.case, self.look = (name, files), []
        return self.again or words

    def keep(self):
        """The end of a case: everything since its line has passed."""
        if self.case and self.folder:
            komp_evidence.store(self.case[0], self.pack, f".work/plays/{self.run}", self.case[1], self.ledger, self.look)
            print(self.case[0], "is proven for these files" + (f", now look at {', '.join(self.look)}" if self.look else ""), flush=True)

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

    def do_cmd(self, rest):
        check(self.cam.desk.call("send", ["kcscmd", self.fill(rest)]) == "submitted", "command not confirmed")

    def do_go(self, rest):
        self.until(lambda s: s["free"], "the hero is not free")
        cell = self.forms.u64(self.forms.form(0x14) + 0x80)
        outdoors = not self.forms.read(cell + 0x79, 1)[0] & 1
        if outdoors and self.forms.u32(self.forms.u64(cell + 0xC8) + 0x10) == 0x3C and "tamriel" in rest.lower().split():
            return self.do_jump(rest)
        timing = self.travel(self.cam.desk, lambda: self.do_cmd(rest))
        self.until(lambda s: s["free"], "no control after the travel")
        return timing

    def do_jump(self, rest):
        """A console line to a place of the same world. The game tells no load, so the ground gets 45 s, as long as the
        remote refuses the next travel anyway."""
        self.until(lambda s: s["free"], "the hero is not free")
        self.do_cmd(rest)
        self.sleep(45)
        self.until(lambda s: s["free"], "no control after the jump", 30)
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
        seen = self.until(lambda s: s.get("focus", {}).get("ref") == ref and set(words[:1]) <= set(s["focus"]["words"] + [s["focus"]["door"]]),
                          f"not «{' '.join(words)}» on {thing}: {(self.last or {}).get('focus')}", 5)
        return ref, words, seen["focus"]

    def do_use(self, rest):
        ref, words, focus = self.words(rest)
        check(len(words) == 2 and words[1] in focus["words"], f"another action {focus['words']}")
        check(not focus["steal"], "the caption is red")
        check(not LOCKS & set(focus["words"]), "it is locked")
        self.act("use", ref)
        if self.after == "toast":
            return "sent"
        seen = self.until(lambda s: not s["free"] or s.get("focus", {}).get("ref") != ref, "nothing happened after E", 8)
        return seen["window"]

    def do_enter(self, rest):
        """A door with a load behind it: the same press, then the holds of a travel."""
        ref, words, focus = self.words(rest)
        fits = words[1:2] and words[1] in focus["words"] and not focus["steal"]
        locked = bool(LOCKS & set(focus["words"]))
        check(fits and (words[2:] == ["key"] or not locked), f"closed: {focus}")

        def press():
            self.act("use", ref)
            if locked:
                # The game names the key it has used and waits for the button. d20ru61a op060, frame 0794.
                seen = self.until(lambda s: s["window"] == "message", "no word about the key", 8)
                self.log(dict(key=seen["labels"]))
                self.act("press", "")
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
        check(not wanted or wanted <= {p["record"] for p in near}, f"only {near}")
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
                return True
            if s["line"] and s["line"] != before and s["line"] not in self.said:
                self.said.append(s["line"])
            return not s["speaking"] and bool(self.said) and bool(s["options"])
        return self.until(silent, "the answer does not end", seconds)

    def do_say(self, rest):
        seen = self.until(lambda s: s["window"] == "dialogue" and not s["speaking"] and rest in s["options"], f"«{rest}» is not offered", 15)
        self.said = []
        self.act("say", rest)
        self.settled(seen["line"])
        return self.said

    def do_offer(self, rest):
        wanted = sorted(p.strip() for p in rest.split("|"))
        seen = self.until(lambda s: s["window"] == "dialogue" and not s["speaking"] and s["options"], "no replies", 15)
        check(sorted(seen["options"]) == wanted, f"offered {seen['options']}")

    def do_heard(self, rest):
        check(any(rest in line for line in self.said), f"heard {self.said}")

    def move(self, verb, rest):
        name, n = (re.fullmatch(r"(.+?)(?:\s+(\d+))?", rest).groups())
        side, own = ("container", "inside") if verb == "take" else ("hero", "mine")
        self.until(lambda s: s["window"] == "loot" and s["active"], "no open container")
        if self.last["tab"] != side:
            self.act("tab", side)
            self.until(lambda s: s["window"] == "loot" and s["tab"] == side, "the side does not change", 5)
        def rows(s, key):
            return sum(r["n"] for r in s[key] if r["name"] == name)
        before = self.last
        check(rows(before, own) == int(n or 1), f"{name}: {rows(before, own)} there")
        self.act(verb, name)
        other = "mine" if own == "inside" else "inside"
        seen = self.until(lambda s: s["window"] != "loot" or rows(s, own) == 0, f"{name} does not move", 6)
        if seen["window"] == "loot":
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
            timing = self.travel(self.cam.desk, lambda: self.act("press", button))
            self.until(lambda s: s["free"], "no control after the load")
            return timing
        self.act("press", button)
        self.until(lambda s: s["window"] != "message" or words not in [x.strip() for x in s["labels"]], "the message stays", 6)

    def do_toast(self, rest):
        end = self.clock() + 4
        while self.clock() < end:
            found = self.cam.lua("return actions.widgets(arg)", rest)
            if any(line.endswith("\t" + rest) for line in found.splitlines()):
                return found[:300]
            self.sleep(0.1)
        raise Stop("not shown: " + rest)

    def do_close(self, rest):
        self.until(lambda s: s["window"] in ("loot", "dialogue") and not s.get("speaking"), "nothing to close")
        self.act("close")
        self.until(lambda s: s["free"], "the world does not come back", 8)

    def do_close_maybe(self, rest):
        if self.ask("read")["window"] != "world":
            self.do_close(rest)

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
        before, _ = self.footing()
        check(self.cam.lua(STEP, str(int(float(rest) * 30))) == "walking", "no step")
        self.sleep(float(rest) + 0.5)
        after, dry = self.footing()
        way = sum((a - b) ** 2 for a, b in zip(before[:2], after[:2])) ** 0.5
        check(way > 20, f"the hero moved {way:.0f} cm")
        return f"{way:.0f} cm, {'dry' if dry else 'NOT DRY'}"

    def do_view(self, rest):
        """The stand records the hidden desktop all the time, so a picture is the newest frame of it. No operation is spent."""
        since = time.time()
        time.sleep(1.2)
        # The newest file may still be written, 1294.webp of d20ru61a was copied empty. A whole one names its own length.
        for frame in sorted(self.film.glob("*.webp"), key=lambda p: p.stat().st_mtime, reverse=True)[:6]:
            raw = frame.read_bytes()
            if frame.stat().st_mtime >= since and raw[:4] == b"RIFF" and len(raw) == int.from_bytes(raw[4:8], "little") + 8:
                (self.folder/f"{rest}.webp").write_bytes(raw)
                self.look.append(rest + ".webp")
                return frame.name
        raise Stop("no whole picture since the line began")

    def do_shot(self, rest):
        """One 4K picture for the notes or the gallery, the host makes it. It costs an operation."""
        desk = self.cam.desk
        made = desk.run/f"op{desk.n:03}.webp"
        try:
            desk.call("view", [])
        except Exception as why:
            # The host answers «captured» to a picture, the client lets only «OK …» pass. Identity and intent it has checked before that.
            check(str(why) == "refused operation captured" and made.is_file() and made.stat().st_size, f"no picture: {why}")
            desk.n, desk.blocked = desk.n + 1, False
        shutil.copyfile(made, self.folder/f"{rest}.webp")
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
        for at, (number, verb, rest) in enumerate(rows):
            self.after = rows[at + 1][1] if at + 1 < len(rows) else ""
            start, first = self.clock(), self.cam.desk.n
            try:
                seen = getattr(self, "do_" + verb.replace("?", "_maybe"))(rest)
            except (Stop, TimeoutError) as why:
                self.log(dict(line=number, step=f"{verb} {rest}", stopped=str(why), next=self.cam.desk.n))
                print(f"{number:3} STOP {verb} {rest}\n    {why}", flush=True)
                return False
            took = round(self.clock() - start, 1)
            self.log(dict(line=number, step=f"{verb} {rest}", seen=seen, seconds=took, ops=[first, self.cam.desk.n]))
            print(f"{number:3} ok {took:5.1f} s  {verb} {rest}" + (f"  → {str(seen)[:160]}" if seen else ""), flush=True)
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
    world = json.loads((WORK/"coord33/runs"/a.run/"world19.json").read_text("utf8"))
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
                        pack=stand.pack, again=a.again)
        done = player.play(rows)
    print("next", cam.desk.n)
    raise SystemExit(0 if done else 1)


if __name__ == "__main__":
    main()
