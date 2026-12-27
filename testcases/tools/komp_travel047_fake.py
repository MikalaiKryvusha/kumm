"""komp_travel047.py without the game: its eight starts against a double that answers like the game, then against doubles with one fault each, which have to be caught.

  python -B -X utf8 testcases/tools/komp_travel047_fake.py        both editions, a few seconds

The double knows the rules as they were read from the plugins. It proves the stand and nothing about the game: what a box, a talk or the map really answers stays open until the first run.
"""
import contextlib
import io
import math
import re
import struct
import subprocess
import sys
import time

import komp_travel047 as T
import run as R
sys.path.insert(0, str(T.HERE / "komp-voices"))
import king  # noqa: E402

COACHES = {"Cheydinhal": (112502, 92067), "Imperial City": (17037, 64537), "Skingrad": (-73370, 3890), "Kvatch": (-146938, -27357), "Anvil": (-191165, -25587), "Bravil": (65757, -28266),
           "Leyawiin": (83603, -138690), "Bruma": (30488, 149134), "Chorrol": (-64548, 88345), "Frostcrag Spire": (65042, 146880), "Battlehorn Castle": (-89584, 100213)}
WAYS = {"Frostcrag Spire": "Bruma", "Battlehorn Castle": "Chorrol"}
PLACES = {"North Country Stables": (-64237, 88546), "Chorrol South Gate": (-64641, 92031), "Bravil": (66239, -31943), "Wildeye Stables": (30554, 148711), "Black Waterside Stables": (112352, 92083),
          "Imperial City Market District": (33597, 72011)}
BEHIND = {"Chorrol South Gate": "ChorrolWorld", "Bravil": "BravilWorld", "Imperial City Market District": "ICMarketDistrict"}      # markers of towns stand in worlds of their own


