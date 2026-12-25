"""komp_common047.py against a game of numbers, without the game: komp_common047_fake.py [<start>] [-v]. The sound game passes, and a game with one fault is caught in the case it belongs to.
A check of the stand itself, no run in the game. The clock is made up as well, a start takes no time."""
import os
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_common047 as c

TEMP = c.WORK / "fake"
clock, said = [1000.0], []


class Clock:
    """time.time() and time.sleep() of the stand, nobody waits."""
    @staticmethod
    def sleep(seconds): clock[0] += seconds
    @staticmethod
    def time():
        clock[0] += .01
        return clock[0]
    strftime = staticmethod(lambda _: "00:00:00")


c.time = c.run.time = Clock
c.session.say = lambda *a: said.append(" ".join(map(str, a)))
c.session.running = lambda: True
c.run.math.dist = lambda *_: 0
NAMES = "Основные помещения шпиля Фросткрег"


class Game:
    """What the starts ask of the open game, answered from a few numbers. fault names the one thing that is another way."""

    def __init__(self, version, fault=""):
        self.version, self.fault, self.state, self.run = version, fault, {}, TEMP / "run"
        self.world, self.at, self.things = "L_Tamriel", [0.0, 0.0, 0.0], {0xF: 10}
        self.door, self.menu, self.shown = False, None, ["компас"]
        self.key = int(c.number(c.KEY), 16)
        self.state["target"], self.last, self.entries, self.next = "", [], [], 0.0
        self.new = version != "0.4.6"
        self.pid = 0

    def waves(self, *entries):
        """Windows of quests, one after the other with a second between, as in run old144017."""
        self.entries += list(entries) or ["Гильдия магов. Запись в журнале, длинная, как у настоящего задания."]

    def window(self):
        return bool(self.entries) and clock[0] >= self.next

    # the fight
    def place(self, base="", *_, **__): self.state["target"] = "ff000001" if self.fault != "no fighter" else ""
    def clear(self): self.state["target"] = ""
    def ready_up(self): pass
    def crouch(self, _): pass
    def step(self, *_): pass
    def log(self, _="."): return []
    def shot(self, _): self.last = [] if self.fault == "no headshot" else ["KrinikOblivionCombat.dll: headshot 6.00 -> 12.00 sneak x1.00"]

    def still(self, *_): pass
    def keep(self, **values): self.state.update(values)
    def first_person(self): pass

    def send(self, action, _=""):
        if action == "widgets":
            return "OK " + "\n".join(f"w{i}\t{x}" for i, x in enumerate(self.shown + self.entries[:1] * self.window()))
        if action == "quicksave" and self.fault != "no save" and not self.entries:
            for name in ("quicksave.sav", "saves_meta.sav"):
                (c.SAVED / name).write_text("x")
                os.utime(c.SAVED / name, (clock[0] + .1,) * 2)
        return "OK"

    def give(self, form, n=1): self.things[form] = self.things.get(form, 0) + n

    def console(self, line):
        w = line.split()
        if w[0] == "player.additem" and self.fault != "blind":
            self.give(int(w[1], 16), int(w[2]))
        if line == c.GUILD_DONE:
            self.waves(*["Гильдия магов. Запись в журнале, длинная, как у настоящего задания."] * 9)
            if self.fault != "no robe":
                self.give(0x64FDF), self.give(0x64FE0)
            if (self.fault != "no key") if self.new else (self.fault == "key in 0.4.6"):
                self.give(self.key, 2 if self.fault == "two keys" else 1)
        if w[0] == "player.removeitem" and int(w[1], 16) == self.key:
            self.things[self.key] = 1 if self.fault == "comes again" else 0
        if w[0] == "player.moveto":
            if w[1] == c.number(c.DOOR):
                self.at = [92716.0, -206426.0, 56128.0]
            elif self.fault != "no quest":
                self.waves(c.SPIRE_30["ru"] + " мне попался пыльный фолиант, стоит прочесть его.")
        if w[0] == "player.positionworld" and self.fault != "slope":
            self.at = [float(w[1]) * 1.42875, -float(w[2]) * 1.42875, float(w[3]) * 1.42875]

    def press(self, action, _=2):
        if action.endswith("Activate") and self.door and not self.entries:
            if self.things.get(self.key) or self.fault == "open door":
                self.shown.append("Дверь открыта. Использован: Ключ от Шпиля Фросткрег.")
                self.world = "L_PersistentDungeon"
            else:
                self.shown.append("Этот замок невозможно взломать. Вам нужен ключ.")

    def ask(self, body, arg=""):
        if body == c.HELD:
            return "true" if self.window() or self.menu else "false"
        if body == c.run.POPUP:
            if not self.window():
                return "no window"
            self.entries.pop(0)
            self.next = clock[0] + 1.2
            return "closed"
        if body == c.MESSAGE:
            return "no message"
        if body == c.SWEEP:
            self.door = self.fault != "no door" and self.at[0] == 92716.0
            return "looking"
        if body == c.SEEN:
            return f"door|Дверь|{NAMES}|0 90" if self.door else "nothing"
        if body == c.PLACE:
            return f"Hero /Game/Maps/World/{self.world}|" + " ".join(f"{v:.0f}" for v in self.at)
        if body == c.run.WHERE:
            return " ".join(f"{v:.0f}" for v in self.at) + " 200"
        if body == "open":
            self.menu = arg
        if body == c.run.STATE:
            return "tab=3 page=0 zoom=1 least=1" if self.menu else "tab=- page=1"
        if body == c.run.CLOSE:
            self.menu = None
        if body == c.run.MOVE:
            if arg.startswith("93566") and self.fault != "no quest":
                self.waves(c.SPIRE_20["ru"] + ". Стоит пройти внутрь этой любопытной башни.")
            self.at = [92716.0, -206426.0, 56128.0]
            return "true"
        if body == c.BAG:
            return "" if self.fault == "no name" else "3|0|1|0|0|FrostcragSpireKey|Ключ от Шпиля Фросткрег"
        if body == c.FIGHT:
            return "fighting" if self.state["target"] else "gone"
        if body == c.FOUGHT:
            blows, blocks = (30, 9) if self.new and self.fault != "same fight" else (17, 4)
            return f"over|2700|2500|2={blows}|3={blows}|6={blocks}|-1=60"
        if body == c.MARKERS:
            return "" if self.fault == "no map" else "1|2|Бравил\n1|2|Чейдинхол\n0|5|Руины"
        return "asked"


