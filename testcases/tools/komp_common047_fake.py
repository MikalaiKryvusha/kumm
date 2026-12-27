"""komp_common047.py against a game of numbers, without the game: komp_common047_fake.py [<start>] [-v]. The sound game passes, and a game with one fault is caught in the case it belongs to.
A check of the stand itself, no run in the game. The clock is made up as well, a start takes no time."""
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess as REAL
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_common047 as c
sys.path.insert(0, str(Path(__file__).resolve().parent / "komp-voices"))
import king  # noqa: E402

TEMP = c.WORK / f"fake{os.getpid()}"          # several plays may run side by side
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


class Quiet:
    """A program beside the game that does nothing."""
    def __init__(self, *_, **__): pass
    def wait(self, _=0): return 0


def program(command, **_):
    """game_sound.exe: a plant with two tones that grow weaker with the way, wind everywhere. PresentMon: three frames."""
    import numpy as np
    file, game = Path(command[-1]), Game.now
    if "--output_file" in command:
        Path(command[command.index("--output_file") + 1]).write_text("MsBetweenPresents,MsCPUBusy,MsGPUBusy\n0,0,0\n" + "10,8,NA\n" * 300)
        return
    clock[0] += 5
    at, rng = np.arange(48000 * 5) / 48000, np.random.default_rng(len(file.name))
    reach = 80 if game.new and game.fault != "short reach" else 20
    loud = 0 if game.picked and game.fault != "ghost chime" else .2 * max(0, 1 - game.metres / reach) * (2 if game.fault == "two chimes" else 1)
    sound = loud * (np.sin(2 * np.pi * 2100 * at) + np.sin(2 * np.pi * 3700 * at)) + rng.normal(0, .004, len(at))
    with c.wave.open(str(file), "wb") as f:
        f.setnchannels(2), f.setsampwidth(2), f.setframerate(48000)
        f.writeframes(np.repeat((np.clip(sound, -1, 1) * 32767).astype("<i2"), 2).tobytes())


import komp_brew201 as brewing
c.time = c.run.time = brewing.time = Clock
c.session.say = lambda *a: said.append(" ".join(map(str, a)))
c.session.running = lambda: True
c.run.math.dist = lambda *_: 0
c.subprocess = type("Programs", (), dict(Popen=Quiet, run=staticmethod(program), CREATE_NO_WINDOW=0))
UNREAL = 1.42875
c.post_key = lambda *_: Game.now.escape()
# the herbs of the flower cases as they are in Oblivion.esm, thirty made up beside them, and the words of the effects
HERBS = {c.APPLE: ["REFA", "DGAT7", "FOAT2", "DGHE"], c.BEEF: ["REFA", "SHLD", "FOAT3", "DSPL"], c.GINKGO: ["REAT4", "FOSP", "DGAT7", "SHDG"], c.GARLIC: ["RSDI", "DGAT3", "FRSH", "FOAT0"]}
HERBS.update({0x40000 + i: [f"X{(i * k + k) % 17}" for k in (1, 3, 5, 7)] for i in [*range(16), *range(17, 32)]})     # the seventeenth would carry one effect four times
WORDS = {"REFA": "Восст. запаса сил", "REAT4": "Восст. скорости", "RSDI": "Сопрот. болезням", "DGAT7": "Повреждение удачи", "FOAT4": "Повышение скорости"}
HARMFUL = ("DG", "SHDG", "X1")
DOOR_AT = [92716.0, -206426.0, 56128.0]
INSIDE = "Шпиль Фросткрег - Основные помещения"
LONG = "Гильдия магов. Запись в журнале, длинная, как у настоящего задания."

# spell: [(name, number of the value, strength, seconds)] in the new pack and in 0.4.6
SPELLS = {
    "00014F0C": ([("Щит", 90, 80, 60)],) * 2,
    "00177207": ([("Кулак Талоса", 0, 25, 1800)], [("Кулак Талоса", 0, 10, 600)]),
    "00177206": ([("Скорость", 4, 25, 1800), ("Магия", 9, 100, 1800)], [("Скорость", 4, 10, 600), ("Магия", 9, 10, 600)]),
    "00177204": ([("Здоровье", 8, 100, 1800)], [("Здоровье", 8, 10, 600)]),
    "0006A8DA": ([("Рунные лук и шлем", 91, 0, 600), ("Меткость", 28, 25, 600)], [("Рунные лук и шлем", 91, 0, 120)]),
    "0006B69E": tuple([("Тень Джоун", n, 30, s) for n in (31, 26, 13)] for s in (300, 120)),
    "0006A8D8": ([("Айлейдский источник", 9, 100, 1800)], [("Айлейдский источник", 9, 50, 300)]),
}
HEALS = {"00177207": (500, 200), "00177206": (500, 200), "00177204": (500, 200)}
# style: block, attack, pauses, holds as (0.4.6, the plugin)
STYLES = {0x064F45: ((0, 85, 1, 2, 1, 2), (40, 85, .15, .25, .25, .75)), 0x02F243: ((40, 70, 1, 4, 1, 4), (55, 90, .5, .6, .1, 1)),
          0x02F47D: ((30, 80, 1, 3, 1, 3), (40, 85, .4, .72, .5, 1)), 0x0CA0D7: ((10, 75, .5, 1.5, .5, 1.5), (30, 85, .14, .25, .25, .75))}


