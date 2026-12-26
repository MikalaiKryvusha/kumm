"""The first bottle brewed in the game: what a brew gives today, before the code of plan 185. Cases A3, A4, B3, B5 and B6 of testcases/TC_komp_alchemy.md. [NOT-TESTED]

  komp_brew201.py guest <lock name>     inside the turn of the seat that holds that lock, Full is installed, the game is closed: one start on the hidden desktop, about five minutes.
                                        Nothing of the installation is changed. The hero of the test save is changed and never saved
  komp_brew201.py inside <run>          the same half behind komp_hidden.py, called by guest

The hero gets Alchemy 50, Luck 50 and a journeyman's mortar, every other tool is taken from him. The mortar opens the window: EquipItem, 65AA960, calls the menu for it at 65AAED3.
Two herbs that share one effect of their first three are put into the window by its own buttons, the window says strength, seconds and price, the button «Create» is pressed by its view model.
The herbs are known by their number, 37 and 41, not by a name, so the language does not matter. The bottles carry a name of ours and are counted in the bag.
Points of the skill are read from outside, komp_skill_points.py. The numbers to come out are counted by the formula that komp_alchemy_model.py has proven on the code of the game.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parent.parent
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-combat")]
import komp_alchemy_effects as records  # noqa: E402
import komp_session as session  # noqa: E402
import komp_skill_points as skills  # noqa: E402
import turn  # noqa: E402

WORK = KUMM / ".work/brew201"
MORTAR, QUALITY = "0006EE57", 50
TOOLS = "000C7968 0006EE6A 0006EE68 0006EE66 0006EE64 0006EE62 0006EE60 0006EE5E 0006EE5C 0006EE59 0006EE57 0006EE55 0006EE52 0006E313 0006E312 0006E311 0006E310 00010604 0001057D 00000C4F 000105E3".split()
PAIRS = {"REHE": ("0007D048", "00044E5C"), "INVI": ("000A793E", "0008446F")}     # each shares this one effect among the first three
COUNTS = (37, 41)
# Two things that raise Alchemy in two ways, .work/alchemy047/rings.py. The ring of the game has a script that gives an ability of the unofficial patch, the robe carries a plain
# enchantment, the kind a thing of the altar has. Both are asked for by plugin and number, the place of a plugin in the order changes with the pack.
RAISERS = {"the ring of the game, by an ability": ("oblivion.esm", 0x092ABB, 10), "a robe with a plain enchantment": ("robesunlocker.esp", 0x005FDD, 5)}
MENU = 'local m=FindFirstOf("VAlchemyMenuViewModel") if not valid(m) then return "no window" end '
READ = MENU + """local out={}
 local p=FindFirstOf("WBP_ModernMenu_AlchemyMenu_C") local v=valid(p) and p.Alchemy_Effects_List.VAddedEffectsListViewModel
 if v and valid(v) then for _,e in ipairs(v:GetModernAddedItemEffectsList()) do local x=e:get() out[#out+1]="effect|"..x.EffectName:ToString().."|"..x.Magnitude.."|"..x.Duration end end
 for _,e in ipairs(m:GetApparatusProperties()) do local x=e:get() out[#out+1]="tool|"..x.Name:ToString().."|"..tostring(x.QualityLevel) end
 for _,e in ipairs(m:GetIngredientItems()) do local x=e:get() out[#out+1]="place|"..x.NameText:ToString().."|"..tostring(x.Quantity).."|"..tostring(x.SlotIndex) end
 out[#out+1]="price|"..tostring(m:GetPotionPrice()) out[#out+1]="button|"..tostring(m:GetCreateButtonEnable())
 return table.concat(out,"\\n") """
LIST = MENU + """local out={} for _,e in ipairs(m:GetItemsList()) do local x=e:get() out[#out+1]=x.Index.." "..x.Quantity end return table.concat(out,";")"""
PLACE = MENU + "m:RegisterSendClickedIngredient(tonumber(arg)) return 'asked'"
TAKE = MENU + "m:RegisterSendClickedItem(tonumber(arg)) return 'asked'"
CREATE = MENU + "m:RegisterSendClickedCreate(FText(arg)) return 'asked'"
LEAVE = MENU + "m:RegisterSendClickedExit() return 'asked'"
# The window of repair has stood over that of alchemy, run b1340. It is asked to go as well, whatever has opened it.
REPAIR = """local said={} for _,name in ipairs({"VRepairMenuViewModel","VRepairItemMenuViewModel","VRepairServiceMenuViewModel"}) do local r=FindFirstOf(name)
 -- only a window that is to be seen: with no menu of repair behind it the exit reads address 0 and the game falls, exe+EA20E0, run r1 of 27 December 2026
 local seen=false for _,w in ipairs(FindAllOf("WBP_ModernMenu_RepairMenu_C") or {}) do if valid(w) and w:IsVisible() and w:IsActivated() then seen=true end end
 if valid(r) and seen then local ok=pcall(function() r:RegisterSendClickedExit() end) said[#said+1]=name.." "..tostring(ok) end end return table.concat(said,", ")"""
OPEN_BAG = """ local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local action=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_OpenInventoryMenu.IA_Game_Default_OpenInventoryMenu")
 input:InjectInputVectorForAction(action,{X=1,Y=0,Z=0},{},{}) return "asked" """
BAG = """local m=FindFirstOf("VInventoryMenuViewModel") if not valid(m) then return "no bag" end local n=0
 for _,e in ipairs(m:GetInventory()) do local x=e:get() if x.Name:ToString()==arg then n=n+x.Count end end return tostring(n)"""
HELD = 'return tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing())'


def number(plugin, local):
    order = [x.strip().lower() for x in (records.data / "Plugins.txt").read_text("utf8", "replace").splitlines() if x.strip()]
    return f"{order.index(plugin) << 24 | local:08X}"


def expected(effect, skill):
    """Strength, seconds and gold of a brew with this mortar alone, average Luck. The formula and its proof: komp_alchemy_model.py."""
    (flags, cost, _), x = records.load()[0][effect], min(100, skill) + 0.25 * QUALITY
    whole = lambda v: max(1, int(v + 0.5))
    gold = int(x * 0.45)
    if flags & 0x100:
        return None, whole(x / cost / 0.0095), gold
    strength = (x * 50 / cost) ** (1 / 2.28)
    return whole(strength), whole(strength / 50 / 0.0095), gold


def numbers(seen):
    """[(strength, seconds)] of the potion in the window."""
    return [(int(row[1]), int(row[2])) for row in seen["effect"]]


def fits(seen, want):
    """The first effect with these numbers. An effect without a strength shows a number the game does not use, it is not asked."""
    got = numbers(seen)
    return bool(got) and got[0][1] == want[1] and want[0] in (None, got[0][0])     # a master knows more effects of the herbs, the asked one stands first


class Brew:
    def __init__(self, folder):
        from cases import Combat
        self.g, self.bad = Combat(folder), []

    def check(self, case, good, *facts):
        session.say("PASS" if good else "FAIL", case, *facts)
        if not good:
            self.bad.append(case)
        return good

    def points(self):
        row = skills.look(skills.Game(self.g.pid))[1]["Alchemy"]
        return row["own"], row["script"], row["points"], row["price"]

    def hero(self, skill):
        self.g.console(f"player.setav alchemy {skill}")
        time.sleep(1.2)                       # the script of Simple Uncapped Skills has its beat

    def open(self):
        self.g.console("player.equipitem " + MORTAR)
        time.sleep(3)
        said = self.g.ask(READ)
        return said if "button|" in said else ""

    def fill(self, pair):
        """Both herbs of a pair into the first two places. A herb is known by its number in the bag."""
        for place, count in enumerate(COUNTS):
            self.g.ask(PLACE, str(place))
            time.sleep(1.2)
            rows = {n: at for at, n in (x.split() for x in self.g.ask(LIST).split(";") if x)}     # number in the bag -> place in the list
            left = next((n for n in rows if count - 12 < int(n) <= count and int(n) not in COUNTS[:place]), None)
            assert left, f"herb {pair[place]} with about {count} pieces is not in the list: {rows}"
            self.g.ask(TAKE, rows[left])
            time.sleep(1.2)

    def window(self):
        lines = [x.split("|") for x in self.g.ask(READ).splitlines()]
        rows = lambda kind: [x[1:] for x in lines if x[0] == kind]
        return dict(effect=rows("effect"), tool=rows("tool"), place=rows("place"), price=rows("price")[0][0], button=rows("button")[0][0])

    def leave(self):
        self.g.ask(LEAVE)
        time.sleep(2)
        if "true" in self.g.ask(HELD):
            session.say("INFO", "a window of repair is asked to go:", self.g.ask(REPAIR) or "none")
            time.sleep(2)
        if "true" in self.g.ask(HELD):
            session.say("INFO", "the world still stands after the exit of the window")

    def bottles(self, name):
        from run import CLOSE                 # of komp-mods045: the window of the player closed by its own view model
        self.g.ask(OPEN_BAG)
        time.sleep(2.5)
        n = self.g.ask(BAG, name)
        self.g.ask(CLOSE)
        time.sleep(2)
        if "true" in self.g.ask(HELD):         # it says so behind every window of these runs, while the script of the skills goes on
            session.say("INFO", "IsFreezing is still true behind the bag")
        return int(n) if n.isdigit() else n

    def stock(self):
        for tool in TOOLS:
            self.g.console(f"player.removeitem {tool} 99")
        for pair in PAIRS.values():
            for herb, count in zip(pair, COUNTS):
                self.g.console(f"player.removeitem {herb} 999")
        self.g.console(f"player.additem {MORTAR} 1")

    def give(self, pair, there=True):
        for herb, n in zip(pair, COUNTS):
            self.g.console(f"player.additem {herb} {n}" if there else f"player.removeitem {herb} 999")

    def seconds(self):
        """How long the invisibility of the window lasts. Its number moves most with the skill, 2.6 s for a point."""
        if not self.open():
            return None
        self.fill(PAIRS["INVI"])
        found = numbers(self.window())
        self.leave()
        return found[0][1] if found else None

    def raised(self, skill=50):
        """B3: does the potion of today see a raised skill? Nothing is brewed. The answer is written down, only the plain enchantment has an expected one, research 201."""
        self.hero(skill)
        self.give(PAIRS["INVI"])
        plain = self.seconds()
        self.check("B3 without anything worn", plain == expected("INVI", skill)[1], plain)
        for name, (plugin, local, plus) in RAISERS.items():
            thing = number(plugin, local)
            self.g.console(f"player.additem {thing} 1")
            self.g.console(f"player.equipitem {thing}")
            time.sleep(4)                         # the script of a ring wants its beat
            row = skills.look(skills.Game(self.g.pid))[1]["Alchemy"]
            now, counted = self.seconds(), expected("INVI", skill + plus)[1]
            session.say("SEE", f"B3 {name}, +{plus}: own {row['own']}, magic {row['magic']:g}, script {row['script']:g}, third {row['damage']:g} ·", now, "s, would be", counted, "if it counts, is",
                        "COUNTED" if now == counted else "not counted" if now == plain else "SOMETHING ELSE")
            if "plain" in name:
                self.check("B3 a plain enchantment is worn and does not count", row["magic"] == plus and now == plain, row["magic"], now)
            self.g.console(f"player.unequipitem {thing}")
            self.g.console(f"player.removeitem {thing} 1")
            time.sleep(1)
        self.give(PAIRS["INVI"], False)

    def brew(self, case, effect, skill, times, bottles, points):
        """One pair of herbs, brewed so many times in one window. bottles: the range a day of dice may give, points: what one brew brings."""
        pair, name = PAIRS[effect], f"Probe{effect}{skill}"
        self.hero(skill)
        self.give(pair)
        own = self.points()
        said = self.open()
        if not self.check(f"{case} the mortar opens the window", bool(said), said[:120].replace("\n", " ")):
            return
        self.fill(pair)
        seen = self.window()
        want = expected(effect, skill)
        self.g.still(f"{case}_{name}", 2560)
        self.check(f"{case} only our mortar works", [round(float(t[1])) for t in seen["tool"] if t[1] not in ("0.0", "nil")] in ([QUALITY], []), seen["tool"])
        self.check(f"{case} {effect} at {skill}, strength and seconds as counted", fits(seen, want), seen["effect"], "wanted", want[:2])
        self.check(f"{case} price in gold", abs(int(seen["price"]) - want[2]) <= 1, seen["price"], "wanted", want[2])
        self.check(f"{case} the button «Create» is on", seen["button"] == "true", seen["button"])
        for _ in range(times):
            self.g.ask(CREATE, name)
            time.sleep(1.3)
        after = self.points()
        self.leave()
        gained = after[2] - own[2] + (own[3] if after[0] + after[1] > own[0] + own[1] else 0)
        self.check(f"{case} {times} brews bring {points * times} points", abs(gained - points * times) < 0.02, f"{own} -> {after}")
        n = self.bottles(name)
        self.check(f"{case} bottles", isinstance(n, int) and bottles[0] <= n <= bottles[1], n, "wanted", bottles)
        self.give(pair, False)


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
        b.brew("A3", "REHE", 50, 1, (1, 2), 5)
        b.brew("B5", "INVI", 50, 1, (1, 2), 5)
        b.raised()
        b.brew("B6", "REHE", 100, 5, (10, 10), 0)      # A4 as well: from 100 on the game gives no point
    finally:
        if folder.exists():
            session.stop(folder)
    session.say("RESULT", "FAILED: " + "; ".join(b.bad) if b.bad else "ALL PASS")


def guest(who):
    os.environ["KOMP_LOCK_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    name = "b" + time.strftime("%H%M")
    output = WORK / f"{name}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name]).returncode
    print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|RESULT|INFO|SEE|still) |Error|GONE", x)), "\nexit", code, "·", output)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