class Memory:
    def __init__(self, game): self.game = game
    def form(self, number): return number
    def holds(self, _): return list(self.game.things.items())


def play(start, version, fault="", language="ru"):
    shutil.rmtree(TEMP, ignore_errors=True)
    (TEMP / "run").mkdir(parents=True)
    (TEMP / "saved").mkdir()
    c.WORK, c.SAVED = TEMP, TEMP / "saved"
    said.clear()
    game, stand = Game(version, fault), object.__new__(c.Stand)
    stand.g, stand.scene, stand.open_action, stand.bad, stand.see, stand.since = game, game, "open", [], [], 0
    stand.forms, stand.version, stand.language, stand.before, stand.notices = Memory(game), version, language, version == "0.4.6", []
    stand.setting = lambda _: [50 if fault == "setting" else 80]
    if start in ("keykept", "keyold"):
        game.things[game.key] = 0 if fault == "no key" else 1
    if start == "fight" and version != "0.4.6":
        (TEMP / "fight_0.4.6.json").write_text('{"rows": {"goblin": {"blows": 17, "blocks": 4}, "skeleton": {"blows": 17, "blocks": 4}, "wolf": {"blows": 17, "blocks": 4}}}')
    try:
        getattr(stand, start)()
    except AssertionError as e:
        stand.bad.append(f"broke off: {e}")
    return stand


# start, version, fault: every failed case holds one of these words and every word is found. No words: everything passes
EXPECTED = [
    ("old", "0.4.6", "", ()),
    ("old", "0.4.6", "blind", ("T0",)),
    ("old", "0.4.6", "key in 0.4.6", ("the archmage has no key", "stays shut")),
    ("old", "0.4.6", "no robe", ("T2 robe",)),
    ("old", "0.4.6", "open door", ("stays shut",)),
    ("old", "0.4.6", "no door", ("T5 door",)),
    ("old", "0.4.6", "slope", ("T5 door", "V3 Chorrol", "V3 Bruma", "V3 Cheydinhal")[1:]),
    ("old", "0.4.6", "no map", ("the map has markers",)),
    ("old", "0.4.6", "no save", ("archmage_lake", "archmage")),
    ("old", "0.4.7", "", ("broke off",)),
    ("key", "0.4.7", "", ()),
    ("key", "0.4.7", "no key", ("T2 the archmage has the key", "T2 and only one", "T3 the door", "T4 one key")),
    ("key", "0.4.7", "two keys", ("T2 the archmage has the key", "T2 and only one", "T4 one key")),
    ("key", "0.4.7", "no name", ("T2 the name",)),
    ("key", "0.4.7", "no quest", ("stage 20", "stage 30")),
    ("key", "0.4.7", "open door", ("T1 the door is shut",)),
    ("keykept", "0.4.7", "", ()),
    ("keykept", "0.4.7", "comes again", ("does not come again",)),
    ("keykept", "0.4.7", "no key", ("one key after a new start", "still one")),
    ("keyold", "0.4.7", "", ()),
    ("keyold", "0.4.7", "no key", ("has the key after the load", "and only one", "the door opens")),
    ("fight", "0.4.6", "", ()),
    ("fight", "0.4.7", "", ()),
    ("fight", "0.4.7", "same fight", ("faster than",)),
    ("fight", "0.4.7", "no fighter", ("R7 goblin", "R7 skeleton", "R7 wolf", "faster")),
    ("fight", "0.4.7", "setting", ("iNumber",)),
    ("fight", "0.4.7", "no headshot", ("into the head",)),
]

if __name__ == "__main__":
    only, wrong = [x for x in sys.argv[1:] if x != "-v"], 0
    for start, version, fault, words in EXPECTED:
        if only and start not in only:
            continue
        stand = play(start, version, fault)
        good = all(any(w in b for b in stand.bad) for w in words) and all(any(w in b for w in words) for b in stand.bad)
        wrong += not good
        print("ok   " if good else "WRONG", start, version, fault or "sound", "->", stand.bad)
        if not good or "-v" in sys.argv:
            print("\n".join("      " + x for x in said))
    shutil.rmtree(TEMP, ignore_errors=True)
    raise SystemExit(wrong)
