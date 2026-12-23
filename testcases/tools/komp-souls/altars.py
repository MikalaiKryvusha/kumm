"""Both altars in the running game, TC_komp_altars B1 to B9 and TC_komp_souls101 E10 to E12. [TESTED in part: 2026-12-23 · testcases/reports/2026-12-23_komp050_altars.md: B1, B2, B4,
B7, B8. The changes after that run, for B3, B5, B6, B9, E10 and E12, are NOT-TESTED. E11 has never worked]

  altars.py go <run> <folder with KrinikOblivionMagicAltars.dll> <folder with KrinikOblivionSmartSoulGems.dll>   everything in one go: lock,
                                 both plugins in, first game, cold start, both out, saves back. Start it behind komp_hidden.py
  altars.py start <run> <altars dll> <gems dll> [saves]   the first step of it alone, the lock has to be taken
  altars.py first <run> | second <run>                    the cases of the first and of the second game
  altars.py case <run> <name> [arguments]                 one step in the open game: dress, spells, buy, cast, limits, gem, jewel, sword, brew, shop
  altars.py stop <run>                                    quit, saves back, both plugins and their logs out

Nothing here needs a key, the mouse or the front of the screen: the lists, the sliders and the buttons are used through the view models the
widgets of the game use themselves (VSpellMakingMenuViewModel, VEffectSettingsMenuViewModel, VEnchantmentMenuViewModel, names from the
reflection dump of 13 December). Every number is read from the model the page shows, the purse from the hero.
A case that fails is written down and the next one goes on. The game stays open only when a step breaks off.
"""
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
ROOT = TOOLS.parents[1]
sys.path[:0] = [str(HERE), str(TOOLS), str(TOOLS / "komp-combat"), str(TOOLS / "komp-texts")]
import komp_session as session  # noqa: E402
from komp_forms import Forms  # noqa: E402
import cases  # noqa: E402
from texts import FACE, Texts  # noqa: E402

cases.VALUES["intelligence"] = 1  # so skill() reads it back: a second setav lands beside the number

say = session.say
WHO = "kumm-altars"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
PLUGINS = GAME / "OBSE/Plugins"
NAMES = ("KrinikOblivionMagicAltars", "KrinikOblivionSmartSoulGems")
RUNS = ROOT / ".work/souls_runs"
STAND = ROOT / ".work/save276/overlay_clean"
SPELLS, ENCHANTING, SWORD, RING, GOLD = "0001DFDB", "0001DFD8", "00000C0C", "00038015", "0000000F"
FIRE = "000A97E2"  # 70 points of fire at once, the measure for the spell of 200
GEMS = {1600: "000382DF", 1200: "000382DA", 800: "000382D6", 300: "000382D3", 150: "000382D1"}  # full gems of the game, charge / charge
SWORDS, FIRES = ("короткий меч", "shortsword", "железный длинный меч", "iron longsword"), ("огн", "огон", "fire")
BREW = "000092F1"  # PotionFortifyIntelligenceS
FORTIFY = "000A9809"  # StandardFortifyAttribAgility3Journeyman, teaches the effect
WEAPON = 0x21
SPELL_KIND, SHOP, MULT = 0x10, (0x67c5b11, 0x67c5b2e, 0x67c6081), 0x8fb5b08  # the three prices of the shop of finished spells and the setting they read
ROW = "local r=e:get() local function s(x) return type(x)=='string' and x or x:ToString() end "

OPEN = """return tostring(valid(FindFirstOf("%s"))).." "..tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing())"""
KNOWN = "local out={} FindFirstOf('VSpellMakingMenuViewModel').KnownEffectsItems:ForEach(function(_,e) " + ROW + " out[#out+1]=r.Index..'|'..s(r.NameText) end) return table.concat(out,'\\n')"
ITEMS = ("local out={} for _,list in ipairs({'ItemsList','EffectsList'}) do FindFirstOf('VEnchantmentMenuViewModel')[list]:ForEach(function(_,e) " + ROW +
         " out[#out+1]=list..'|'..r.Index..'|'..s(r.Name)..'|'..s(r.SoulLevel)..'|'..tostring(r.Type)..'|'..tostring(r.bIsAdded) end) end return table.concat(out,'\\n')")