def cstd(block, attack, *times):
    raw = bytearray(124)
    raw[36], raw[37] = block, attack
    struct.pack_into("<2f", raw, 28, *times[:2])
    struct.pack_into("<2f", raw, 72, *times[2:])
    return bytes(raw)


class Record:
    def __init__(self, number, body): self.tag, self.form, self.body = b"CSTY", ("oblivion.esm", number), body


READER = {"walk": lambda _, name: [Record(n, cstd(*rows[name != "Oblivion.esm"])) for n, rows in STYLES.items()], "fields": lambda body: [(b"CSTD", body, b"")]}
c.runpy = type("Runpy", (), {"run_path": staticmethod(lambda _: READER)})


class Game:
    """What the starts ask of the open game, answered from a few numbers. fault names the one thing that is another way."""

    def __init__(self, version, fault=""):
        self.version, self.fault, self.run, self.pid, self.new = version, fault, TEMP / "run", 0, version != "0.4.6"
        self.state, self.last = {"target": ""}, []
        self.world, self.at, self.things = "L_Tamriel", [0.0, 0.0, 0.0], {0xF: 10}
        self.door, self.menu, self.shown, self.entries, self.next = False, None, ["компас"], [], 0.0
        self.key = int(c.number(c.KEY), 16)
        self.values, self.works, self.wound, self.burns, self.god = {n: 50 for n in range(95)}, [], 0, [], False
        self.values.update({8: 73, 61: 0, 64: 0})
        self.worn, self.question, self.yaw, self.stands, self.pilgrim = set(), False, 0, "", False
        self.bench, self.view, self.effects_, self.harmful, self.top, self.at_line, self.every, self.picked_, self.pot = False, False, [], False, 0, -1, False, None, []
        Game.now, self.metres, self.picked = self, 10.0, False
        # the guild, the arrows, the world's pace
        self.sold, self.stage, self.quests, self.talking = 0, 0, set(), False
        self.lines_, self.offers, self.brief = [], False, []        # his lines as (words, from, to), the question whether the hero takes the work, lines in the corner as (words, from, to)
        self.page, self.tab, self.looked = {}, "3", set()           # the journal: {quest: its last entry}, the page of the menu, the windows that were on the screen at a look
        self.arrows, self.loosed, self.pace, self.since, self.foe, self.fires_at = {}, 0, 1.0, clock[0], "", None

    # the windows of quests, one after the other with a second between, as in run old144017
    def window(self): return bool(self.entries) and clock[0] >= self.next and not self.talking

    def up(self):
        """With this fault a window comes up right behind the first look at the screen, run guild005848."""
        return self.fault != "a window behind the look" or self.entries[0] in self.looked

    def still(self, *_): clock[0] += 3              # a picture in 4K takes as long as a line in the corner stands, run key201645
    def keep(self, **values): self.state.update(values)
    def first_person(self): pass

    def send(self, action, _=""):
        if action == "widgets":
            brief = [text for text, begins, ends in self.brief if begins <= clock[0] < ends]
            window = self.entries[:1] * self.window()
            words = window * bool(window and self.up())
            words = words + ["Корень Нирна"] * (self.world == "plant" and self.metres < 2 and not self.picked)
            self.looked.update(window)
            return "OK " + "\n".join(f"w{i}\t{x}" for i, x in enumerate(self.shown + brief + words))
        if action == "quicksave" and self.fault != "no save" and not self.entries:
            for name in ("quicksave.sav", "saves_meta.sav"):
                (c.SAVED / name).write_text("x")
                os.utime(c.SAVED / name, (clock[0] + .1, clock[0] + .1))
        return "OK"

    def give(self, form, n=1): self.things[form] = self.things.get(form, 0) + n

    # the page of alchemy
    def list_of_effects(self):
        known = 1 + sum(self.value(19) >= s for s in (25, 50, 75))
        bag = [h for h in HERBS if self.things.get(h, 0) > 0]
        rows, master = {}, self.value(19 if self.fault != "ring not asked" else 18) >= 99
        for h in bag:
            for i, e in enumerate(HERBS[h][:known]):
                rows[e] = e in rows or (i == 0 and (master or self.fault == "a novice is a master"))
        if not self.new or self.fault == "no archive":
            rows = dict.fromkeys(rows, False)
        return sorted((WORDS.get(e, "Эффект " + e), mark, e.startswith(HARMFUL)) for e, mark in rows.items())

    def tab_lines(self): return [x for x in self.effects_ if x[2] == self.harmful]

    def escape(self):
        self.view = False
        if self.fault == "Esc shuts the page":
            self.bench = False

    def alchemy(self, body, arg):
        import komp_brew201 as brew
        if body == brew.LEAVE:
            self.bench = False
            self.repair = self.fault == "repair covers bag"
        elif not self.bench:
            return "no page"
        elif body == c.FILTERS:
            if arg == "open":
                self.view, self.effects_, self.harmful, self.top, self.at_line = True, self.list_of_effects(), False, 0, -1
            elif arg == "shut":
                self.view = False
            elif arg in ("good", "bad"):
                self.harmful, self.top = arg == "bad", 0
            elif arg == "all":
                self.every = not self.every
            elif arg == "clear":
                self.picked_ = None
            elif arg == "is all":
                return str(self.every).lower()
            elif arg == "is open":
                return str(self.view).lower()
            return arg
        elif body == c.WISHES:
            return chr(10).join(f"{int(m)}|{int(h)}|{t}" for t, m, h in self.effects_)
        elif body == c.LINES:
            out = []
            for i, (t, m, _) in enumerate(self.tab_lines()[self.top:self.top + 6]):
                if self.fault == "a flower stays behind" and self.top and i == 0:
                    m = not m
                f = 3 if m else 1
                out.append(f"{f if self.new else '-'}|{0 if t == self.picked_ else 1}|{f if self.new else '-'}|{0 if self.top + i == self.at_line else 1}|{t}")
            return chr(10).join(out)
        elif body == c.STEP_TO:
            self.at_line = int(arg)
            self.top = max(0, min(self.at_line, len(self.tab_lines()) - 6))
        elif body == c.WISH:
            self.picked_ = arg
        elif body == brew.LIST:
            code = {v: k for k, v in WORDS.items()}.get(self.picked_, (self.picked_ or "").replace("Эффект ", ""))
            bag = [h for h in HERBS if self.things.get(h, 0) > 0]
            return ";".join(f"{i} {self.things[h]}" for i, h in enumerate(bag) if not self.picked_ or code in HERBS[h])
        elif body == brew.TAKE:
            self.pot.append([h for h in HERBS if self.things.get(h, 0) > 0][int(arg)])
        elif body == brew.READ:
            return "effect|Restore Fatigue|1|1" if set(self.pot) == {c.APPLE, c.BEEF} else "price|0"
        elif body == brew.CREATE and self.fault != "ignored Create":
            assert len(set(self.pot)) == 2
            for herb in self.pot:
                self.things[herb] -= 1
            if self.fault != "missing bottle":
                self.bottle = arg
        return "asked"

    # the arrows: their end comes by the machine, seen in the game on 26 December 2026. «obeys»: by the world
    def pass_time(self):
        spent, self.since = clock[0] - self.since, clock[0]
        for a in self.arrows.values():
            a["age"] += spent * (self.pace if self.fault == "obeys" else 1)
        end = 600 if self.new and self.fault != "short life" else 90
        self.arrows = {k: a for k, a in self.arrows.items() if a["age"] <= end or self.fault == "for ever"}

    def loose(self, n, carrier="-", low=0.0, age=0.0):
        for _ in range(n):
            self.loosed += 1
            self.arrows[f"arrow{self.loosed}"] = dict(age=age, at=(self.loosed, 0.0, low), by=carrier)
            most = {"two hundred": 200, "too few": 199, "fifteen": 15}.get(self.fault, self.loosed) if self.new else 15
            while len(self.arrows) > most:
                self.arrows.pop(next(iter(self.arrows)))
        self.give(int(c.ARROW, 16), -n)

    def place(self, *_, **__): self.foe, self.state["target"] = "ff000001", "ff000001"
    def ready_up(self): pass
    def step(self, *_): pass
    def shot(self, _): self.loose(1, "BP_Necromancer_C_1")
    def look(self): return "dead=true"

    # the guild
    def sums(self): return (250, 5000) if self.new and self.fault != "old sums" else (50, 1000)

    def write(self, stage):
        first, last = self.sums()
        if self.fault != "old words" or not self.new:
            named = {20: first, 25: first, 110: last, 115: last}[stage]
        else:
            named = {20: 50, 25: 50, 110: 1000, 115: 1000}[stage]
        if stage > self.stage:
            self.stage = stage
            text = f"Мне придётся сдать краденого добра как минимум на {named} золотых, запись {stage}."
            text = "LOC_LE_TGStolenGoods_STAGE_LOG0 " + str(named) + " and more words here" if self.fault == "no words" else text
            self.page["TG"] = text
            if stage != 20:                                         # an answer in a talk writes without a window, run guild232202
                self.entries.append(text)

    def counted(self):
        first, last = self.sums()
        if "tg02" in self.quests and self.stage == 20 and self.sold >= first:
            self.write(25)
        if "tg02" not in self.quests and self.stage == 110 and self.sold >= last:
            self.write(115)

    # a talk as TALK of komp-voices/king.py reads it: the last line stays in the model behind its end, the numbers of the answers are no places in the list
    def speaks(self, *lines):
        at = clock[0]
        self.lines_ = []
        for words, seconds in lines:
            self.lines_.append((words, at, at + seconds))
            at += seconds + .3

    def row(self):
        words, begins, ends = next((x for x in self.lines_ if clock[0] < x[2]), self.lines_[-1])
        answers = "101=Сколько там? / 102=Не сейчас. / 103=Конечно." if self.offers else "102=О Гильдии воров / 106=Особая работа в Гильдии воров / 101=Слухи"
        return f"speaker\tАрманд Кристоф\t{str(begins <= clock[0] < ends).lower()}\t{words}\t{answers}"

    def answered(self, which):
        if self.fault == "deaf" or self.fault == "Armand stands far":
            pass
        elif self.offers and which == "102":
            self.offers = False
            self.speaks(("Жаль.", 2))
        elif which == "106" and self.sold < self.sums()[0]:
            self.speaks(("Тебе нужно набраться опыта, тогда я смогу поручать тебе особые дела.", 9), ("Пополняй сундуки Гильдии, продавая краденое Онгару.", 9))
            self.write(20)
            if self.fault != "silent fence":
                self.brief.append((f"Продано краденых товаров: {self.sold},00 золотых", self.lines_[-1][2], self.lines_[-1][2] + 2.5))
        elif which == "106":
            self.speaks(("Серый Лис попросил меня решить одну проблему.", 5))
            self.offers = True
        return f"answered {which}, line 0"

    # the hero
    def value(self, n):
        value = self.values[n] + sum(w[2] for w in self.works if w[1] == n)
        if n == 8:
            if self.fires_at and not self.god:
                while self.fires_at <= clock[0]:                    # who stands in the fire is set on fire every three seconds
                    self.burns.append((self.fires_at, *((16, 4) if self.new and self.fault != "cold fire" else (8, 2))))
                    self.fires_at += 3
            value -= self.wound + sum(int(rate * min(seconds, max(0, clock[0] - began))) for began, rate, seconds in self.burns)
        return int(value)

    def cast(self, spell):
        rows = SPELLS[spell][0 if self.new else 1]
        if self.fault == "weak" and self.new and spell != "00014F0C":
            rows = SPELLS[spell][1]
        self.works = [w for w in self.works if w[0] != rows[0][0]] + list(rows)
        if spell in HEALS:
            lost = self.values[8] + sum(w[2] for w in self.works if w[1] == 8) - self.value(8)
            self.wound, self.burns = max(0, lost - HEALS[spell][0 if self.new and self.fault != "weak" else 1]), []
        if spell == "0006A8DA":
            self.give(0x026272), self.give(0x02627D) if self.fault != "no bow" else None

    def put(self, base, *_):
        self.stands = base
        if base == c.STONE:
            self.question = self.fault != "dumb stone"
        return "ff0000aa"

    def console(self, line):
        w = line.split()
        if w[0] == "player.additem" and self.fault != "blind":
            self.give(int(w[1], 16), int(w[2]))
        if w[0] == "player.cast" and w[1] not in HEALS:     # no command speaks the spell of a shrine
            self.cast(w[1])
        if line == "setstage NDPilgrim 10":
            self.pilgrim = True
            self.entries.append(LONG)
        if w[0] == "player.dispelallspells":
            self.works = []
        if w[:2] == ["player.setav", "alchemy"]:
            self.values[19] = self.values[18] = int(w[2])
        if w[0] == "player.equipitem" and w[1].upper().endswith("092ABB"):
            self.values[19] += 10
        if w[0] == "player.unequipitem":
            self.values[19] -= 10
        if w[0] == "player.equipitem" and w[1] == "0006EE57":
            self.bench, self.pot, self.picked_ = True, [], None
        if w[0] == "player.removeitem" and int(w[1], 16) != self.key:
            self.things.pop(int(w[1], 16), None)
        if line == "setstage TG01BestThief 90":
            self.quests.add("tg02")
        if line == "stopquest TG02Taxes":
            self.quests.discard("tg02")
        if line == "setstage TGStolenGoods 110":
            self.write(110)
        if w[0] == "ModAmountSoldStolen":
            self.sold += int(w[1])
            self.counted()
        if line == "coc RockmilkCave":
            self.world = "RockmilkCave"
        if line == "coc KvatchMainPlaza" and self.fault != "no Kvatch":
            self.world = "KvatchPlaza"
        if line == "tgm":
            self.god = not self.god
        if w[:2] == ["player.forceav", "health"]:
            self.values[8], self.wound, self.burns = 329, 0, []
        if line == "player.resethealth":
            self.wound, self.burns = 0, []
        if w[:2] == ["player.modav", "health"]:
            self.wound -= int(w[2])
        if line == c.GUILD_DONE:
            self.entries += [LONG] * 9
            if self.fault != "no robe":
                self.give(0x64FDF), self.give(0x64FE0)
            if (self.fault != "no key") if self.new else (self.fault == "key in 0.4.6"):
                self.give(self.key, 2 if self.fault == "two keys" else 1)
        if w[0] == "player.removeitem" and int(w[1], 16) == self.key:
            self.things[self.key] = 1 if self.fault == "comes again" else 0
        if w[0] == "player.moveto":
            if w[1] == c.number(c.DOOR):
                self.at = list(DOOR_AT)
            elif self.fault != "no quest":
                self.entries.append(c.SPIRE_30["ru"] + " мне попался пыльный фолиант, стоит прочесть его.")
        if w[0] == "player.positionworld" and self.fault != "slope":
            self.at = [float(w[1]) * UNREAL, -float(w[2]) * UNREAL, float(w[3]) * UNREAL]
            self.stands = next((a for a in c.ALTARS.values() if float(w[1]) == a[0] + 112 and float(w[2]) == a[1]), "")

    def press(self, action, _=2):
        if action.endswith("Activate") and self.foe == "Armand":
            self.talking, self.foe = True, ""
            self.speaks(("А, наш новичок, карманник.", 2.5))
        blessing = next((s for s, a in c.ALTARS.items() if a == self.stands), None)
        if action.endswith("Activate") and blessing and self.pilgrim and not self.entries:
            self.cast(blessing)
        if action.endswith("Activate") and self.world == "plant" and self.fault != "it stays in the ground":
            self.picked = True
            self.give(0x04F7F)
        if action.endswith("Activate") and self.foe == "arrow":
            self.pass_time()
            name = next((k for k in self.arrows if k == self.wanted), None)
            if name and self.fault != "stuck":
                self.arrows.pop(name)
                self.give(int(c.ARROW, 16))
        if action.endswith("Activate") and self.door and not self.entries:
            if self.things.get(self.key) or self.fault == "open door":
                self.brief.append(("Дверь открыта. Использован: Ключ от Шпиля Фросткрег.", clock[0], clock[0] + 3))
                self.world = "L_PersistentDungeon"
            else:
                self.brief.append(("Этот замок невозможно взломать. Вам нужен ключ.", clock[0], clock[0] + 3))

    def bag(self):
        rows = []
        for at, (_, form, record, new, old) in enumerate(c.GOODS):
            if self.things.get(int(form, 16)):
                price = (new if self.new and self.fault != "old prices" else old) or 1
                rows.append(f"{at}|{int(record in self.worn)}|1|{price}|0|{c.THINGS[record][0]}")
        if self.things.get(self.key) and self.fault != "no name":
            rows.append("90|0|1|0|0|Ключ от Шпиля Фросткрег")
        return "\n".join(rows)

    def ask(self, body, arg=""):
        import komp_brew201 as brew
        if body == brew.REPAIR:
            self.repair = False
            return "repair closed"
        if body == brew.OPEN_BAG:
            if getattr(self, "repair", False):
                return "blocked"
            self.menu = "bag"
            return "asked"
        if body == brew.BAG:
            return str(int(self.menu == "bag" and getattr(self, "bottle", None) == arg))
        if "VAlchemyMenuViewModel" in body or body in (c.WISHES, c.LINES, c.STEP_TO, c.FILTERS):
            return self.alchemy(body, arg)
        if body == c.HELD:
            if getattr(self, "repair", False):
                return "true"
            return "true" if self.window() and self.fault != "a window without a hold" or self.menu else "false"
        if body == c.STANDS:
            return "stands" if self.window() and self.up() else "no window"
        if body == c.run.TURN:
            self.tab = arg
            return "turned"
        if body == c.run.POPUP:
            if not self.window():
                return "no window"
            self.entries.pop(0)
            self.next = clock[0] + 1.2
            return "closed"
        if body == c.MESSAGE:
            if not self.question or arg != "1":
                return "no message"
            self.question = False
            self.cast("0006A8DA")
            return "answered: Камень вздрагивает"
        if body == c.LOOK:
            self.yaw = int(arg.split()[1])
        if body == c.SHRINE_TARGET:
            return self.stands[3] if self.stands and self.fault != "wrong target" else "Деревянная дверь"
        if body == c.SEEN:
            self.door = self.fault != "no door" and self.at[0] == DOOR_AT[0] and self.yaw == 90
            return f"door|Дверь|{INSIDE}" if self.door else "nothing"
        if body == c.PLACE:
            return f"Hero /Game/Maps/World/{self.world}|" + " ".join(f"{v:.0f}" for v in self.at)
        if body == c.run.WHERE:
            return " ".join(f"{v:.0f}" for v in self.at) + " 200"
        if body == "open":
            self.menu, self.tab = arg, "3"
        if body == c.run.STATE:
            return "tab=3 page=0 zoom=1 least=1" if self.menu else "tab=- page=1"
        if body == c.run.CLOSE:
            self.menu = None
        if body == c.run.MOVE:
            spot = next((m for m, p in c.LISTEN.items() if f"{p[0] * UNREAL:.0f}" == arg.split()[0]), None)
            if spot:
                self.metres = 88.0 if self.fault == "under the ground" and spot == 10 else float(spot)
                return "true"
        if body == c.run.MOVE and self.world == "RockmilkCave":
            self.fires_at = clock[0] if not self.fires_at else None if self.fault != "burns on" else clock[0]
            return "true"
        if body == c.run.MOVE:
            if self.stands in c.ALTARS.values():
                self.at = [float(v) for v in arg.split()[:3]]
                if self.fault == "above shrine":
                    self.at[2] += 300
                return "true"
            if arg.startswith("93566") and self.fault != "no quest":
                self.entries.append(c.SPIRE_20["ru"] + ". Стоит пройти внутрь этой любопытной башни.")
            self.at = list(DOOR_AT)
            return "true"
        if body == c.MARKERS:
            return "" if self.fault == "no map" else "1|2|Бравил\n1|2|Чейдинхол\n0|5|Руины"
        if body == c.BAG:
            return self.bag()
        if body == c.CLICK:
            record = c.GOODS[int(arg)][2]
            self.worn.add(record)
            if record == "LowerRobe01":
                if self.fault != "two torsos":
                    self.worn.discard("IronCuirass")
                if self.fault == "no robe over":
                    self.worn.discard("IronGreaves")
                if self.fault == "missing torso":
                    self.things.pop(0x1C6D1)
            if record.startswith("SKL") and self.fault != "dumb book":
                self.values[20] += 1
        if body == c.PACE:
            self.pass_time()
            self.pace = float(arg)
        if body == c.SHOOT:
            self.pass_time()
            n, hold, pause, pitch = arg.split()
            each = (float(hold) + float(pause)) * self.pace         # seconds of the world for one arrow. The stand sleeps while they fly, so the later ones are born in its future
            for i in range(int(n) if each >= 2.5 else 0):
                self.loose(1, low=0.0 if float(pitch) < -30 else 90.0, age=-(i + 1) * each)
        if body == c.SHOTS:
            return "over"
        if body == c.LYING:
            self.pass_time()
            return "\n".join(["string|0.0|0 0 0|BP_OblivionPlayerCharacter_C_1", *(f"{k}|{a['age']:.1f}|{a['at'][0]:.0f} {a['at'][1]:.0f} {a['at'][2]:.0f}|{a['by']}" for k, a in self.arrows.items())])
        if body == c.TO_ARROW:
            self.foe, self.wanted = "arrow", arg
            return "true"
        if body == c.CLOSE_TALK and self.talking:
            assert clock[0] >= self.lines_[-1][2], "closed in the middle of a line, bug 274"
            self.talking = self.offers              # with a question open the talk does not end, and no window comes
        if body == c.run.BEFORE:
            self.foe = arg
            return "BP_ArmandChristophe_C_1 true"
        if body == king.TALK:
            return self.row() if self.lines_ else "none"
        if body == king.ANSWER:
            return self.answered(arg)
        if body == c.BOOK:
            return "\n".join(f"{k}|{v}" for k, v in self.page.items() if self.tab == "4") if self.menu else "no journal"      # behind another page the list is empty
        if body == c.ARMAND_AT:
            return "140.0" if self.fault == "Armand stands far" else "60.0"
        if body == c.CHIME:
            word = "true 4.0" if self.new and self.fault != "no archive" else "false 1.0"
            return "" if self.fault == "no plant" else "\n".join(f"{word} {x:.0f} {y:.0f} {z:.0f}" for x, y, z in (c.PLANT, (0, 0, 0)))
        if body == c.FROM:
            self.metres, self.world = float(arg.split()[3]), "plant"
        if body == c.AWAY_FROM:
            return str(self.metres)
        if body == c.BONES:
            return "" if self.fault == "no bones" else "1 2 3|PHYS|1.00|true|14.7 13.9 14.2 40.0"
        if "GetIntModifiedActorValue(tonumber(arg))" in body:
            return str(self.value(int(arg)))
        return "asked"


