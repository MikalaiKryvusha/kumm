"""KrinikOblivionHeroLeveling in the game: brews by the law of the pack. Cases C1, C2, C3, C6 and C7 of testcases/TC_komp_alchemy.md. [NOT-TESTED]

  komp_brew_module.py guest <lock name> <folder with KrinikOblivionHeroLeveling.dll>    inside the turn of the seat that holds the lock, Full is installed, the game is closed.
        One start on the hidden desktop, about ten minutes. For the run the module and the plugin with the limit of Alchemy taken off stand in the installation,
        afterwards both are gone and every file is compared. The hero of the test save is changed and never saved. Exit: 0 green, 1 a red case, 2 no RESULT
  komp_brew_module.py inside <run>      the same half behind komp_hidden.py, called by guest

The stand is that of komp_brew201.py, which says what the game does without the module. The numbers to come out: komp_alchemy_model.py at 100 times log2(1 + Alchemy / 100).
"""
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import time

import komp_alchemy_model as model
import komp_brew201 as today
import komp_session as session
import komp_skill_points as skills
import komp_swap as swap
import turn

HERE = Path(__file__).resolve().parent
WORK = today.KUMM / ".work/brew_module"
PACK = today.KUMM / ".work/ft_alchemy/tools/pack050"
NAME = "KrinikOblivionHeroLeveling.dll"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered")
PLUGINS = GAME / "Binaries/Win64/OBSE/Plugins"
LIMIT = GAME / "Content/Dev/ObvData/Data/SimpleUncappedSkills.esp"
POINTS = 10                                    # for a bottle of two herbs


def by_law(effect, skill):
    """Strength, seconds and gold with our mortar alone and Luck 50."""
    (flags, cost, _), k = today.records.load()[0][effect], model.law(skill)
    x, whole = 100 + 0.25 * today.QUALITY, lambda v: max(1, int(v + 0.5))
    gold = int((skill + 0.25 * today.QUALITY) * 0.45)
    if flags & 0x100:
        return None, whole(x / cost / 0.0095 * k), gold
    strength = (x * 50 / cost) ** (1 / 2.28)
    return whole(strength * k), whole(strength / 50 / 0.0095 * k), gold


def brews():
    """What the module has written about its brews: [(Alchemy, trained, herbs, bottles, points)]"""
    text = (PLUGINS / NAME).with_suffix(".log").read_text("utf8", "replace")
    return [tuple(map(int, m)) for m in re.findall(r"brew: Alchemy (\d+), trained (\d+), herbs (\d+), bottles (\d+), points (\d+)", text)]


class Brew(today.Brew):
    def climb(self, skill):
        """Only upwards: what is over 99 lies in the other part, and nothing takes it back."""
        own, beyond, *_ = self.points()
        if skill <= 100:
            assert not beyond, "the hero has been above 100 already"
            self.hero(skill)
        else:
            # modav leaves the skill alone, run m1349. A number above 99 is carried over by the script, at the most 255 at a time: one byte of the record.
            while own + round(beyond) < skill:
                self.g.console(f"player.setav alchemy {min(255, skill - round(beyond))}")
                time.sleep(1.5)
                was, (own, beyond, *_) = own + round(beyond), self.points()
                if own + round(beyond) <= was:
                    break
        own, beyond, *_ = self.points()
        self.check(f"the hero stands at {skill}", own + round(beyond) == skill, own, beyond)

    def pages(self):
        """Two stills of the page for the marks of mod 2954: eight kinds of herbs, then the list of effects opened."""
        self.climb(50)
        for pair in today.PAIRS.values():
            self.give(pair)
        self.open()
        self.g.still("alch_page", 3840)
        session.say("INFO", "list of effects:", self.g.ask('local p=FindFirstOf("WBP_ModernMenu_AlchemyMenu_C") if not valid(p) then return "no page" end p:ToggleFilterWidget(true) return "opened"'))
        time.sleep(1.5)
        self.g.still("alch_filters", 3840)
        self.leave()
        for pair in today.PAIRS.values():
            self.give(pair, False)

    def lawful(self, case, effect, skill, times):
        pair, name = today.PAIRS[effect], f"Law{effect}{skill}"
        self.climb(skill)
        self.give(pair)
        before = self.points()
        said = self.open()
        if not self.check(f"{case} the mortar opens the window", bool(said), said[:120].replace("\n", " ")):
            return
        self.fill(pair)
        seen, want = self.window(), by_law(effect, skill)
        self.g.still(f"{case}_{name}", 2560)
        self.check(f"{case} {effect} at {skill}, strength and seconds by the law", today.fits(seen, want), seen["effect"], "wanted", want[:2])
        self.check(f"{case} price in gold", abs(int(seen["price"]) - want[2]) <= 1, seen["price"], "wanted", want[2])
        levels, earned, row, already = 0, 0.0, before, len(brews())
        for _ in range(times):
            self.g.ask(today.CREATE, name)
            time.sleep(1.3)
            now = self.points()
            up = now[0] + now[1] - row[0] - row[1]
            earned += now[2] - row[2] + (row[3] if up else 0)
            levels += up
            row = now
        self.leave()
        mine = brews()[already:]
        bottles = sum(x[3] for x in mine)
        self.check(f"{case} the module has seen {times} brews of two herbs", len(mine) == times and all(x[2] == 2 for x in mine), mine)
        self.check(f"{case} the bag holds them", self.bottles(name) == bottles, bottles)
        self.check(f"C6 {case} every bottle brings {POINTS} points", isinstance(bottles, int) and bottles >= times and abs(earned - POINTS * bottles) < 0.1, f"{bottles} bottles of {times} brews, {earned:.2f} points, {levels} levels")
        trained = row[0] + round(row[1])
        if levels:
            self.check(f"C3 {case} the next level asks for the price of {trained}", abs(row[3] - model.price(trained)) < 0.1, row[3], "wanted", round(model.price(trained), 2))
        self.give(pair, False)

    def worn(self, skill=50):
        """C7: a raised skill counts, point for point."""
        self.climb(skill)
        self.give(today.PAIRS["INVI"])
        self.check("C7 without anything worn", self.seconds() == by_law("INVI", skill)[1])
        for name, (plugin, local, plus) in today.RAISERS.items():
            thing = today.number(plugin, local)
            self.g.console(f"player.additem {thing} 1")
            self.g.console(f"player.equipitem {thing}")
            time.sleep(4)
            row = skills.look(skills.Game(self.g.pid))[1]["Alchemy"]
            now = self.seconds()
            self.check(f"C7 {name}, +{plus}", now == by_law("INVI", skill + plus)[1], now, "s, wanted", by_law("INVI", skill + plus)[1], f"magic {row['magic']:g}, script {row['script']:g}")
            self.g.console(f"player.unequipitem {thing}")
            self.g.console(f"player.removeitem {thing} 1")
            time.sleep(1)
        self.give(today.PAIRS["INVI"], False)