# The bar ends at the limit. The number beside it lives in the widget, the cost in the model both altars share.
PAGE = r"""
 local m,c=FindFirstOf("VEffectSettingsMenuViewModel"),FindFirstOf("VSpellMakingEnchantingViewModel") local out={}
 for _,n in ipairs({"Magnitude","Area","Duration"}) do local b=m[n.."ScrollbarProperties"]
  out[#out+1]=("%s %s min=%.0f max=%.0f jump=%.0f"):format(n:lower(),tostring(m["bIs"..n.."Visible"]),b.MinValue,b.MaxValue,b.JumpSize) end
 return table.concat(out," | ").." | range "..m.RangeText:ToString().." | cast "..c.MagickaCost.." fee "..c.GoldCost.." purse "..c.PlayerGold
"""
COST = 'local c=FindFirstOf("VSpellMakingEnchantingViewModel") return "cast "..c.MagickaCost.." fee "..c.GoldCost.." purse "..c.PlayerGold'
TABLE = r"""
 local m,g=FindFirstOf("VSpellMakingEnchantingViewModel"),FindFirstOf("VEnchantmentMenuViewModel")
 return ("cost %d of %d over %s | fee %d purse %d | uses %d | gem %s power %d"):format(m.MagickaCost,m.MaxMagickaCost,tostring(m.bIsExceedingMaxMagickaCost),
  m.GoldCost,g.PlayerGold,m.MaxUsage,g.SoulGemInfo.Name:ToString(),g.SoulGemInfo.Power)
"""
MESSAGE = 'local m=FindFirstOf("VMessageMenuViewModel") return valid(m) and m.Message:ToString() or ""'

def limit(charge, mind):
    """The largest cost of an enchantment: 800 for a full grand soul at 100, along the curve of interview 054, by the charge."""
    d = mind - 100
    return 8 * (100 + math.copysign(50 * math.log(1 + abs(d) / 50), d)) * charge / 1600


def slider(mind):
    return 2 * (mind if mind <= 100 else 100 + 50 * math.log(1 + (mind - 100) / 50))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def numbers(text):
    return {k: int(v) for k, v in re.findall(r"(cast|fee|purse|cost|of|uses|power) (-?\d+)", text)}


