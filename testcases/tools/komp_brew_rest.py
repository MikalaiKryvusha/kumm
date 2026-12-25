"""KrinikOblivionHeroLeveling in the game, what komp_brew_module.py leaves open: cases C3 to C10 of testcases/TC_komp_alchemy.md, four starts on the hidden desktop. [NOT-TESTED]

  komp_brew_rest.py all <lock name> <folder with the plugin>     the four in a row, about 15 minutes. The caller holds the lock, Full is installed, the game is closed
  komp_brew_rest.py old|low|high|back <lock name> <folder>       one of them. high asks for the last old, back for the last high
  komp_brew_rest.py low|high|all <lock name> pack                a pack from 0.5.0 on, which brings the module itself: nothing is put in and nothing taken out, all means low and high
  komp_brew_rest.py inside <step> <run>                          the half behind komp_hidden.py, called by the others

  old    without the module: a brew of today, C8, then own Alchemy 100 and a quicksave, the hero of a player of 0.4.6
  low    with it, the test save: one bottle below 25, three and four herbs, C6 · sixty brews from 50 on, C5 · things that raise Alchemy, put on in the bag, C7
  high   with it, the save of `old`: C4 · the price of every level above 100, C3 · one herb alone, C6 · sixty brews · the other skills, C9 · a quicksave
  back   without it, the save of `high`: the hero loads, his skill and his bottles stand, C10

The module and the plugin with the limit of Alchemy taken off stand in the installation for `low` and `high` alone. Every file is compared afterwards, komp_run.ps1 does it for the saves.
"""
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import time

import komp_alchemy_model as model
import komp_brew_module as module
import komp_brew201 as today
import komp_session as session
import komp_skill_points as skills
import komp_swap as swap
import turn

WORK = module.WORK / "rest"
HERBS = ("00044E5C", "00040CAF", "0006251E", "000CD51C")        # Restore Health is the first effect of each, so a beginner knows it
COUNTS = (260, 290, 320, 350)                                   # a herb is known in the window by its number
SHARE = {1: 5, 2: 10, 3: 20, 4: 40}
NEEDS_MODULE = {"low": True, "high": True, "old": False, "back": False}
# The robe 005FDD of RobesUnlocker is no thing for this case: its enchantment AnAppGatherer is of the kind of a weapon and works on touch, so it does nothing, run low1414.
THINGS = {"a ring of the game, +10": ("oblivion.esm", 0x092ABB), "a hood of the game, +5 by its enchantment and +5 by an ability": ("oblivion.esm", 0x0CA121)}
ROWS = """local m=FindFirstOf("VInventoryMenuViewModel") if not valid(m) then return "no bag" end local r={}
 for _,e in ipairs(m:GetInventory()) do local x=e:get() r[#r+1]=x.InventoryIndex.."|"..(x.bIsEquiped and 1 or 0).."|"..x.Count.."|"..x.Name:ToString() end return table.concat(r,";")"""
CLICK = """local m=FindFirstOf("VInventoryMenuViewModel") if not valid(m) then return "no bag" end m:RegisterSendClickOnItemHandler(tonumber(arg)) return "clicked" """


