"""Does a save of pack 0.4.2 keep its things when a plugin leaves the middle of the load order? Finding 6 of the 0.4.3 review.

komp_order043.py make <run folder> <saves to start from> <folder for the new saves>    on a pack WITH «Difficulty Slider Fixed.esp»
komp_order043.py check <run folder> <those saves>                                      on the candidate, and as a control on the old pack
komp_order043.py compare <old save> <new save>                                         the second half of check, without the game

make takes the hero into a house of HouseBasements.esp and puts four rings on him, then saves. The game has filled the chests
of that house by then, and the save remembers them.
check loads that save, tries a fifth ring, saves once more and compares what both saves say about every thing of the plugins
that moved in the order: the same thing under the new number, with the same contents.
Rings go on by a click in the open inventory, as a player does it. A command for a thing in the world («4B0016FE.additem») does
nothing by this console, seen on 23 December 2026, so nothing is put into a chest by hand.
The caller holds the machine lock.
"""
import json
import os
from pathlib import Path
import shutil
import struct
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "komp-combat"), str(HERE / "komp-texts")]
os.environ["KOMP_CALM"] = "1"
import komp_session as session  # noqa: E402
from komp_save_changes import Save  # noqa: E402

SAVES = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames"
CELL, CHEST = "ICWaterfrontShackForSale", ("housebasements.esp", 0x16FE)   # PCChestClutterLowerSame01, never respawns
MOVED = ("housebasements.esp", "unlimitedringsredux.esp", "unlimitedshopinvestmentsuorp.esp")
RINGS, FIFTH = ("00038011", "00038012", "00038013", "00038014"), "00038015"
PLACED, CONTENTS = 0x31, 0x08000000   # the kind of a thing in the world, and the mark of its record that an inventory is in it
SETTLE = 47   # actions.lua refuses the console for 45 s after a journey
ITEMS = r"""
 local out={}
 for _,e in ipairs(inventory():GetInventory()) do
  local r=e:get()
  local ring=r.Type==1 and valid(r.Icon) and r.Icon:GetFName():ToString()=="T_ring"
  if ring then out[#out+1]=(r.bIsEquiped and "1" or "0").."\t"..r.Name:ToString() end
 end
 return #out>0 and table.concat(out,"\n") or "none"
"""


class Hero:
    def __init__(self, run):
        from komp_live import scene
        from texts import Texts
        self.texts, self.scene = Texts(str(run)), scene

    def send(self, action, line=""):
        answer = self.scene.send(action, line)
        session.say(action, line, "->", answer[:160].replace("\n", " | "))
        if not answer.startswith("OK"):
            raise SystemExit("refused: " + answer)

    def console(self, *lines):
        self.texts.play()
        for line in lines:
            self.send("kcscmd", line)
            time.sleep(.5)

    def rings(self, worn):
        self.texts.play()
        self.texts.open("Inventory")
        rows = [r.split("\t") for r in self.texts.ask(ITEMS).split("\n") if "\t" in r]
        return sorted(name for on, name in rows if (on == "1") == worn)

    def click(self, name):
        self.send("wearring", name)
        time.sleep(2)

    def save(self, out):
        """A quicksave of its own folder, with the list of saves, so that Continue finds it. His other saves stay where they are."""
        self.texts.play()
        began = time.time()
        self.send("quicksave")
        for _ in range(40):
            time.sleep(.5)
            made = [p for p in SAVES.glob("quicksave*.sav") if p.stat().st_mtime > began]
            if made and time.time() - made[0].stat().st_mtime > 2:
                break
        else:
            raise SystemExit("no quicksave")
        out.mkdir(parents=True)
        for file in (made[0], SAVES / "saves_meta.sav", SAVES / "Save_Settings.sav"):
            shutil.copy2(file, out / file.name)
        return out / made[0].name


def read(path):
    """{(plugin, number inside it): (kind, flags, data)} of the moved plugins, and the names of all forms the data point at"""
    save = Save(path)
    names = [p.lower() for p in save.plugins]
    many = struct.unpack_from("<I", save.b, save.table)[0]
    forms = struct.unpack_from(f"<{many}I", save.b, save.table + 4)

    def named(form):
        top = form >> 24
        return ("save" if top == 0xFF else names[top] if top < len(names) else "?"), form & 0xFFFFFF
    things = {named(f): (kind, flags, data) for f, kind, flags, data in save.changes() if named(f)[0] in MOVED}
    session.say(Path(path).name, "plugins", len(names), *(f"{p} at {names.index(p):02X}" for p in MOVED))
    return things, lambda i: named(forms[i]) if i < many else None