class Altars(Texts):
    def __init__(self, run):
        super().__init__(RUNS / run)
        self.book = RUNS / (run[:-1] + "_altars.json")
        self.facts = json.loads(self.book.read_text("utf8")) if self.book.exists() else {"cases": {}}

    # -- bookkeeping ----------------------------------------------------------------------------------------------------
    def note(self, case, ok, *seen):
        self.facts["cases"][case] = [bool(ok), " ".join(map(str, seen))]
        self.book.write_text(json.dumps(self.facts, ensure_ascii=False, indent=1), "utf8")
        say("PASS" if ok else "FAIL", case, *seen)

    def log(self, name):
        path = PLUGINS / (name + ".log")
        return path.read_text("ascii", "replace").splitlines() if path.exists() else []

    # -- menus without a key --------------------------------------------------------------------------------------------
    def frozen(self):
        return self.ask('return tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing())') == "true"

    def leave(self):
        """Out of the open altar. A button of a page that is not open goes to a menu that does not exist: on 23 December 21:52 the Cancel of
        the effect page, sent from the altar itself, ended the game. So the runner remembers which page is open and presses nothing else."""
        self.answer()
        if self.state.get("page") == "effect":
            self.ask('FindFirstOf("VEffectSettingsMenuViewModel"):RegisterSendClickedCancel() return "x"')
            self.keep(page="altar")
            time.sleep(1.2)
        if self.frozen() and self.state.get("altar") == SPELLS:
            self.ask('FindFirstOf("VSpellMakingMenuViewModel"):RegisterSendClickedExit() return "x"')
        elif self.frozen() and self.state.get("altar") == ENCHANTING:
            self.ask('FindFirstOf("VEnchantmentMenuViewModel"):RegisterSendClickOnExitButton() return "x"')
        time.sleep(1.4)
        self.answer()
        assert not self.frozen(), "a menu stays open"
        self.keep(page="", altar="")

    def answer(self):
        """Presses the first button of a message, when one stands on the screen."""
        from komp_live import scene
        said = self.ask(MESSAGE) if self.frozen() else ""
        if said and said != self.state.get("said") and scene.send("widgets", said[:24])[3:].strip():
            self.ask('FindFirstOf("VMessageMenuViewModel"):RegisterSendClickedButton(0) return "x"')
            self.keep(said=said)
            time.sleep(1.2)
        return said

    def gold(self):
        """The purse of the hero in memory. The list of the inventory exists only while the menu of the player is open."""
        forms = Forms(self.pid)
        return dict(forms.holds(forms.form(0x14))).get(0xf, 0)

    def purse(self, gold):
        self.console(f"player.removeitem {GOLD} 9999999")
        if gold:
            self.console(f"player.additem {GOLD} {gold}")

    def use_altar(self, base, model):
        """The altar is placed once. It sinks into the ground after a while, so the game's own command uses it, not the crosshair."""
        known = self.state.get("altars", {})
        if base not in known:
            known[base] = self.put(base, 150)
            self.keep(altars=known)
        state = ""
        for _ in range(2):
            self.console(f'"{known[base]}".activate player 1')
            time.sleep(2.2)
            state = self.ask(OPEN % model)
            if state == "true true":
                self.keep(altar=base, page="altar", said="")
                return
        raise AssertionError(f"the altar {base} does not open: {state} «{self.ask(MESSAGE)}»")

    # -- the hero -------------------------------------------------------------------------------------------------------
    def dress(self, mind=100):
        self.ready()
        if not self.state.get("god"):  # a toggle
            self.console("tgm")
            self.keep(god=True)
        for line in ("player.setav strength 300", "player.setav destruction 100", "player.setav restoration 100", "player.setav magicka 9000",
                     "player.setav health 5000", "player.addspell " + FIRE, "player.addspell " + FORTIFY):
            self.console(line)
        self.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
        if not self.state.get("still"):  # toggles too, komp_enter.py has sent both when KOMP_CALM is set
            if not os.environ.get("KOMP_CALM"):
                self.console("tcai")
                self.console("tai")
            self.keep(still=True)
        self.skill("intelligence", int(mind))
        for name in NAMES:
            rows = self.log(name)
            assert rows and " on" in rows[0], (name, rows[:2])
            say("LOG", rows[0])

    # -- the altar of spells ----------------------------------------------------------------------------------------------
    def effect(self, words):
        rows = [r.split("|") for r in self.ask(KNOWN).splitlines()]
        found = [r for r in rows if any(w in r[1].lower() for w in words)]
        assert found, f"no such effect: {rows}"
        self.ask("FindFirstOf('VSpellMakingMenuViewModel'):RegisterSendClickedKnownEffect(tonumber(arg),false) return arg", found[0][0])
        time.sleep(1.4)
        self.keep(page="effect")
        return found[0][1]

    def scroll(self, kind, value):
        self.ask("local v,t=arg:match('(%S+) (%S+)') FindFirstOf('VEffectSettingsMenuViewModel'):RegisterSendClickedScrollbar(tonumber(v)+0.0,math.tointeger(tonumber(t))) return arg", f"{value} {kind}")
        time.sleep(.7)

    def far(self):
        """Range «on target»: the button goes from one to the next."""
        for _ in range(3):
            text = self.ask('return FindFirstOf("VEffectSettingsMenuViewModel").RangeText:ToString()')
            if any(w in text.lower() for w in ("цел", "target", "расст")):
                return text
            self.ask('FindFirstOf("VEffectSettingsMenuViewModel"):RegisterSendClickedRange() return "range"')
            time.sleep(.6)
        raise AssertionError("no range on target, the last one was " + text)

    def spells(self, mind, gold=1000, still=""):
        """The page of Fire Damage at this Intelligence: (limits, page text). Without a number the hero stays as he is."""
        if mind:
            self.skill("intelligence", int(mind))
        self.purse(gold)
        self.use_altar(SPELLS, "VSpellMakingMenuViewModel")
        name = self.effect(("огн", "огон", "fire"))
        rng = self.far()
        page = self.ask(PAGE)
        said = [s for s in self.log(NAMES[0]) if "intelligence" in s][-1]
        top = dict(zip(("mind", "magnitude", "area", "duration"), map(int, re.findall(r"(?:intelligence|strength|area|duration) (\d+)", said))))
        bar = {k: int(m) for k, m in re.findall(r"(magnitude|area|duration) \w+ min=\S+ max=(\d+)", page)}
        assert all(bar[k] == top[k] for k in bar), f"the page has {bar}, the module says {top}"
        self.scroll(0, top["magnitude"])
        page = self.ask(PAGE)
        say("spells", mind, name, rng, page)
        if still:
            self.still(still, 1920)
        return top, page

    def limits(self, mind, still=""):
        top, page = self.spells(mind and int(mind), still=still)
        self.leave()
        return top, numbers(page)

    def buy(self, mind, gold, name):
        """The strongest fire spell for that purse. Answers (what the page asks, purse before, purse after, message)."""
        self.spells(int(mind), int(gold))
        self.okay()
        asked = self.ask(COST)
        self.still("spell_" + name, 1920)
        self.ask('FindFirstOf("VSpellMakingMenuViewModel"):RegisterSendClickedCreate(FText(arg)) return "create"', name)
        time.sleep(1.8)
        said = self.ask(MESSAGE)
        self.still("bought_" + name, 1920)
        self.leave()
        after = self.gold()
        say("buy", asked, "purse after", after, "«" + said + "»")
        return numbers(asked), after, said

    def made(self, kind=SPELL_KIND):
        """Forms of this kind made in this playthrough, read from outside."""
        return [f"{n:08x}" for n, _ in Forms(self.pid).created((kind,))]

    def damage(self, spell):
        """One cast at a target with 34464 health, what it loses."""
        before = int(re.findall(r"health=(-?\d+)", self.look())[0])
        self.console("SelectPlayerSpell " + spell)
        self.first_person()
        self.track("body", "Combat/IA_Game_Combat_Cast", 20, 24, 75)
        time.sleep(3.2)
        return before - int(re.findall(r"health=(-?\d+)", self.look())[0])

    def cast(self, spell):
        self.place()
        self.step(250)
        measure, ours = [self.damage(FIRE) for _ in range(2)], [self.damage(spell) for _ in range(2)]
        say("fire of 70 takes", measure, "the new spell takes", ours)
        return max(measure), max(ours)

    # -- the altar of enchanting -------------------------------------------------------------------------------------------
    def items(self):
        out = []
        for r in self.ask(ITEMS).splitlines():
            where, index, name, soul, kind, added = r.split("|")
            out.append(dict(list=where, index=int(index), name=name, soul=soul, kind=kind, added=added == "true"))
        return out

    def click(self, row):
        self.ask("FindFirstOf('VEnchantmentMenuViewModel'):RegisterSendClickOnItem(tonumber(arg)) return arg", str(row["index"]))
        time.sleep(1.2)

    def table(self):
        return self.ask(TABLE)

    def lay(self, thing, charge):
        """A thing and a gem of this charge on the altar. Answers the page."""
        if thing is SWORDS:  # the last one may have become an enchanted sword
            self.console(f"player.additem {SWORD} 1")
        self.use_altar(ENCHANTING, "VEnchantmentMenuViewModel")
        rows = self.items()
        say("altar", [(r["index"], r["name"], r["soul"], r["kind"]) for r in rows if r["list"] == "ItemsList"][:14])
        self.click(next(r for r in rows if r["list"] == "ItemsList" and any(w in r["name"].lower() for w in thing)))
        return self.put_gem(charge)

    def put_gem(self, charge):
        rows = self.items()
        gem = [r for r in rows if re.search(rf"(?<!\d){charge}/", r["soul"])]
        assert gem, f"no gem with {charge}: {[(r['name'], r['soul']) for r in rows if r['soul']]}"
        self.click(gem[0])
        page = self.table()
        say("gem", charge, gem[0]["name"], gem[0]["soul"], "·", page)
        return page

    def gem(self, mind, *charges):
        """E10, B6: the largest cost for each gem at this Intelligence."""
        for charge in charges:
            self.console(f"player.additem {GEMS[int(charge)]} 1")
        self.skill("intelligence", int(mind))
        self.lay(SWORDS, int(charges[0]))
        out = {}
        for charge in map(int, charges):
            # Another gem takes the effects off the altar, the line of the cost keeps the old numbers until an effect lies there again.
            if out:
                self.put_gem(charge)
            self.choose(FIRES)
            self.okay()
            page = self.table()
            out[charge] = numbers(page)["of"]
            say("limit", charge, page)
        self.still(f"gems_{mind}", 1920)
        self.leave()
        return out


    def choose(self, words):
        """An effect from the third page of the altar, its settings open."""
        rows = [r for r in self.items() if r["list"] == "EffectsList"]
        row = next((r for r in rows if any(w in r["name"].lower() for w in words)), None)
        assert row, f"no such effect: {[r['name'] for r in rows][:30]}"
        self.ask("FindFirstOf('VEnchantmentMenuViewModel'):RegisterSendClickOnAvailableEffectItem(tonumber(arg),false) return arg", str(row["index"]))
        time.sleep(1.4)
        self.keep(page="effect")
        return row["name"]

    def okay(self):
        self.ask('FindFirstOf("VEffectSettingsMenuViewModel"):RegisterSendClickedOk() return "ok"')
        self.keep(page="altar")
        time.sleep(1.4)

    def strong(self, limit_):
        """Full strength, and the longest time whose cost stays below the limit."""
        top = int(re.findall(r"strength (\d+)", "\n".join(self.log(NAMES[0])))[-1])
        self.scroll(0, top)
        low, high = 1, 240
        while low < high:
            middle = (low + high + 1) // 2
            self.scroll(2, middle)
            low, high = (middle, high) if numbers(self.ask(PAGE))["cast"] <= limit_ else (low, middle - 1)
        self.scroll(2, low)
        return f"{top} for {low} s", numbers(self.ask(PAGE))["cast"]

    def finish(self, name):
        from komp_live import scene
        self.say(scene.send("altarname", name))
        time.sleep(.6)
        self.say(scene.send("altarcreate", name))
        time.sleep(2)

    def ring(self, mind, *charges):
        """The fee of Fortify Attribute on a ring for each gem. Every gem needs the effect laid anew, a change of the gem takes it off."""
        for charge in charges:
            self.console(f"player.additem {GEMS[charge]} 1")
        self.console(f"player.additem {RING} 1")
        self.skill("intelligence", mind)
        self.purse(9000)
        self.lay(("кольц", "ring"), charges[0])
        out = {}
        for charge in charges:
            if out:
                self.put_gem(charge)
            self.choose(("характ", "атриб", "attrib"))
            self.okay()
            out[charge] = numbers(self.table())["fee"]
            say("ring", mind, charge, self.table())
        self.still(f"ring_{mind}", 1920)
        self.leave()
        return out

    def guard(self, case, step, *arguments):
        """One case. A broken step is written down, the page is left and the next case goes on, a dead game ends all."""
        try:
            return step(*arguments)
        except (AssertionError, RuntimeError, StopIteration, KeyError, IndexError, ValueError, TypeError) as e:
            if not session.running():
                raise
            self.note(case, False, "the step broke off:", type(e).__name__, str(e)[:260])
            if session.running():
                self.still("broken_" + re.sub(r"\W", "_", case), 1920)
            self.leave()

    # -- the cases ---------------------------------------------------------------------------------------------------------
    def b1(self):
        top, page = self.limits(100, "B1")
        self.note("B1", (top["magnitude"], top["area"], top["duration"], page["fee"]) == (200, 200, 240, 10), top, page)

    def b2(self):
        for mind in (30, 50, 150):
            top, page = self.limits(mind, f"B2_{mind}")
            want = [round(slider(mind)), round(slider(mind)), round(slider(mind) * 1.2)]
            full = int(page["cast"] * struct.unpack("<f", Forms(self.pid).read(Forms(self.pid).base + MULT, 4))[0])
            fee = 10 if top["mind"] >= 100 else max(10, full)  # below 100 a part of the way down
            got = [top["magnitude"], top["area"], top["duration"]]
            self.note(f"B2 at {mind}", all(abs(a - b) <= 1 for a, b in zip(got, want)) and abs(page["fee"] - fee) <= 1, got, "wanted", want, "fee", page["fee"], "the game's", full)

    def b4(self):
        before = self.made()
        asked, after, said = self.buy(100, 9, "Komp nine")
        self.note("B4", after == 9 and self.made() == before, "the page asks", asked["fee"], "purse after", after, "«" + said + "»")

    def b3(self):
        before = set(self.made())
        asked, after, said = self.buy(100, 10, "Komp fire")
        new = sorted(set(self.made()) - before)
        assert len(new) == 1, f"new spells {new}, purse {after}, «{said}»"
        self.facts["spell"] = new[0]
        seventy, ours = self.cast(new[0])
        self.note("B3", asked["fee"] == 10 and after == 0 and abs(ours / max(seventy, 1) - 200 / 70) < .15, "fee", asked["fee"], "purse after", after, "spell", new[0], "damage", ours, "beside", seventy, "for 70")

    def b7(self):
        """The shop itself is not opened here: its three places and the setting they read are compared with the game file."""
        import pefile
        forms = Forms(self.pid)
        with pefile.PE(str(GAME / "OblivionRemastered-Win64-Shipping.exe"), fast_load=True) as image:
            same = [forms.read(forms.base + at, 8) == image.get_data(at, 8) for at in SHOP]
            self.note("B7", all(same), "the three places of the shop as in the game file:", same, "setting", struct.unpack("<f", forms.read(forms.base + MULT, 4))[0])

    def b8(self):
        self.skill("intelligence", 100)
        self.console(f"player.additem {BREW} 1")
        self.console(f"player.equipitem {BREW}")
        time.sleep(1.5)
        mind = int(self.ask("return tostring(controller():K2_GetPawn().ActorValuesPairingComponent:GetIntModifiedActorValue(1))"))
        top, page = self.limits(0, "B8")
        self.note("B8", mind > 100 and abs(top["magnitude"] - slider(mind)) <= 1, "Intelligence", mind, top, "wanted", round(slider(mind)))

    def e10(self):
        for mind in (100, 50, 150):
            got = self.gem(mind, 1600, 1200, 800, 300, 150)
            want = {c: limit(c, mind) for c in got}
            self.note(f"E10 at {mind}", all(abs(got[c] - want[c]) <= 1 for c in got), got, "wanted", {c: round(v) for c, v in want.items()})
        self.skill("intelligence", 100)

    def b5(self):
        self.purse(10)
        before = set(self.made(WEAPON))
        self.console(f"player.additem {GEMS[1600]} 1")
        self.lay(SWORDS, 1600)
        name = self.choose(FIRES)
        points, cost = self.strong(limit(1600, 100))
        self.okay()
        table = numbers(self.table())
        self.still("B5_table", 1920)
        self.finish("Komp sword")
        self.still("B5_made", 1920)
        self.leave()
        purse, new = self.gold(), sorted(set(self.made(WEAPON)) - before)
        there = len(new) == 1
        self.facts["sword"] = new[0] if there else ""
        seconds = int(re.search(r"for (\d+) s", points)[1])  # the time grows by whole seconds: one more would be too much
        self.note("B5", table["of"] == 800 and table["cost"] <= 800 < table["cost"] * (seconds + 1) / seconds and table["fee"] == 10 and purse == 0 and there, name, points, "cost", table["cost"], "page", cost, "of", table["of"], "fee", table["fee"], "purse after", purse, "made", there)

    def e11(self):
        """The game asks 100 gold for a point of Fortify Attribute, at 50 this is the fee, at 100 the whole work costs 10."""
        game = self.ring(50, 1600, 800, 150)
        self.note("E11", game == {1600: 6100, 800: 3100, 150: 600}, game, "gold at 50, wanted 6100, 3100 and 600 for +61, +31 and +6")
        ours = self.ring(100, 1600, 150)
        self.note("E11 fee", set(ours.values()) == {10}, ours, "gold at 100, wanted 10")

    def e12(self):
        """A weapon whose cost is above the limit of its gem, and below the one of a grand gem."""
        self.console(f"player.additem {GEMS[800]} 1")
        self.purse(1000)
        self.lay(SWORDS, 800)
        self.choose(FIRES)
        self.strong(limit(1600, 100))
        self.okay()
        before = set(self.made(WEAPON))
        small = self.table()
        self.still("E12", 1920)
        self.guard("E12 create", self.finish, "Komp never")
        self.leave()
        self.note("E12", "over true" in small and set(self.made(WEAPON)) == before, small)

    def first(self):
        self.dress()
        for case, step in (("B1", self.b1), ("B2", self.b2), ("B4", self.b4), ("B3", self.b3), ("B7", self.b7), ("B8", self.b8), ("E10", self.e10), ("B5", self.b5),
                           ("E11", self.e11), ("E12", self.e12)):
            self.guard(case, step)
        self.note("B6", self.facts["cases"].get("E10 at 100", [False])[0], "a gem of 800 at Intelligence 100, see E10")
        from souls import Souls
        Souls.save(self)
        self.result_()

    def second(self):
        """B9: a cold start, nothing has been touched in this game."""
        self.dress()
        forms = Forms(self.pid)
        mine = {f"{f:08x}" for f, _ in forms.holds(forms.form(0x14))}
        spell, there = self.facts.get("spell"), self.facts.get("sword") in mine
        seventy, ours = self.cast(spell) if spell in self.made() else (70, 0)
        self.note("B9", there and abs(ours / seventy - 200 / 70) < .15, "the sword", there, "the spell", spell, "damage", ours, "beside", seventy, "for 70")
        self.result_()

    def result_(self):
        cases = self.facts["cases"]
        say("RESULT", sum(ok for ok, _ in cases.values()), "of", len(cases), "failed:", [n for n, (ok, _) in cases.items() if not ok])