def spread(skill):
    """Mean and variance of the bottles of one brew by the chain, whole per cent as the module throws them."""
    alive, mean, square = 1.0, 1.0, 1.0
    if skill >= 25:
        for n in range(2, 500):
            alive *= min(1.0, -(-skill // n) / 100)
            mean += alive
            square += alive * (2 * n - 1)
    return mean, square - mean * mean


class Rest(module.Brew):
    def row(self, name="Alchemy"):
        return skills.look(skills.Game(self.g.pid))[1][name]

    def need(self, case):
        r = self.row()
        trained = r["own"] + round(r["script"])
        want = model.price(trained, r["multiplier"])
        return self.check(f"{case} the level behind {trained} has its own price", abs(r["price"] - want) < .02, f"{r['price']:.2f}", "wanted", f"{want:.2f}")

    def window_with(self, n):
        for herb, count in zip(HERBS[:n], COUNTS):
            self.g.console(f"player.removeitem {herb} 999")
            self.g.console(f"player.additem {herb} {count}")
        said = self.open()
        if not said:
            return False
        for place, count in enumerate(COUNTS[:n]):
            self.g.ask(today.PLACE, str(place))
            time.sleep(1)
            rows = {int(k): at for at, k in (x.split() for x in self.g.ask(today.LIST).split(";") if x)}
            if count not in rows:
                return self.check(f"herb {HERBS[place]} is offered", False, rows)
            self.g.ask(today.TAKE, rows[count])
            time.sleep(1)
        return True

    def brews(self, case, herbs, times, name):
        """So many brews of one mixture. Every raise is asked for its price at once and again when the script has had its beat."""
        if not self.check(f"{case} the window takes {herbs} herbs", self.window_with(herbs)):
            return []
        self.g.still(f"{case}_{name}", 2560)
        known, was, earned, raised = len(module.brews()), self.row(), 0.0, 0
        for _ in range(times):
            self.g.ask(today.CREATE, name)                  # one in a frame: five asked at once made one brew, run low1414
            time.sleep(.7)
            now = self.row()
            up = now["own"] + round(now["script"]) - was["own"] - round(was["script"])
            earned += now["points"] - was["points"] + (was["price"] if up else 0)
            if up:
                raised += up
                self.need(f"C3 {case}, right after the brew,")
                time.sleep(1.2)
                self.need(f"C3 {case}, a second later,")
                now = self.row()
            was = now
        self.leave()
        seen = module.brews()[known:]
        bottles = sum(x[3] for x in seen)
        self.check(f"{case} the module has seen {times} brews of {herbs} herbs", len(seen) == times and all(x[2] == herbs for x in seen), len(seen))
        self.check(f"{case} every bottle brings {SHARE[herbs]} points", all(x[4] == SHARE[herbs] * x[3] for x in seen))
        self.check(f"C6 {case} the hero has got them", abs(earned - SHARE[herbs] * bottles) < .1, f"{earned:.2f} of {SHARE[herbs] * bottles}, {raised} levels")
        self.check(f"{case} the bag holds the bottles", self.bottles(name) == bottles, bottles)
        for herb in HERBS[:herbs]:
            self.g.console(f"player.removeitem {herb} 999")
        return seen

    def chain(self, seen):
        """C5: the real dice against the chain, over brews at the skill each of them had."""
        want, room = (sum(x) for x in zip(*(spread(b[0]) for b in seen)))
        got = sum(b[3] for b in seen)
        self.check(f"C5 {len(seen)} brews from {seen[0][0]} to {seen[-1][0]}, the bottles are those of the chain", abs(got - want) < 3 * room ** .5, got, f"wanted {want:.1f}, three deviations are {3 * room ** .5:.1f}")

    # -- the bag of the player
    def bag(self, click=""):
        self.g.ask(today.OPEN_BAG)
        time.sleep(2.5)
        if click:
            self.g.ask(CLICK, click)
            time.sleep(1.5)
        rows = [x.split("|", 3) for x in self.g.ask(ROWS).split(";") if x.count("|") >= 3]
        from run import CLOSE
        self.g.ask(CLOSE)
        time.sleep(2)
        return rows

    def things(self):
        self.hero(50)
        self.give(today.PAIRS["INVI"])
        self.check("C7 without anything worn", self.seconds() == module.by_law("INVI", 50)[1])
        for name, (plugin, local) in THINGS.items():
            thing, before = today.number(plugin, local), {r[3] for r in self.bag()}
            self.g.console(f"player.additem {thing} 1")
            new = [r for r in self.bag() if r[3] not in before]
            if not self.check(f"C7 {name}: the bag has got it", len(new) == 1, new):
                continue
            worn = [r[1] for r in self.bag(click=new[0][0]) if r[3] == new[0][3]]
            self.check(f"C7 {name}: a click in the bag puts it on", worn == ["1"], new[0][3], worn)
            time.sleep(3)
            r = self.row()
            living = r["own"] + r["magic"] + r["script"] + r["damage"]
            now = self.seconds()
            self.check(f"C7 {name}: it raises Alchemy and the brew counts it", living > 50 and now == module.by_law("INVI", int(living))[1], now, "s, wanted", module.by_law("INVI", int(living))[1],
                       f"own {r['own']}, magic {r['magic']:g}, script {r['script']:g}, third {r['damage']:g}")
            self.g.console(f"player.unequipitem {thing}")
            self.g.console(f"player.removeitem {thing} 1")
            time.sleep(1)
        self.give(today.PAIRS["INVI"], False)

    def at_the_top(self):
        """The hood on a master. Its ability raises the own skill above 99 and the script of the uncapped skills carries that over, its enchantment stands apart. All ten count, and all ten go with it."""
        self.give(today.PAIRS["INVI"])
        for word, plus in (("on", 10), ("off", 0)):
            for r in self.bag():
                if r[3] == self.hood and (r[1] == "1") != (word == "on"):
                    self.bag(click=r[0])
            time.sleep(2)
            r = self.row()
            living, now = r["own"] + r["magic"] + r["script"] + r["damage"], self.seconds()
            self.check(f"C7 a master with the hood {word} brews with {100 + plus}", living == 100 + plus and now == module.by_law("INVI", 100 + plus)[1], now, "s, wanted", module.by_law("INVI", 100 + plus)[1],
                       f"own {r['own']}, magic {r['magic']:g}, script {r['script']:g}, third {r['damage']:g}")
        self.give(today.PAIRS["INVI"], False)

    def get_hood(self):
        before = {r[3] for r in self.bag()}
        self.g.console(f"player.additem {today.number('oblivion.esm', 0x0CA121)} 1")
        self.hood, = [r[3] for r in self.bag() if r[3] not in before]

    def save(self):
        folder, began = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames", time.time()
        from komp_live import scene
        scene.send("quicksave")
        for _ in range(40):
            time.sleep(.5)
            new = [p for p in folder.glob("quicksave*.sav") if p.stat().st_mtime > began]
            if new and time.time() - new[0].stat().st_mtime > 2:
                return self.check("the hero is saved", True, new[0].name, new[0].stat().st_size)
        return self.check("the hero is saved", False)

    # -- the four starts
    def old(self):
        self.hero(50)
        self.give(today.PAIRS["INVI"])
        self.check("C8 without the module Invisibility at 50 is that of the game", self.seconds() == today.expected("INVI", 50)[1])
        self.give(today.PAIRS["INVI"], False)
        self.hero(100)
        time.sleep(1.5)
        r = self.row()
        self.check("the hero of 0.4.6 has 100 in the record", (r["own"], r["script"]) == (100, 0), r["own"], r["script"])
        self.save()

    def low(self):
        self.hero(20)
        seen = self.brews("E2", 2, 5, "Beginner")
        self.check("E2 one bottle for a brew below 25", bool(seen) and all(b[3] == 1 for b in seen if b[0] < 25), [b[:4:3] for b in seen])
        self.hero(50)
        for herbs in (3, 4):
            self.brews(f"C6_{herbs}", herbs, 4, f"Mixture{herbs}")
        self.hero(50)
        self.chain(self.brews("C5_50", 2, 60, "Chain50"))
        self.things()

    def high(self):
        time.sleep(1.5)
        r = self.row()
        self.check("C4 the hero of 0.4.6 stands at 99 and 1", (r["own"], round(r["script"])) == (99, 1), r["own"], r["script"], f"price {r['price']:.2f}")
        self.get_hood()
        self.at_the_top()
        self.need("C4")
        self.brews("C4", 4, 8, "OldHero")
        self.brews("C6_1", 1, 4, "OneHerb")
        self.chain(self.brews("C5_100", 2, 60, "Chain100"))
        self.g.console("player.setav blade 110")
        time.sleep(2)
        rows = skills.look(skills.Game(self.g.pid))[1]
        others = {k: (round(v["price"], 2), round(v["code"], 2)) for k, v in rows.items() if k != "Alchemy" and abs(v["price"] - v["code"]) > .005 * v["code"]}
        self.check("C9 the 20 other skills keep the price of the game", not others, others)
        self.check("C9 the blades go above 100 as before", (rows["Blade"]["own"], round(rows["Blade"]["script"])) == (99, 11), rows["Blade"]["own"], rows["Blade"]["script"])
        r = self.row()
        (WORK / "high.json").write_text(json.dumps(dict(own=r["own"], script=r["script"], points=r["points"], bottles=self.bottles("OldHero"))), "utf8")
        self.save()

    def back(self):
        time.sleep(1.5)
        kept, r = json.loads((WORK / "high.json").read_text("utf8")), self.row()
        self.check("C10 his skill stands without the module", (r["own"], round(r["script"])) == (kept["own"], round(kept["script"])), r["own"], r["script"], "was", kept["own"], kept["script"])
        self.check("C10 his bottles stand", self.bottles("OldHero") == kept["bottles"], kept["bottles"])


def inside(step, name):
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    saves = {"high": "old", "back": "high"}.get(step)
    saves = WORK / "runs" / (WORK / f"last_{saves}.txt").read_text("ascii") / "after/SaveGames" if saves else turn.SAVES["full", language]
    b = None
    try:
        session.start(folder, os.environ["KOMP_LOCK_WHO"], saves, language)
        b = Rest(folder)
        b.g.ready()
        b.g.no_idle_camera()
        if step != "back":
            b.g.console("player.setav luck 50")
            b.stock()
        log = (module.PLUGINS / module.NAME).with_suffix(".log")
        if NEEDS_MODULE[step]:
            b.check("the module is connected", log.exists() and " on" in log.read_text("utf8", "replace"))
        getattr(b, step)()
        if log.exists():
            (WORK / f"{name}.module.log").write_bytes(log.read_bytes())
    finally:
        if folder.exists():
            session.stop(folder)
    (WORK / f"last_{step}.txt").write_text(name, "ascii")
    session.say("RESULT", step, "FAILED: " + "; ".join(b.bad) if b and b.bad else "ALL PASS" if b else "NO RUN")
    sys.exit(2 if not b else 1 if b.bad else 0)


def in_the_pack():
    """The installed pack has the module: its receipt names the library. A library beside a receipt that does not know it was left by a broken run."""
    plugin = module.PLUGINS / module.NAME
    known = any(f["path"].lower().endswith("/" + module.NAME.lower()) for f in json.loads(turn.RECEIPT.read_text("utf-8-sig"))["files"])
    assert plugin.exists() == known, f"{plugin}: {'the receipt names it and it is gone' if known else 'stands there already, no file of the pack'}"
    return known


def start(step, who, built):
    os.environ["KOMP_LOCK_WHO"], os.environ["KOMP_CALM"] = who, "1"
    turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    plugin, log = module.PLUGINS / module.NAME, (module.PLUGINS / module.NAME).with_suffix(".log")
    own = in_the_pack()
    assert own == (built == "pack"), "the installed pack has the module: ask with «pack»" if own else "the installed pack has no module: name the folder it was built into"
    assert not own or NEEDS_MODULE[step], f"`{step}` wants a pack without the module, 0.4.6"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = step + time.strftime("%H%M")
    output = WORK / f"{name}.out"

    def play():
        return subprocess.run([sys.executable, "-B", "-X", "utf8", str(module.HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", step, name]).returncode
    code = -1
    try:
        if own:
            log.unlink(missing_ok=True)     # the line «on» has to be of this start
            code = play()
        elif NEEDS_MODULE[step]:
            limit = runpy.run_path(str(module.PACK / "leveling.py"))["repaired"](module.LIMIT.read_bytes())
            with swap.swapped({module.LIMIT: limit}, WORK / "kept"):
                plugin.write_bytes((Path(built) / module.NAME).read_bytes())
                code = play()
        else:
            code = play()
    finally:
        assert not session.running(), f"the game is still open, afterwards take {plugin} and its log out by hand"
        for path in (log,) if own else (plugin, log):
            path.unlink(missing_ok=True)
    print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if any(w in x for w in (" PASS ", " FAIL ", " RESULT ", "Error", "GONE"))), "\nexit", code, "·", output, flush=True)
    return code


def everything(who, built):
    for step in ("low", "high") if built == "pack" else ("old", "low", "high", "back"):
        if start(step, who, built):
            raise SystemExit(f"{step} has a red case or did not come to its end")


if __name__ == "__main__":
    command, *rest = sys.argv[1:] or [""]
    if command == "inside":
        inside(*rest)
    elif command == "all":
        everything(*rest)
    elif command in NEEDS_MODULE:
        sys.exit(start(command, *rest))
    else:
        raise SystemExit(__doc__)