class Game:
    """The world, the menus and the remote in one."""
    pid = 1

    def __init__(self, language, fault="", visited=(), kept=()):
        self.language, self.fault, self.words, self.state = language, fault, T.SAYS[language], {}
        self.place, self.hall, self.purse, self.time = (0.0, 0.0), None, 0, 12.0
        self.opened, self.visited, self.world, self.before = set(kept), set(visited), "Tamriel", None
        self.stages, self.rank, self.menu, self.window, self.talking, self.line, self.told = {}, 5, False, None, None, "", ""

    # -- what the stand asks for outside of the remote
    def form(self, number):
        return number

    def holds(self, form):
        return [(T.GOLD, self.purse)] if self.purse else []

    def read(self, at, size):
        return struct.pack("<24f", *([0.0] * 11 + [self.time] + [0.0] * 12))

    # -- the remote
    def no_idle_camera(self):
        pass

    def ready(self):
        assert not self.window

    def keep(self, **values):
        self.state.update(values)

    def still(self, label, width=0):
        pass

    def first_person(self):
        pass

    def press(self, action, frames=0):
        assert not self.window, "a box holds the world"
        if "Activate" in action and getattr(self, "plaque", False):
            self.plaque = False
            self.told = {"ru": "Вы пока не можете отплыть в Сумеречную пещеру.", "en": "You can't sail to Dunbarrow Cove yet."}[self.language]
            return
        self.line = "..."
        if "Activate" in action and self.before and self.fault != "the gates are shut":
            _, _, self.world, place = self.before
            self.place, self.before = place[:2], None
            self.visit()

    def speaker(self):
        groom = "Товас" if self.language == "ru" else "Tovas"
        return {T.COACHMAN: self.words["name"], T.GUIDE: self.words["guide"], T.GROOM: groom}.get(self.talking, "?")

    def screen(self, label, words=""):
        if "_aim_" in label:
            if self.fault == "bad aim" or self.fault == "retry aim" and label.endswith("_0"):
                return ["hud | someone else"]
            return ["hud | " + self.speaker()]
        if label == "V9_plaque" and self.fault == "wrong plaque":
            return []
        rows = ["hud | " + x for x in (self.told, self.words["sail"]) if x]
        return [r for r in rows if not words or words.lower() in r.lower()]

    def near(self, places):
        return min(places, key=lambda n: math.dist(places[n], self.place))

    def visit(self):
        for name, at in PLACES.items():
            if math.dist(at, self.place) < 1500 and self.fault != "no visit opens a town" and BEHIND.get(name, "Tamriel") == self.world and not (self.world != "Tamriel" and self.fault == "a town stays closed inside"):
                self.opened.add(name)

    def console(self, line):
        word = line.split()
        if "positionworld" in line:
            self.place, self.hall, self.world = (float(word[1]), float(word[2])), None, word[-1]
            self.visit()
        elif any(door in line for _, door, _, _ in T.INSIDE):
            assert "moveto" in line, "a door is opened by the hero, the console ends the game: " + line
            self.before = next(x for x in T.INSIDE if x[1] in line)
        elif line.startswith("coc"):
            self.hall, self.place = "Anvil", (0.0, 0.0)
        elif "gamehour" in line:
            self.time = float(word[-1])
        elif "additem" in line:
            self.purse += int(word[-1])
        elif "removeitem" in line:
            self.purse = max(0, self.purse - int(word[-1]))
        elif "setstage" in line:
            self.stages[word[1]] = max(int(word[2]), self.stages.get(word[1], 0))
        elif "setfactionrank" in line:
            self.rank = int(word[-1])
        elif "timescale" not in line and line != "tgm":
            raise AssertionError("the double does not know " + line)

    def label(self, town, fare):
        return self.words["price"].format(T.TOWNS[town] if self.language == "ru" else town, fare + (10 if self.fault == "another price" and town == "Imperial City" else 0))

    def boxes(self, town, page):
        way = {to: v for to, v in T.FARES[town].items() if to not in T.BY_QUEST or self.fault == "the spire for everybody" or
               to == "Frostcrag Spire" and self.stages.get("MG18KingofWorms") == 100 and self.stages.get("DLCFrostcragSpire", 0) >= 20 or
               to == "Battlehorn Castle" and self.stages.get("DLCBattlehornCastle", 0) >= 30}
        names = list(way)
        cut = names.index("Imperial City") + 1 if "Imperial City" in names else 5
        part = names[:cut] if page == 0 else names[cut:]
        return ([] if page == 0 else [None]) + part, page

    def show(self, town, page):
        rows, _ = self.boxes(town, page)
        texts = [self.words["previous"] if x is None else self.label(x, T.FARES[town][x][0]) for x in rows]
        self.window = dict(town=town, page=page, rows=rows, texts=[self.words["question"], *texts, *([self.words["next"]] if page == 0 else []), self.words["cancel"]])

    def button(self, number):
        box, self.window = self.window, None
        text = box["texts"][number + 1]
        if box.get("hall"):
            return self.teleport(text)
        if text == self.words["cancel"]:
            return
        if text == self.words["next"]:
            return self.show(box["town"], 1)
        if text == self.words["previous"]:
            return self.show(box["town"], 0)
        to = box["rows"][number]
        fare, hours = T.FARES[box["town"]][to]
        if self.purse < fare:
            self.told = {"ru": "У вас недостаточно золота.", "en": "You don't have enough gold."}[self.language]
            return
        self.purse -= fare
        self.time += 0 if self.fault == "the hour stands" else hours
        self.place = T.ENDS[to]

    def teleport(self, text):
        assert text in ("Бравил", "Bravil"), text
        if self.stages.get("MG03Illusion") != 100:
            self.told = {"ru": "Связь с отделением гильдии в Бравиле ещё не установлена. Получите рекомендацию главы отделения.", "en": "You're not attuned to Bravil's guild hall yet."}[self.language]
            return
        self.purse, self.place = self.purse - 200, (5000.0, 5000.0)

    def asked(self):
        """The hero wants to travel. What the person says, and what the game does behind his last word."""
        if self.talking == T.GUIDE:
            if self.rank < 0:
                self.line = {"ru": "Нашими услугами могут пользоваться только члены гильдии.", "en": "You need to be a member of the guild in order to use our services."}[self.language]
            elif self.stages.get("MG04Restore") != 100:
                self.line = {"ru": "Прошу прощения, но для телепортации нужна рекомендация главы здешнего отделения гильдии.", "en": "I'm not allowed to teleport you until you get a recommendation."}[self.language]
            else:
                question = self.words["teleport"] + "."
                self.line, self.window = "?", dict(hall=1, texts=[question, *("Анвил Бравил Брума Чейдинхол Коррол Город".split() if self.language == "ru" else "Anvil Bravil Bruma C C I".split()), self.words["next"],
                                                                  self.words["cancel"]])
            return
        town = self.near(COACHES)
        self.line = "?"
        if town in WAYS:
            if self.purse < 50 and self.fault != "free ride":
                self.told = self.words["poor"]
            else:
                self.purse, self.place = self.purse - (100 if self.fault == "double debit" else 50), T.ENDS[WAYS[town]]
        else:
            self.show(town, 0)

    def rows(self):
        names = {}
        for name in T.MARKS:
            shown = T.local(name, self.language)
            names[shown] = names.get(shown, False) or name in self.opened or self.fault == "every town is open"
        rows = [f"{n}|3|{str(o).lower()}|addr{i}" for i, (n, o) in enumerate(names.items())]
        if self.stages.get("MQ04"):
            rows.append(("Храм Повелителя Облаков" if self.language == "ru" else "Cloud Ruler Temple") + "|9|false|temple")
        return rows

    def ask(self, body, arg=""):
        if body == T.LEVEL:
            return f"BP_Hero_C /Game/Maps/World/L_{self.world}.L_{self.world}:PersistentLevel.Hero"
        if body == T.WHERE:
            if getattr(self, "plaque", False):
                return "-274008 49180 -181 300" if self.fault == "underwater" else "-274008 49180 194 300"
            x, y = T.unreal(self.place)
            return f"{x:.0f} {y:.0f} 0 300"
        if body == R.STATE:
            return f"tab={'3' if self.menu else '-'} page=1"
        if body == "OPEN":
            self.menu = True
        elif body == R.CLOSE:
            self.menu = False
        elif body == T.POPUP:
            return "no window"
        elif body == T.ICONS:
            assert self.menu, "the map is closed"
            return "\n".join(self.rows())
        elif body == T.CLICK:
            assert self.menu, "the map is closed"
            name, _, may, _ = next(r.split("|") for r in self.rows() if r.endswith("|" + arg))
            if may == "true":
                english = next(k for k in T.MARKS if T.local(k, self.language) == name)
                self.window = dict(travel=PLACES[english], texts=["?", "yes", "no"])
        elif body == T.BOX:
            return "\n".join(self.window["texts"]) if self.window else "no box"
        elif body == T.BUTTON:
            if "travel" in self.window:
                self.place, self.window, self.menu = self.window["travel"], None, False
            else:
                self.button(int(arg))
        elif body == R.BEFORE:
            if arg == T.GROOM and (self.fault == "missing groom" or self.fault == "inside groom" and not self.hall):
                return "nobody"
            self.talking = arg
            return arg + " true"
        elif body == T.DIALOGUES:
            return "model [] 0"
        elif body == T.APPROACH:
            self.plaque = True
            return "true"
        elif body == T.SAIL_AIM:
            return "272"
        elif body == king.TALK:
            name = self.speaker()
            if self.fault == "empty speaker":
                return "speaker\t\tfalse\t\t"
            line, self.line = self.line, ""
            wants = self.words["travel"] if self.talking != T.GROOM or self.fault == "the groom sells journeys" else "..."
            return f"speaker\t{name}\t{str(bool(line)).lower()}\t{line}\t7={wants} / 8=Bye"
        elif body == king.ANSWER:
            assert arg == "7"
            self.asked()
            return "answered 7, line 0"
        elif body != T.LEAVE and "SetIgnoreLookInput" not in body and "FormIDInstance" not in body and "IsFreezing" not in body:
            raise AssertionError("the double does not know: " + body[:80])
        return "false"