def install(folders):
    for name, folder in zip(NAMES, folders):
        dll, log = PLUGINS / (name + ".dll"), PLUGINS / (name + ".log")
        if dll.exists():
            raise SystemExit(f"{dll.name} is there already")
        shutil.copy(Path(folder) / dll.name, dll)
        log.unlink(missing_ok=True)
        say("plugin in", name, digest(dll)[:12])


def start(run, altars, gems, saves=None):
    if session.running() or (RUNS / run).exists():
        raise SystemExit("the game runs or the run name is taken")
    install((altars, gems))
    session.start(RUNS / run, WHO, saves)


def stop(run):
    session.stop(RUNS / run)
    for name in NAMES:
        for suffix in (".dll", ".log"):
            path = PLUGINS / (name + suffix)
            if suffix == ".log" and path.exists():
                shutil.copy(path, RUNS / run / path.name)
            path.unlink(missing_ok=True)
    say("plugins out")


def go(run, altars, gems):
    """Every step is a process of its own, the remote refuses a second game in the process that spoke to the first one."""
    def step(*args):
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), *map(str, args)], check=True)

    a, b = run + "a", run + "b"
    with session.with_lock(WHO, "both altars, one start and one cold start", 30):
        step("start", a, altars, gems, STAND)
        step("first", a)
        step("stop", a)
        step("start", b, altars, gems, RUNS / a / "after/SaveGames")
        step("second", b)
        step("stop", b)
    say("DONE")


if __name__ == "__main__":
    action, *rest = sys.argv[1:] or ["help"]
    if action in ("go", "start", "stop"):
        dict(go=go, start=start, stop=stop)[action](*rest)
    elif action in ("first", "second") and rest:
        getattr(Altars(rest[0]), action)()
    elif action == "case" and len(rest) >= 2:
        print(getattr(Altars(rest[0]), rest[1])(*rest[2:]))
    else:
        raise SystemExit(__doc__)