class Memory:
    """The forms of the game: a pointer is the number itself, moved up."""
    def __init__(self, game): self.game = game
    def form(self, number): return number << 16
    def holds(self, _): return list(self.game.things.items())

    def rows(self, number):
        if number == 0x0689B2:
            return [(b"FIDG", 16, 4, 8) if self.game.new and self.game.fault != "cold fire" else (b"FIDG", 8, 2, 8)]
        new = self.game.new and self.game.fault not in ("weak", "short spells")
        rows = [(b"FOAT", p, s, n) for _, n, p, s in SPELLS[f"{number:08X}"][0 if new else 1]]
        return [*rows, (b"REHE", 500 if new else 200, 0, 8)] if f"{number:08X}" in HEALS else rows

    def read(self, at, size):
        if at >> 40 == 0x5E:                                    # one effect of a spell: letters, strength, area, seconds, range, value
            code, power, seconds, value = self.rows((at >> 12) & 0xFFFFFF)[(at >> 4) & 0xFF]
            return struct.pack("<4s4Ii", code, power, 0, seconds, 2, value)
        if at >> 16 not in STYLES:
            raise OSError(hex(at))
        return cstd(*STYLES[at >> 16][self.game.new and self.game.fault != "old styles"])[:size]

    def u64(self, at):
        number, off = at >> 16, at & 0xffff
        if (f"{number:08X}" in SPELLS or number == 0x0689B2) and off >= 0x50:
            i, last = (off - 0x50) // 16, len(self.rows(number)) - 1
            return 0x5E << 40 | number << 12 | i << 4 if off % 16 == 0 else (number << 16) + 0x60 + 16 * i if i < last else 0
        return next((style << 16 for person, offset, style in c.FIGHTERS.values() if at == (person << 16) + offset), 0)


