"""Gameplay checks for interview 075 and both altars. [NOT-TESTED] in game on this revision.
Historical cases B1 to B9 and E10 to E12 remain controls, not evidence for the new prices.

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
import struct
import subprocess
import sys
import time
import uuid

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
ROOT = TOOLS.parents[1]
sys.path[:0] = [str(HERE), str(TOOLS), str(TOOLS / "komp-combat"), str(TOOLS / "komp-texts")]
import komp_session as session  # noqa: E402
import trial_files  # noqa: E402
import ring75  # noqa: E402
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
    pairs = re.findall(r"\b(cast|fee|purse|cost|of|uses|power) (-?\d+)\b", text)
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Ambiguous prices or costs")
    return {k: int(v) for k, v in pairs}


def fee75(stock, mind):
    """Integer oracle for a complete stock job. No reconstruction from displayed magicka."""
    if type(stock) is not int or stock < 0 or type(mind) is not int:
        raise ValueError("Unmeasured stock fee or Intelligence")
    if stock == 0:
        return 0
    denominator = max(50, mind) ** 2
    return max(1, (stock * 5000 + denominator) // (2 * denominator))


def same_job(stock, page, mind):
    if not stock["job"] or stock["job"] != page["job"] or stock["mind"] != 50 or page["mind"] != mind:
        raise ValueError("Different recipe or effective Intelligence")
    if stock["fee"] <= 0 or page["fee"] != fee75(stock["fee"], mind):
        raise ValueError(f"Bad complete price at {mind}: {stock} -> {page}")


def receipt75(page, wallet, left, before, after, outcome):
    if any(type(n) is not int or n < 0 for n in (wallet, left, page["purse"], page["fee"])):
        raise ValueError("Unmeasured price or wallet")
    price = page["fee"]
    if not price or page["purse"] != wallet or outcome not in ("short", "buy", "cancel"):
        raise ValueError("Wrong displayed balance or outcome")
    if outcome == "buy":
        if wallet != price or left != 0 or not before < after or len(after - before) != 1:
            raise ValueError("Purchase did not consume the exact price and create one form")
        return next(iter(after - before))
    if (outcome == "short" and wallet != price - 1) or left != wallet or before != after:
        raise ValueError("Declined job changed the purse or created a form")
    return None


def fresh_name(kind):
    return "K" + kind + uuid.uuid4().hex[:10]


def visible75(rows, page):
    """Two equal values need two text widgets. Retain the paths for independent caption review."""
    values = {}
    for row in rows.splitlines():
        path, sep, text = row.partition("\t")
        if not sep or not re.fullmatch(r"[0-9]+(?:[ ,\u00a0\u202f][0-9]{3})*", text.strip()):
            continue
        if not path or path in values:
            raise ValueError("Duplicate or unknown displayed amount")
        values[path] = int(re.sub(r"\D", "", text))
    if not any(k != n and price == page["fee"] and balance == page["purse"]
               for k, price in values.items() for n, balance in values.items()):
        raise ValueError("Missing distinct visible price and wallet. Inspect the captured frame")
    return values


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
        rows = forms.holds(forms.form(0x14))
        amounts = [n for k, n in rows if k == 15]
        if len(rows) >= 200 or len(amounts) > 1 or any(type(n) is not int or n < 0 for n in amounts):
            raise ValueError("Ambiguous purse")
        return amounts[0] if amounts else 0

    def purse(self, gold):
        if type(gold) is not int or gold < 0:
            raise ValueError("Bad setup balance")
        self.console(f"player.removeitem {GOLD} 9999999")
        if gold:
            self.console(f"player.additem {GOLD} {gold}")
        if self.gold() != gold:
            raise ValueError("Unconfirmed starting balance")

    def current_mind(self):
        return int(self.ask("return tostring(controller():K2_GetPawn().ActorValuesPairingComponent:GetIntModifiedActorValue(1))"))

    def visible_amounts(self):
        menu = "SpellMakingMenu" if self.state["altar"] == SPELLS else "EnchantmentMenu"
        return self.ask('return actions.widgets(arg)', "WBP_ModernMenu_" + menu)

    def quote(self, text, mind, wallet, label):
        """Read the actual model twice and retain a frame for the displayed number."""
        page = numbers(text)
        rows = self.visible_amounts()
        self.still(label, 1920)
        second = numbers(self.ask(COST) if self.state["altar"] == SPELLS else self.table())
        if self.current_mind() != mind or self.gold() != wallet or page != second or page["purse"] != wallet or page["fee"] <= 0:
            raise ValueError(f"Unsettled quote at {mind} with {wallet} gold: {page}, {second}")
        say("QUOTE", label, mind, page, "visible candidates", visible75(rows, page))
        return page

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

    def buy(self, mind, gold, name, expected=None):
        """Refuse a changed quote before the single Create action."""
        top, preview = self.spells(int(mind), int(gold))
        self.okay()
        page = self.quote(self.ask(COST), int(mind), int(gold), "spell_" + name)
        if top["mind"] != int(mind) or numbers(preview)["fee"] != page["fee"] or (expected is not None and page != expected):
            raise ValueError("Effect preview, final fee or wallet changed")
        self.ask('FindFirstOf("VSpellMakingMenuViewModel"):RegisterSendClickedCreate(FText(arg)) return "create"', name)
        time.sleep(1.8)
        said = self.ask(MESSAGE)
        self.still("bought_" + name, 1920)
        if int(gold) < page["fee"]:
            messages = self.ask('return actions.widgets(arg)', said.strip()[:24]) if said.strip() else ""
            if not any(row.partition("\t")[2].strip() == said.strip() for row in messages.splitlines()):
                raise ValueError("Unseen refusal")
        self.leave()
        after = self.gold()
        say("buy", page, "purse after", after, "«" + said + "»")
        return page, after, said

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
        choices = [r for r in rows if r["list"] == "ItemsList" and any(w in r["name"].lower() for w in thing)]
        if thing == ("кольц", "ring") and len(choices) != 1:
            raise ValueError("Ambiguous ring row")
        self.ring_label = choices[0]["name"]
        self.click(choices[0])
        return self.put_gem(charge)

    def put_gem(self, charge):
        rows = self.items()
        gem = [r for r in rows if re.search(rf"(?<!\d){charge}/", r["soul"])]
        assert gem, f"no gem with {charge}: {[(r['name'], r['soul']) for r in rows if r['soul']]}"
        self.gem_label = gem[0]["name"]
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

    def ring_reading(self, page, title=None):
        return ring75.snapshot(self.ask(ring75.PROBE), title or self.ring_label, self.gem_label, page)

    def finish(self, name, expected=None, roles=None):
        from komp_live import scene
        self.say(scene.send("altarname", name))
        time.sleep(.6)
        if expected is not None:
            current = numbers(self.table())
            if current != expected or self.gold() != current["purse"] or self.current_mind() != 100:
                raise ValueError("Enchantment price changed while entering the name")
        if roles is not None:
            current_view = self.ring_reading(expected, name)
            ring75.verify(roles, current_view)
            if current_view["view"] != self.paid_view:
                raise ValueError("Different menu after naming")
        result = scene.send("altarcreate", name)
        self.say(result)
        if expected is not None and result != f"OK gold={expected['purse']} price={expected['fee']}":
            raise ValueError(f"Unconfirmed dispatch price: {result}")
        time.sleep(2)

    def ring(self, mind, *charges, readings=None, wallet=9000):
        """One constant effect per gem. Read the actual gem and compare the effect and total."""
        for charge in charges:
            self.console(f"player.additem {GEMS[charge]} 1")
        self.console(f"player.additem {RING} 1")
        self.skill("intelligence", mind)
        self.purse(wallet)
        self.lay(("кольц", "ring"), charges[0])
        out = {}
        for charge in charges:
            if out:
                self.put_gem(charge)
            effect = self.choose(("характ", "атриб", "attrib"))
            preview = numbers(self.ask(PAGE))
            self.okay()
            table = self.quote(self.table(), mind, wallet, fresh_name("ring"))
            if readings is not None:
                readings.append(self.ring_reading(table))
            if table["power"] != charge or table["fee"] != preview["fee"]:
                raise ValueError(f"Wrong gem or changed ring preview: {preview}, {table}")
            out[charge] = table["fee"]
            say("ring", mind, effect, charge, table)
        self.leave()
        if self.gold() != wallet:
            raise ValueError("Ring preview charged gold")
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
        self.note("B1", (top["mind"], top["magnitude"], top["area"], top["duration"]) == (100, 200, 200, 240)
                  and page["fee"] > 0 and page["purse"] == 1000, top, page)

    def b2(self):
        for mind in (30, 50, 51, 150):
            top, page = self.limits(mind, f"B2_{mind}")
            want = [round(slider(mind)), round(slider(mind)), round(slider(mind) * 1.2)]
            got = [top["magnitude"], top["area"], top["duration"]]
            self.note(f"B2 at {mind}", top["mind"] == mind and all(abs(a - b) <= 1 for a, b in zip(got, want))
                      and page["fee"] > 0 and page["purse"] == 1000, got, "wanted", want, "preview", page)

    def fire_purchase(self, outcome):
        before = set(self.made())
        top, preview = self.spells(100, 9000)
        self.okay()
        first = self.quote(self.ask(COST), 100, 9000, fresh_name("preview"))
        self.leave()
        receipt75(first, 9000, self.gold(), before, set(self.made()), "cancel")
        if top["mind"] != 100 or top["magnitude"] != 200 or numbers(preview)["fee"] != first["fee"]:
            raise ValueError("Wrong fire spell or effect preview")
        wallet = first["fee"] - int(outcome == "short")
        page, left, said = self.buy(100, wallet, fresh_name("fire"), dict(first, purse=wallet))
        created = receipt75(page, wallet, left, before, set(self.made()), outcome)
        if outcome == "short" and not any(word in said.casefold() for word in ("недостаточно золота", "not enough gold", "do not have enough gold")):
            raise ValueError("Missing or unrelated refusal: " + said)
        return page, left, said, created

    def b4(self):
        page, left, said, _ = self.fire_purchase("short")
        self.note("B4", left == page["fee"] - 1, page, "after", left, said)

    def b3(self):
        page, left, _, spell = self.fire_purchase("buy")
        self.facts["spell"] = spell
        seventy, ours = self.cast(spell)
        self.note("B3", seventy > 0 and abs(ours / seventy - 200 / 70) < .15,
                  page, "after", left, "spell", spell, "damage", ours, "beside", seventy, "for 70")

    def b7(self):
        """The shop itself is not opened here: its three places and the setting they read are compared with the game file."""
        import pefile
        forms = Forms(self.pid)
        with pefile.PE(str(GAME / "OblivionRemastered-Win64-Shipping.exe"), fast_load=True) as image:
            same = [forms.read(forms.base + at, 8) == image.get_data(at, 8) for at in SHOP]
            self.note("B7", all(same), "the three places of the shop as in the game file:", same, "setting", struct.unpack("<f", forms.read(forms.base + MULT, 4))[0])

    def spell_sample(self, mind, effects, bonus=False, pay=None):
        """Use the same settings on both sides of 50. Never reconstruct a price from cast cost."""
        if not bonus:
            self.skill("intelligence", mind)
        before = set(self.made())
        wallet = 9000 if pay is None else pay["fee"]
        self.purse(wallet)
        self.use_altar(SPELLS, "VSpellMakingMenuViewModel")
        recipe = []
        for words in effects:
            name = self.effect(words)
            target = self.far()
            self.scroll(0, 60)
            self.scroll(2, 2)
            effect = numbers(self.ask(PAGE))
            self.okay()
            subtotal = numbers(self.ask(COST))
            if recipe and (subtotal["cast"] <= recipe[-1][-1] or name in [x[0] for x in recipe]):
                raise ValueError("Second effect did not enter the job")
            if not recipe and effect["fee"] != subtotal["fee"]:
                raise ValueError("Spell preview differs from the quote")
            recipe.append((name, target, 60, 2, subtotal["cast"]))
        page = self.quote(self.ask(COST), mind, wallet, fresh_name("job"))
        result = dict(mind=mind, fee=page["fee"], job=recipe)
        if pay is not None:
            if result != pay:
                raise ValueError("The exact-price job differs from the accepted preview")
            self.ask('FindFirstOf("VSpellMakingMenuViewModel"):RegisterSendClickedCreate(FText(arg)) return "create"', fresh_name("mix"))
            time.sleep(1.8)
        self.leave()
        receipt75(page, wallet, self.gold(), before, set(self.made()), "buy" if pay is not None else "cancel")
        return result

    def paired(self):
        # The shock spell is the control used by komp-souls/souls.py.
        self.console("player.addspell 000C48A7")
        shock = ("электр", "молн", "shock")
        recipes = ((FIRES,), (shock,), (FIRES, shock))
        baseline = [self.spell_sample(50, recipe) for recipe in recipes]
        observations = []
        for mind in (100, 100):
            for stock, recipe in zip(baseline, recipes):
                page = self.spell_sample(mind, recipe)
                same_job(stock, page, mind)
                observations.append(page)
        # Find a case in which separately rounding the two prices produces a different answer.
        a, b, whole = (x["fee"] for x in baseline)
        if whole <= max(a, b):
            raise ValueError("Combined fee not independently established")
        witness = next((i for i in range(51, 151) if fee75(a, i) + fee75(b, i) != fee75(whole, i)), None)
        if witness is None:
            raise ValueError("No discriminating mixed-effect case")
        mixed = self.spell_sample(witness, recipes[-1])
        same_job(baseline[-1], mixed, witness)
        if observations[:3] != observations[3:]:
            raise ValueError("Repeated previews differ")
        self.spell_sample(witness, recipes[-1], pay=mixed)
        self.note("B mixed", mixed["fee"] != fee75(a, witness) + fee75(b, witness), baseline, observations, mixed,
                  "separate", fee75(a, witness) + fee75(b, witness))

    def b8(self):
        stock = self.spell_sample(50, (FIRES,))
        self.skill("intelligence", 100)
        self.console(f"player.additem {BREW} 1")
        self.console(f"player.equipitem {BREW}")
        time.sleep(1.5)
        mind = self.current_mind()
        if mind <= 100:
            raise ValueError("Missing current Intelligence bonus")
        active = self.spell_sample(mind, (FIRES,), bonus=True)
        same_job(stock, active, mind)
        top, page = self.limits(0, "B8")
        self.note("B8", top["mind"] == mind and abs(top["magnitude"] - slider(mind)) <= 1,
                  "Intelligence", mind, top, "wanted", round(slider(mind)), stock, active)

    def e10(self):
        for mind in (100, 50, 150):
            got = self.gem(mind, 1600, 1200, 800, 300, 150)
            want = {c: limit(c, mind) for c in got}
            self.note(f"E10 at {mind}", all(abs(got[c] - want[c]) <= 1 for c in got), got, "wanted", {c: round(v) for c, v in want.items()})
        self.skill("intelligence", 100)

    def weapon_page(self, wallet, mind, strong):
        self.skill("intelligence", mind)
        self.purse(wallet)
        self.console(f"player.additem {GEMS[1600]} 1")
        self.lay(SWORDS, 1600)
        name = self.choose(FIRES)
        if strong:
            points, cost = self.strong(limit(1600, mind))
        else:
            self.scroll(0, 60)
            self.scroll(2, 2)
            points, cost = "60 for 2 s", numbers(self.ask(PAGE))["cast"]
        preview = numbers(self.ask(PAGE))
        self.okay()
        text = self.table()
        table = self.quote(text, mind, wallet, fresh_name("sword"))
        if ("over false" not in text or table["power"] != 1600 or table["fee"] != preview["fee"]
                or table["cost"] != cost or abs(table["of"] - limit(1600, mind)) > 1):
            raise ValueError(f"Wrong weapon, gem, preview or capacity: {preview}, {table}")
        return dict(mind=mind, job=(name, points, cost, table["power"]), fee=table["fee"], table=table)

    def weapon_cancel(self, mind, strong=False, wallet=9000):
        before = set(self.made(WEAPON))
        job = self.weapon_page(wallet, mind, strong)
        self.leave()
        receipt75(job["table"], wallet, self.gold(), before, set(self.made(WEAPON)), "cancel")
        return job

    def b5(self):
        stock = self.weapon_cancel(50)
        same_job(stock, self.weapon_cancel(100), 100)
        preview = self.weapon_cancel(100, True)
        price = preview["fee"]
        # The private remote refuses a low purse before dispatch. This measures a preview only.
        short = self.weapon_cancel(100, True, price - 1)
        if short["job"] != preview["job"] or short["fee"] != price:
            raise ValueError("Weapon quote depends on wallet")
        before = set(self.made(WEAPON))
        paid = self.weapon_page(price, 100, True)
        if paid["job"] != preview["job"] or paid["fee"] != price:
            raise ValueError("Changed weapon before consent")
        self.finish(fresh_name("sword"), paid["table"])
        self.still("B5_made", 1920)
        self.leave()
        self.facts["sword"] = receipt75(paid["table"], price, self.gold(), before, set(self.made(WEAPON)), "buy")
        seconds = int(re.search(r"for (\d+) s", paid["job"][1])[1])
        table = paid["table"]
        self.note("B5", table["of"] == 800 and table["cost"] <= 800 < table["cost"] * (seconds + 1) / seconds,
                  stock, paid, "one short, cancelled preview only", short, "after", self.gold())

    def e11(self):
        groups = [[], [], []]
        stock = self.ring(50, 1600, 800, 150, readings=groups[0])
        if stock != {1600: 6100, 800: 3100, 150: 600}:
            raise ValueError(f"Unexpected constant-effect baseline: {stock}")
        want = {charge: fee75(price, 100) for charge, price in stock.items()}
        first = self.ring(100, 1600, 800, 150, readings=groups[1], wallet=8301)
        repeat = self.ring(100, 150, 800, 1600, readings=groups[2], wallet=7311)
        roles = ring75.calibrate(groups)
        say("E11 visible price and wallet fields", roles)
        self.note("E11", first == repeat == want, "stock", stock, "expected", want, first, repeat)
        if first != want or repeat != want:
            raise ValueError("Wrong or unstable ring price")
        self.purse(want[1600])
        self.console(f"player.additem {GEMS[1600]} 1")
        self.console(f"player.additem {RING} 1")
        before = set(self.made(0x16))
        self.lay(("кольц", "ring"), 1600)
        self.choose(("характ", "атриб", "attrib"))
        self.okay()
        paid = self.quote(self.table(), 100, want[1600], fresh_name("ring"))
        if paid["fee"] != want[1600] or paid["power"] != 1600:
            raise ValueError("Wrong ring or changed price")
        reading = self.ring_reading(paid)
        ring75.verify(roles, reading)
        if reading["ring"] != groups[0][0]["ring"] or reading["gem"] != groups[0][0]["gem"]:
            raise ValueError("Final ring or gem differs from the preview")
        self.paid_view = reading["view"]
        self.finish(fresh_name("ring"), paid, roles)
        self.leave()
        created = receipt75(paid, want[1600], self.gold(), before, set(self.made(0x16)), "buy")
        self.note("E11 debit", bool(created), paid, "ring", created, "after", self.gold())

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
        for case, step in (("B1", self.b1), ("B2", self.b2), ("B mixed", self.paired), ("B4", self.b4),
                           ("B3", self.b3), ("B7", self.b7), ("B8", self.b8), ("E10", self.e10), ("B5", self.b5),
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


def start(run, altars, gems, saves=None):
    trial_files.start_plugins(session, RUNS, run, WHO, PLUGINS, NAMES, (altars, gems), saves)


def stop(run, *, bare=False):
    trial_files.stop_plugins(session, RUNS, run, WHO, PLUGINS, NAMES, bare=bare)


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
