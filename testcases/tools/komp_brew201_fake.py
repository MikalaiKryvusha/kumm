"""The cases of komp_brew201.py against a window of numbers, without the game: komp_brew201_fake.py . The sound window passes, five windows with one fault each are found.
A check of the stand itself, no run in the game."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_brew201 as b


class Window(b.Brew):
    """The game as research 201 reads it. fault: one thing of it is another way."""

    def __init__(self, fault=""):
        self.bad, self.fault, self.skill, self.pts, self.bag, self.made, self.at, self.places, self.held = [], fault, 50, 7.0, {}, {}, 0, {}, False
        self.g = self
        self.pid = 0

    def still(self, *_): pass
    def points(self): return self.skill, 0.0, self.pts, 102.7

    def console(self, line):
        w = line.split()
        if w[0] == "player.setav" and w[1] == "alchemy": self.skill = int(w[2])
        if w[0] == "player.additem": self.bag[w[1]] = self.bag.get(w[1], 0) + int(w[2])
        if w[0] == "player.removeitem": self.bag.pop(w[1], None)
        if w[0] == "player.equipitem": self.places, self.held = {}, self.fault != "shut"

    def effect(self):
        for e, pair in b.PAIRS.items():
            if set(self.places.values()) == set(pair): return e

    def ask(self, body, arg=""):
        herbs = [h for h in self.bag if h != b.MORTAR]
        if body == b.READ:
            if not self.held: return "no window"
            e, rows = self.effect(), []
            if e:
                m, d, gold = b.expected(e, self.skill)
                if self.fault == "weak": d -= 1
                rows = [f"effect|{e} {m or ''} on {d} s|false", f"price|{gold}"]
            return "\n".join([*(rows or ["price|0"]), "tool|mortar|50.0", f"button|{'true' if e else 'false'}"])
        if body == b.PLACE: self.at = int(arg); return "asked"
        if body == b.LIST: return ";".join(f"{i} {self.bag[h]}" for i, h in enumerate(herbs))
        if body == b.TAKE: self.places[self.at] = herbs[int(arg)]; return "asked"
        if body == b.CREATE:
            for h in self.places.values(): self.bag[h] -= 1
            self.made[arg] = self.made.get(arg, 0) + (2 if self.skill >= 75 and self.fault != "one" else 1)
            if self.skill < 100: self.pts += 5 if self.fault != "twice" else 10
            return "asked"
        if body == b.BAG: return str(self.made.get(arg, 0))
        if body == b.HELD: return "false"
        return "asked"




class W(Window):
    worn=0; plus=0
    def console(self,line):
        w=line.split()
        for name,(pl,loc,plus) in b.RAISERS.items():
            if len(w)>1 and w[1]==b.number(pl,loc):
                if w[0]=="player.equipitem":
                    self.worn=plus; self.plus=plus if ("ability" in name)!=(self.fault=="counts") else 0
                if w[0]=="player.unequipitem": self.worn=self.plus=0
                return
        super().console(line)
    def ask(self,body,arg=""):
        keep=self.skill; self.skill=self.skill+self.plus
        try: return super().ask(body,arg)
        finally: self.skill=keep


said = []
b.time.sleep = lambda _: None
b.session.say = lambda *a: said.append(" ".join(map(str, a)))
b.skills.Game = lambda pid: None
for fault in ("", "weak", "twice", "one", "shut", "counts"):
    w = W(fault)
    said.clear()
    row = lambda _=None: dict(own=w.skill, magic=float(w.worn), script=0.0, damage=0.0, points=w.pts, price=102.7)
    b.skills.look = lambda _: (0, {"Alchemy": row()})
    w.stock()
    w.brew("A3", "REHE", 50, 1, (1, 2), 5)
    w.brew("B5", "INVI", 50, 1, (1, 2), 5)
    w.raised()
    w.brew("B6", "REHE", 100, 5, (10, 10), 0)
    print(fault or "sound", "->", w.bad)
