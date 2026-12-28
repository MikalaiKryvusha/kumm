"""Interview 075 stand tests. No game, DLL, save, remote or installation access."""
from decimal import Decimal, ROUND_HALF_UP
import importlib.util
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

def load_driver():
    spec = importlib.util.spec_from_file_location("driver", Path(__file__).with_name("altars.py"))
    module = importlib.util.module_from_spec(spec)
    fake = dict(komp_session=SimpleNamespace(say=lambda *a: None), komp_forms=SimpleNamespace(Forms=None),
                cases=SimpleNamespace(VALUES={}), texts=SimpleNamespace(Texts=object, FACE=None))
    old = sys.path[:]
    try:
        with patch.dict(sys.modules, fake):
            spec.loader.exec_module(module)
    finally:
        sys.path[:] = old
    return module

a = load_driver()

def engine(stock, mind):
    if not stock:
        return 0
    return max(1, int((Decimal(stock) * 2500 / max(50, mind)**2).quantize(1, rounding=ROUND_HALF_UP)))

class Stand(a.Altars):
    """The driver places a real sequence of calls on this small model of the menu."""
    def __init__(self, fault=""):
        self.mind, self.wallet, self.current = 100, 0, "spell"
        self.state, self.facts, self.events = {}, {}, {}
        self.forms = {a.SPELL_KIND: {"old"}, a.WEAPON: set(), 0x16: set()}
        self.fault, self.said, self.jobs, self.names, self.stills = fault, "", [], [], []
        self.effective = None
        self.spent = []
        self.hero = 0

    def skill(self, name, value):
        self.mind = value
        self.effective = None

    def console(self, command):
        if command.startswith("player.removeitem " + a.GOLD):
            self.wallet = 0
        if command.startswith("player.additem " + a.GOLD):
            self.wallet += int(command.split()[-1])
        if command == "player.equipitem " + a.BREW:
            self.mind = 120
            if self.fault == "base bonus":
                self.effective = 100

    def use_altar(self, base, model):
        self.state["altar"] = base
        self.current, self.jobs, self.said = "spell", [], ""

    def lay(self, thing, charge):
        self.state["altar"] = a.ENCHANTING
        self.current = "sword" if thing is a.SWORDS else "ring"
        self.put_gem(charge)

    def put_gem(self, charge):
        self.charge = charge
        self.jobs = []

    def effect(self, words):
        kind = "fire" if "fire" in words else "shock"
        self.jobs.append([kind, 1, 1])
        return kind

    choose = effect

    def scroll(self, kind, value):
        self.jobs[-1][1 if kind == 0 else 2] = value

    def strong(self, cap):
        self.jobs[-1][1:] = [200, 11]
        return "200 for 11 s", 753

    def components(self):
        if self.current == "ring":
            return [{1600: 6100, 800: 3100, 150: 600}[self.charge]]
        if self.current == "sword":
            return [1506 if self.jobs[-1][1] == 200 else 206]
        return [54 if magnitude == 200 else 21 if kind == "fire" else 22 for kind, magnitude, sec in self.jobs]

    def quote_text(self):
        stock = self.components()
        mind = self.effective or self.mind
        fee = engine(sum(stock), mind)
        if self.fault == "separate":
            fee = sum(engine(x, mind) for x in stock)
        if self.fault == "old" and mind >= 100:
            fee = 10
        if self.fault == "floor" and self.current == "sword" and mind == 100:
            fee = sum(stock) // 4
        if self.fault == "stale ring" and self.current == "ring":
            fee = engine(6100, mind)
        if self.fault == "wrong short" and self.wallet == 13:
            fee -= 1
        purse = self.wallet + int(self.fault == "stale purse")
        cost = sum(stock) // (2 if self.current == "sword" else 3)
        return cost, fee, purse

    def table(self):
        cost, fee, purse = self.quote_text()
        cap = int(a.limit(self.charge, self.mind))
        power = self.charge if self.fault != "wrong gem" else 160
        return f"cost {cost} of {cap} over false | fee {fee} purse {purse} | uses 2 | gem Example power {power}"

    def visible_amounts(self):
        _, fee, purse = self.quote_text()
        return "Window.Price\t%d\nWindow.Wallet\t%d" % (fee + int(self.fault=="wrong display"),purse)

    def ring_reading(self, page, title=None):
        return dict(view=("altar","menu","model"), ring=title or "Gold ring", gem=str(self.charge),
                    power=self.charge, fee=page["fee"], wallet=page["purse"],
                    values={"Price":page["fee"],"Wallet":page["purse"]})

    def ask(self, code, arg=""):
        if code == 'return actions.widgets(arg)':
            return "Visible.Message\t"+self.said if self.fault != "stale notice" else ""
        if code == a.MESSAGE:
            return self.said
        if code in (a.PAGE, a.COST):
            cost, fee, purse = self.quote_text()
            if code == a.PAGE and self.fault == "preview":
                fee += 1
            return f"cast {cost} fee {fee} purse {purse}"
        if "GetIntModifiedActorValue" in code:
            return str(self.mind)
        if "RegisterSendClickedCreate" in code:
            self.create(arg, a.SPELL_KIND)
            return "create"
        raise AssertionError(code)

    def create(self, name, kind):
        self.names.append(name)
        _, fee, _ = self.quote_text()
        if self.wallet < fee:
            self.said = "Name already exists" if self.fault == "other refusal" else "У вас недостаточно золота."
            if self.fault == "short debit":
                self.wallet -= 1
            if self.fault == "short create":
                self.forms[kind].add(name)
            return
        self.spent.append(fee)
        self.wallet -= fee - int(self.fault == "wrong debit")
        self.forms[kind].add(name)
        if self.fault == "replace":
            self.forms[kind].discard("old")
        if self.fault == "duplicate":
            self.forms[kind].add("extra")

    def send(self, command, name):
        if command == "altarname":
            return "OK " + name
        assert command == "altarcreate"
        _, fee, gold = self.quote_text()
        self.create(name, a.WEAPON if self.current == "sword" else 0x16)
        return f"OK gold={gold} price={fee + int(self.fault == 'changed confirmation')}"

    def log(self, name):
        n = a.slider(self.mind)
        return [f"intelligence {self.mind}: strength {round(n)}, area {round(n)}, duration {round(n * 1.2)}"]

    def made(self, kind=a.SPELL_KIND):return list(self.forms[kind])
    def okay(self):pass
    def cast(self, spell):return 70, 200
    def far(self):return "on target"
    def gold(self):return self.wallet
    def still(self, label, width):self.stills.append(label)
    def say(self, *args):pass
    def note(self, label, result, *args):self.events[label] = result

    def leave(self):
        if self.fault == "cancel debit":
            self.wallet -= 1
        self.state.clear()