def stand(game):
    """A Travel over the double, made without the set-up of the real one."""
    run = T.Travel.__new__(T.Travel)
    run.g, run.open_action, run.bad, run.see, run.language, run.words, run.forms, run.hour_at = game, "OPEN", [], [], game.language, game.words, game, None
    run.scene = type("Scene", (), {"send": lambda *a: "OK"})()
    run.form = lambda what: "28%06X" % what[1]
    run.save = lambda: run.check("the hero is saved", True)
    return run


def play(start, language, fault="", **world):
    game = Game(language, fault, **world)
    run, said = stand(game), io.StringIO()
    with contextlib.redirect_stdout(said):
        run.case(start, getattr(run, start))
    return run.bad, said.getvalue()


def check_boat_film():
    """Only capture the loaded dock, including the prompt, activation and refusal."""
    from pathlib import Path
    from types import SimpleNamespace
    from unittest.mock import patch

    for language in ("ru", "en"):
        for fault in ("", "underwater", "wrong plaque", "encoder"):
            game = Game(language, fault)
            game.run = Path("west")
            events = []

            @contextlib.contextmanager
            def record(pid, target):
                assert (pid, target) == (game.pid, game.run / "boat.mp4")
                events.append("start")
                try:
                    yield
                finally:
                    events.append("end")
                    if fault == "encoder":
                        raise OSError("encoder failed")

            screen = game.screen

            def observe(label, words=""):
                if label in ("V9_plaque", "V9_boat"):
                    events.append(label)
                return screen(label, words)

            game.screen = observe
            run = stand(game)
            with patch.dict(T.os.environ, KOMP_RETURN_FILM="1"), \
                    patch.dict(sys.modules, komp_menu_film=SimpleNamespace(Tape=record)), \
                    contextlib.redirect_stdout(io.StringIO()):
                run.case("west", run.west)
            expected = [] if fault == "underwater" else ["start", "V9_plaque", "end"]
            if fault in ("", "encoder"):
                expected.insert(-1, "V9_boat")
            assert events == expected and bool(run.bad) == bool(fault), (language, fault, events, run.bad)
    print("PASS west film scope, unloaded dock, missing prompt and encoder failure")