def play(start, version, fault="", language="ru"):
    shutil.rmtree(TEMP, ignore_errors=True)
    data = TEMP / "game/OblivionRemastered/Content/Dev/ObvData/Data"
    for folder in (TEMP / "run", TEMP / "saved", data):
        folder.mkdir(parents=True)
    c.WORK, c.SAVED, c.turn.GAME = TEMP, TEMP / "saved", TEMP / "game"
    (data / "Oblivion.esm").write_bytes(b"")
    if version != "0.4.6" and fault != "no plugin":
        (data / c.STYLE_MOD).write_bytes(b"")
    said.clear()
    game, stand = Game(version, fault), object.__new__(c.Stand)
    stand.g, stand.scene, stand.open_action, stand.bad, stand.see, stand.since = game, game, "open", [], [], 0
    stand.forms, stand.version, stand.language, stand.before, stand.notices, stand.pilgrim = Memory(game), version, language, version == "0.4.6", [], 0
    numbers = dict(iNumberActorsInCombatPlayer=80, fArrowAgeMax=600 if version != "0.4.6" else 90, iArrowMaxRefCount=200 if version != "0.4.6" else 15)
    stand.setting = lambda name: [50 if fault == "setting" else numbers[name]]
    stand.herbs = lambda: HERBS
    log = TEMP / "UE4SS.log"
    log.write_text("[1] [KrinikOblivionTweaks] Arrows lie: ground and walls 90 s, now 600 s · bodies 90 s, now 600 s\n" if version != "0.4.6" and fault != "no module" else "", "utf8")
    c.run.LOG = log
    if start == "chimekept":            # it asks for the loudness of the first time, the fault comes with the new start
        game.fault = ""
        stand.chime()
        game.fault, game.picked, game.metres = fault, False, 10.0
        said.clear()
    if start in ("keykept", "keyold"):
        game.things[game.key] = 0 if fault == "no key" else 1
    stand.god(True)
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
    ("old", "0.4.6", "slope", ("V3 Chorrol", "V3 Bruma", "V3 Cheydinhal")),
    ("old", "0.4.6", "no map", ("the map has markers",)),
    ("old", "0.4.6", "no save", ("archmage_lake", "archmage")),
    ("old", "0.4.7", "", ("broke off",)),
    ("key", "0.4.7", "", ()),
    ("key", "0.4.7", "no key", ("T2 the archmage has the key", "T2 and only one", "T2 the name", "T3 the door", "T4 one key")),
    ("key", "0.4.7", "two keys", ("T2 the archmage has the key", "T2 and only one", "T4 one key")),
    ("key", "0.4.7", "no name", ("T2 the name",)),
    ("key", "0.4.7", "no quest", ("stage 20", "stage 30")),
    ("key", "0.4.7", "open door", ("T1 the door is shut", "T3")),
    ("keykept", "0.4.7", "", ()),
    ("keykept", "0.4.7", "comes again", ("does not come again",)),
    ("keykept", "0.4.7", "no key", ("one key after a new start", "still one")),
    ("keyold", "0.4.7", "", ()),
    ("keyold", "0.4.7", "no key", ("has the key after the load", "and only one", "the door opens")),
    ("rules", "0.4.6", "", ()),
    ("rules", "0.4.7", "", ()),
    ("rules", "0.4.7", "weak", ("R1", "R2 Akatosh", "R2 Arkay", "R3")),
    ("rules", "0.4.7", "short spells", ("how long", "R1 how much the engine heals")),
    ("rules", "0.4.7", "no bow", ("both there",)),
    ("rules", "0.4.7", "dumb stone", ("R3 the standing stone",)),
    ("rules", "0.4.7", "old prices", ("R4 MiddleShirt04", "R5 Book2", "R5 Book4")),
    ("rules", "0.4.7", "no robe over", ("only the cuirass comes off",)),
    ("rules", "0.4.7", "wrong target", ("R shrine target", "R1", "R2 Akatosh", "R2 Arkay")),
    ("rules", "0.4.7", "above shrine", ("R1", "R2 Akatosh", "R2 Arkay")),
    ("rules", "0.4.7", "two torsos", ("only the cuirass comes off",)),
    ("rules", "0.4.7", "missing torso", ("only the cuirass comes off",)),
    ("rules", "0.4.7", "dumb book", ("still teaches",)),
    ("rules", "0.4.7", "cold fire", ("R6",)),
    ("rules", "0.4.7", "old styles", ("R7 a wolf", "R7 a goblin", "R7 a skeleton", "R7 a bandit with a bow")),
    ("rules", "0.4.7", "no plugin", ("R7 the plugin", "R7 a wolf", "R7 a goblin", "R7 a skeleton", "R7 a bandit with a bow")),
    ("rules", "0.4.7", "setting", ("iNumber",)),
    ("guild", "0.4.6", "", ()),
    ("guild", "0.4.7", "", ()),
    ("guild", "0.4.7", "old sums", ("R8", "R9")),
    ("guild", "0.4.7", "old words", ("stage 20", "stage 25", "stage 110", "stage 115")),
    ("guild", "0.4.7", "no words", ("its language",)),
    ("guild", "0.4.7", "silent fence", ("how much was sold",)),
    ("guild", "0.4.7", "a window without a hold", ()),
    ("guild", "0.4.7", "a window behind the look", ()),
    ("guild", "0.4.7", "deaf", ("Armand says", "stage 20", "«not yet» at 249", "how much was sold", "stage 25", "no «not yet» at 250")),
    ("guild", "0.4.7", "Armand stands far", ("the stand: Armand", "Armand says", "stage 20", "«not yet» at 249", "how much was sold", "stage 25", "no «not yet» at 250")),
    ("fire", "0.4.6", "", ()),
    ("fire", "0.4.7", "", ()),
    ("fire", "0.4.7", "cold fire", ("R6 the fire",)),
    ("fire", "0.4.7", "burns on", ("R6 the fire", "stops burning")),
    ("fire", "0.4.7", "no Kvatch", ("left the cave for Kvatch",)),
    ("arrows", "0.4.6", "", ()),
    ("arrows", "0.4.7", "", ()),
    ("arrows", "0.4.7", "obeys", ()),
    ("arrows", "0.4.7", "no module", ("A1 the module",)),
    ("arrows", "0.4.7", "short life", ("A2 at 100 s", "A3 the arrows", "A5", "A2 at 500")),
    ("arrows", "0.4.7", "for ever", ("gone after 620",)),
    ("arrows", "0.4.7", "stuck", ("A5",)),
    ("manyarrows", "0.4.6", "", ()),
    ("manyarrows", "0.4.7", "", ()),
    ("manyarrows", "0.4.7", "two hundred", ()),
    ("manyarrows", "0.4.7", "too few", ("A4 stress",)),
    ("manyarrows", "0.4.7", "fifteen", ("A4 twenty", "A4 stress", "A6")),
    ("chime", "0.4.6", "", ()),
    ("chime", "0.4.7", "", ()),
    ("chime", "0.4.7", "no archive", ("N1",)),
    ("chime", "0.4.7", "short reach", ("N2 at 40 m",)),
    ("chime", "0.4.7", "ghost chime", ("N3",)),
    ("chime", "0.4.7", "it stays in the ground", ("N3",)),
    ("chime", "0.4.7", "under the ground", ("the hero stands 10 m", "hears the chime at 10 m", "N2 at 40 m")),
    ("chimekept", "0.4.7", "", ()),
    ("chimekept", "0.4.7", "two chimes", ("one chime and not two",)),
    ("chimekept", "0.4.7", "no archive", ("N4 the reach",)),
    ("m7", "0.4.7", "", ()),
    ("m7", "0.4.7", "repair covers bag", ()),
    ("m7", "0.4.7", "ignored Create", ("M7",)),
    ("m7", "0.4.7", "missing bottle", ("M7 new potion",)),
    ("flowers", "0.4.6", "", ()),
    ("flowers", "0.4.7", "", ()),
    ("flowers", "0.4.7", "no archive", ("M1", "M2", "M3", "M5", "M6", "M7")),
    ("flowers", "0.4.7", "a novice is a master", ("M1", "M2 Alchemy 98", "M5", "M6", "M7")),
    ("flowers", "0.4.7", "ring not asked", ("M3",)),
    ("flowers", "0.4.7", "a flower stays behind", ("the lines show it",)),
    ("flowers", "0.4.7", "Esc shuts the page", ("M9 Esc",)),
    ("bones", "0.4.7", "", ()),
    ("bones", "0.4.7", "no bones", ("D1", "D2")),
]