def inside(name):
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    b = None
    try:
        session.start(folder, os.environ["KOMP_LOCK_WHO"], turn.SAVES["full", language], language)
        b = Brew(folder)
        b.g.ready()
        b.g.no_idle_camera()
        b.g.console("player.setav luck 50")
        b.stock()
        log = (PLUGINS / NAME).with_suffix(".log")
        b.check("the module is connected", log.exists() and " on" in log.read_text("utf8", "replace"), log.read_text("utf8", "replace").strip()[:120] if log.exists() else "no log")
        low = not os.environ.get("KOMP_HIGH_ONLY")
        if low:
            b.pages()
            b.lawful("C2a", "REHE", 50, 3)       # below 50 the hero does not know the effect these herbs share
            b.lawful("C2b", "INVI", 50, 3)
            b.worn()
        b.lawful("C1", "REHE", 100, 1)
        b.lawful("C2d", "REHE", 200, 10)
        b.lawful("C2e", "INVI", 400, 5)
        if log.exists():
            session.say("INFO", "log of the module:", log.read_text("utf8", "replace").strip()[-900:].replace("\r\n", " | "))
    finally:
        if folder.exists():
            session.stop(folder)
    session.say("RESULT", "FAILED: " + "; ".join(b.bad) if b and b.bad else "ALL PASS" if b else "NO RUN")
    return 0 if b and not b.bad else 1


def guest(who, built):
    os.environ["KOMP_LOCK_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    module, log = PLUGINS / NAME, (PLUGINS / NAME).with_suffix(".log")
    assert not module.exists(), f"{module} stands there already"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = "m" + time.strftime("%H%M")
    output, body = WORK / f"{name}.out", (Path(built) / NAME).read_bytes()
    limit = runpy.run_path(str(PACK / "leveling.py"))["repaired"](LIMIT.read_bytes())
    code = -1
    try:
        with swap.swapped({LIMIT: limit}, WORK / "kept"):
            module.write_bytes(body)
            code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name]).returncode
    finally:
        assert not session.running(), f"the game is still open, afterwards take {module} and its log out by hand"
        for path in (module, log):
            path.unlink(missing_ok=True)
        print("PASS the module is out again" if not module.exists() else "FAIL the module still stands there")
    text = output.read_text("utf8", "replace")
    code = code if " RESULT " in text else 2
    print("\n".join(x for x in text.splitlines() if re.search(r" (PASS|FAIL|RESULT|INFO|SEE|still) |Error|GONE", x)), "\nexit", code, "·", output)
    return code


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside}
    if step not in steps:
        raise SystemExit(__doc__)
    sys.exit(steps[step](*rest))