class Cases(unittest.TestCase):
    def setUp(self):
        sleeper=patch.object(a.time,"sleep",lambda _:None)
        sleeper.start()
        self.addCleanup(sleeper.stop)

    def execute(self, stand, case):
        with patch.dict(sys.modules,komp_live=SimpleNamespace(scene=stand)):
            getattr(stand, case)()

    def test_scale(self):
        for mind in (0, 1, 30, 49, 50, 51, 75, 99, 100, 120, 150, 300, 400, 2**31 - 1):
            for price in (0, 1, 2, 3, 10, 21, 54, 600, 1506, 3100, 6100, 9200, 2**31 - 1):
                self.assertEqual(a.fee75(price, mind), engine(price, mind))
        self.assertEqual(a.fee75(54, 100), 14)
        self.assertEqual(a.fee75(2+2, 100), 1)
        self.assertEqual(a.fee75(2, 100)*2, 2)
        for value in (True, None, -1, 10.1):
            with self.assertRaises(ValueError):a.fee75(value, 50)

    def test_whole_paths(self):
        s = Stand()
        for case in ("b1", "b2", "b4", "b3", "b3", "paired", "b8", "b5", "e11", "e10"):
            self.execute(s, case)
        self.assertTrue(all(s.events.values()),s.events)
        self.assertEqual(s.spent[:2], [14, 14])
        self.assertEqual(s.spent[-2:], [377, 1525])
        self.assertEqual(len(s.spent), 5)
        self.assertEqual(len(s.names), len(set(s.names)))
        self.assertTrue(s.facts["sword"] and s.facts["spell"])
        self.assertTrue({"B mixed", "B4", "E11", "E11 debit", "B5", "B8"} <= s.events.keys())

    def test_failures(self):
        for case, faults in {"paired":["separate","old","cancel debit","wrong debit"],
                             "b8":["base bonus"], "b4":["short debit","other refusal","short create","wrong short","stale notice"],
                             "b3":["duplicate","replace","preview","stale purse","wrong debit"],
                             "b5":["floor","wrong gem","changed confirmation","wrong debit","wrong display"],
                             "e11":["old","stale ring","wrong debit","changed confirmation"]}.items():
            for fault in faults:
                with self.subTest(case=case,fault=fault),self.assertRaises(ValueError):
                    self.execute(Stand(fault),case)

    def test_ambiguity(self):
        price = dict(fee=1525,purse=1525)
        for data in ("a\t1525","a\t1525\na\t1525","a\t0\nb\t1525","a\t1.525\nb\t1525"):
            with self.assertRaises(ValueError):a.visible75(data,price)
        self.assertEqual(len(a.visible75("a\t1\u00a0525\nb\t1,525",price)),2)
        with self.assertRaises(ValueError):a.numbers("cast 9 fee 10 fee 11 purse 5")
        for rows in ([(15,1),(15,10)],[(15,-1)],[(1,1)]*200):
            with patch.object(a,"Forms",return_value=SimpleNamespace(form=lambda n:n,holds=lambda f:rows)):
                with self.assertRaises(ValueError):a.Altars.gold(SimpleNamespace(pid=1))
        stock=dict(job=("fire",),fee=54,mind=50)
        for field,value in (("job",("shock",)),("mind",99),("fee",10)):
            wrong=dict(job=("fire",),fee=14,mind=100)
            wrong[field]=value
            with self.assertRaises(ValueError):a.same_job(stock,wrong,100)

if __name__=="__main__":unittest.main(verbosity=2)