def lua():
    """Every piece of Lua goes through the parser of the real one. In run rules150618 six pieces had a line break inside of quotes, and no double hears that."""
    bad = 0
    for name, text in vars(c).items():
        if isinstance(text, str) and name.isupper() and re.search(r"\breturn\b", text):
            done = REAL.run(["luac", "-p", "-"], input=("local valid,controller,actions,engineCommand\nlocal f=function(arg)\n" + text + "\nend").encode(), capture_output=True)
            bad += done.returncode != 0
            if done.returncode:
                print("WRONG Lua of", name, done.stderr.decode("utf8", "replace").strip()[:200])
    # a method asked of a field or of an element without valid() before it: an empty object ends the game, pcall does not hear it, run rules151644
    for name, text in vars(c).items():
        if isinstance(text, str) and name.isupper():
            for thing in re.findall(r"([\w.]+\.\w+):(?:GetFName|GetFullName|GetClass|K2_GetActorLocation|GetParent|GetListView)\(", text):
                if f"valid({thing})" not in text:
                    bad += 1
                    print("WRONG Lua of", name, "asks", thing, "without valid()")
    # an answer in a talk: the game wants its place in the list and not its number, run guild202439 asked nobody anything. The real Lua over a menu of three answers
    menu = """
     local rows={102,106,101} local sent local vm={Responses={ForEach=function(_,f) for i,n in ipairs(rows) do f(i,{get=function() return {ResponseID=n} end}) end end}}
     function vm:RegisterSendClickedResponse(n) sent=n end
     function FindFirstOf() return vm end function valid(x) return x~=nil end
     local ask=function(arg) sent=nil %s end
     for _,x in ipairs({{"102",0},{"106",1},{"101",2},{"7",nil}}) do ask(x[1]) assert(sent==x[2],x[1].." sends "..tostring(sent)) end""" % king.ANSWER
    done = REAL.run(["lua", "-"], input=menu.encode(), capture_output=True)
    if done.returncode:
        bad += 1
        print("WRONG answer in a talk:", done.stderr.decode("utf8", "replace").strip()[:300])
    twice = {n for n in vars(c.Stand) if n in dir(c.run.Run) and not n.startswith("__")} - {"check", "save"}
    if twice:                                   # a start or a helper that hides one of komp-mods045/run.py
        bad += 1
        print("WRONG names that komp-mods045/run.py has as well:", twice)
    print("ok    the Lua of the stand is read by the parser" if not bad else f"{bad} pieces are broken")
    return bad


if __name__ == "__main__":
    only, wrong = [x for x in sys.argv[1:] if x != "-v"], 0
    for start, version, fault, words in EXPECTED:
        if only and start not in only:
            continue
        stand = play(start, version, fault)
        good = all(any(w in b for b in stand.bad) for w in words) and all(any(w in b for w in words) for b in stand.bad)
        wrong += not good
        print("ok   " if good else "WRONG", start, version, fault or "sound", "->", json.dumps(stand.bad, ensure_ascii=False))
        if not good or "-v" in sys.argv:
            print("\n".join("      " + x for x in said))
    shutil.rmtree(TEMP, ignore_errors=True)
    raise SystemExit(wrong + lua())