def same(old, new, name_old, name_new):
    """Equal bytes, or another number that points at the same thing. Returns the things that are pointed at, None when unequal."""
    if old[:2] != new[:2] or len(old[2]) != len(new[2]):
        return None
    a, b, at, found = old[2], new[2], 0, []
    while at < len(a):
        if a[at] == b[at]:
            at += 1
            continue
        for start in range(max(0, at - 3), at + 1):
            if start + 4 <= len(a):
                x, y = (struct.unpack_from("<I", d, start)[0] for d in (a, b))
                if name_old(x) and name_old(x) == name_new(y):
                    found.append(name_old(x))
                    at = start + 4
                    break
        else:
            return None
    return found


def contents(record, named):
    """What lies in a chest: [(thing, the rest of its entry)], sorted. The game turns the list round with every load. Entries of
    20 bytes are single things without marks of their own, another length is not read and gives None."""
    kind, flags, data = record
    if not flags & CONTENTS or (len(data) - 6) % 20:
        return None
    return sorted((named(struct.unpack_from("<I", data, i)[0]), data[i + 4:i + 20].hex()) for i in range(6, len(data), 20))


def compare(old, new):
    (a, name_a), (b, name_b) = read(old), read(new)
    lost, fresh = sorted(a.keys() - b.keys()), sorted(b.keys() - a.keys())
    chests, still, moved, wrong = 0, 0, [], []
    for k in sorted(a.keys() & b.keys()):
        x, y = a[k], b[k]
        if x[0] == PLACED and x[1] & CONTENTS:
            chests += 1
            inside = contents(x, name_a)
            # A list this script cannot read has to be equal as it stands.
            if inside != contents(y, name_b) or inside is None and same(x, y, name_a, name_b) is None:
                wrong.append(k)
        elif same(x, y, name_a, name_b) is not None:
            still += 1
        elif x[:2] == y[:2] and len(x[2]) == len(y[2]):   # the last digit of a turn, the clock of an idle animation
            moved.append(k)
        else:
            wrong.append(k)
    session.say("things of the moved plugins", len(a), "· lost", lost, "· new", fresh)
    session.say("chests with the same contents", chests - sum(1 for k in wrong if a[k][0] == PLACED and a[k][1] & CONTENTS), "of", chests, "· equal", still,
                "· the same with another place or animation", len(moved), "· wrong", wrong)
    session.say("the chest", CHEST, contents(b[CHEST], name_b) if CHEST in b else "is gone")
    return CHEST in a and bool(chests) and not lost and not wrong


def make(run, start, out):
    out = Path(out)
    if out.exists():
        raise SystemExit("the folder for the saves is there already")
    session.start(run, "kumm-space", start)
    hero = Hero(run)
    hero.console(*(f"player.removeitem {r} 9" for r in (*RINGS, FIFTH)))
    for name in hero.rings(True):   # his own rings come off, the four of the test need the room
        hero.click(name)
    own = hero.rings(False)
    hero.texts.play()
    hero.send("kcscmd", "coc " + CELL)
    time.sleep(SETTLE)
    hero.console(*(f"player.additem {r} 1" for r in RINGS))
    new = [n for n in hero.rings(False) if n not in own]
    if len(new) != 4:
        raise SystemExit(f"not four new rings: {new}")
    for name in new:
        hero.click(name)
    worn = hero.rings(True)
    if worn != sorted(new):
        raise SystemExit(f"not exactly these four rings are on: {worn}")
    file = hero.save(out)
    (out / "expected.json").write_text(json.dumps({"rings": worn}, ensure_ascii=False), "utf-8")
    session.say("PASS made", file, "the chest is in it", CHEST in read(file)[0])
    session.stop(run)


def check(run, saves):
    saves = Path(saves)
    expected = json.loads((saves / "expected.json").read_text("utf-8"))
    session.start(run, "kumm-space", saves)
    hero, good = Hero(run), []

    def verdict(ok, *what):
        good.append(ok)
        session.say("PASS" if ok else "FAIL", *what)
    again = hero.save(Path(str(run) + "_save"))   # before anything is touched
    verdict(compare(saves / again.name, again), "every thing of the moved plugins is the same after the load")
    worn = hero.rings(True)
    verdict(worn == expected["rings"], "the four rings are on", worn)
    spare = hero.rings(False)
    hero.console(f"player.additem {FIFTH} 1")
    fifth, = [n for n in hero.rings(False) if n not in spare]
    hero.click(fifth)
    verdict(hero.rings(True) == worn, "the fifth ring is refused:", fifth)
    session.stop(run)
    raise SystemExit(0 if all(good) else 1)


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "make":
        make(*sys.argv[2:])
    elif len(sys.argv) == 4 and sys.argv[1] in ("check", "compare"):
        check(*sys.argv[2:]) if sys.argv[1] == "check" else session.say("PASS" if compare(*sys.argv[2:]) else "FAIL")
    else:
        raise SystemExit(__doc__)