def main():
    clock = [0.0]
    time.sleep = lambda s: clock.__setitem__(0, clock[0] + s)
    time.monotonic = time.time = lambda: clock.__setitem__(0, clock[0] + .01) or clock[0]
    T.session.running = lambda: True
    check_boat_film()
    both = ("North Country Stables", "Chorrol South Gate", "Imperial City Market District")
    worlds = {"kept": dict(kept=both), "seen": dict(kept=[n for n, _ in T.THREE])}
    for language in ("ru", "en"):
        for start in (*T.STARTS, "seen", "castle", "retry", "contacts"):
            bad, said = play(start, language, **worlds.get(start, {}))
            assert not bad and " PASS " in said, (language, start, bad, said[-1500:])
            print("PASS", language, start, said.count(" PASS "), "checks")
    # fault: (start, what the stand has to call wrong, the world)
    bad, said = play("guides", "ru", "retry aim")
    assert not bad, (bad, said[-800:])
    bad, said = play("middle", "en", "inside groom")
    assert not bad and "CheydinhalBlackWatersideStables" in said, (bad, said[-800:])
    print("PASS retry aim and indoor groom")
    faults = {
        "double debit": ("north", "it costs 50", {}),
        "free ride": ("retry", "V7 refusal", {}),
        "empty speaker": ("guides", "guides", {}),
        "bad aim": ("south", "south", {}),
        "missing groom": ("middle", "V11", {}),
        "wrong plaque": ("west", "west", {}),
        "underwater": ("west", "west", {}),
        "every town is open": ("first", "V1 Bravil is closed", {}),
        "no visit opens a town": ("first", "V2 in Tamriel: the visit has opened", {}),
        "a town stays closed inside": ("first", "V2 behind the gates, ChorrolWorld", {}),
        "a town inside is forgotten": ("kept", "V2 behind the gates, ICMarketDistrict", dict(kept=("North Country Stables",))),
        "a new start closes them": ("kept", "is still open after a new start", {}),
        "an old save has none open": ("seen", "V3 a hero of 0.4.6 keeps", {}),
        "another price": ("middle", "all 8 prices", {}),
        "the hour stands": ("west", "it takes 1.5 h", {}),
        "the groom sells journeys": ("middle", "V11 the groom", {}),
        "the spire for everybody": ("north", "V7 before the guild is done", {}),
    }
    for fault, (start, wanted, world) in faults.items():
        bad, said = play(start, "ru", fault, **world)
        assert any(wanted in b for b in bad), (fault, bad, said[-1500:])
        assert fault not in ("a town stays closed inside", "a town inside is forgotten") or not any("in Tamriel" in b for b in bad), ("the stable is a line of its own", bad)
        print("PASS caught:", fault, "·", next(b for b in bad if wanted in b))
    bad, said = play("first", "ru", "the gates are shut")
    assert not bad and "by the console, the gate did not take him" in said, (bad, said[-1500:])
    print("PASS the gates are shut: the console brings him in, and the line says so")
    # every piece of Lua through the parser of the real one, run rules150618 of komp_common047.py had a line break inside of quotes
    for name, text in vars(T).items():
        if isinstance(text, str) and name.isupper() and "return" in text:
            body = "local valid,controller,actions,FindFirstOf,FindAllOf" + chr(10) + "local f=function(arg)" + chr(10) + text + chr(10) + "end"
            done = subprocess.run(["luac", "-p", "-"], input=body.encode(), capture_output=True)
            assert not done.returncode, (name, done.stderr)
    print("PASS the Lua of the stand is read by the parser")
    # the exit code of a start: 0 green, 1 a red case
    for bad, code in (([], 0), (["V2"], 1)):
        T.session.start, T.session.stop, T.edition = lambda *_: None, lambda *_: None, lambda: "ru"
        T.Travel, kept = (lambda _: type("Run", (), dict(g=Game("ru"), bad=bad, god=lambda *_: None, case=lambda *_: None, west=None))()), T.Travel
        try:
            T.inside("west", "none", "")
        except SystemExit as end:
            assert end.code == code, (bad, end.code)
        else:
            raise AssertionError("no exit code")
        T.Travel = kept
    print("PASS a red start ends with 1, a green one with 0")
    lines = re.findall(r"def (\w+)\(self", (T.HERE / "komp_travel047.py").read_text("utf8"))
    assert len(lines) == len(set(lines)), "a method stands twice"


if __name__ == "__main__":
    main()
