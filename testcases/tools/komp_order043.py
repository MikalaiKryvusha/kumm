"""Does a save of pack 0.4.2 keep its things when a plugin leaves the middle of the load order? Finding 6 of the 0.4.3 review.
[NOT-TESTED]

komp_order043.py make <run folder> <saves to start from> <folder for the new saves>    on a pack WITH «Difficulty Slider Fixed.esp»
komp_order043.py check <run folder> <those saves>                                      on the candidate, and as a control on the old pack

make puts three sabres into a chest that HouseBasements.esp places and four rings on the hero, then saves.
check loads that save, empties the same chest into the hero's pockets and clicks on a fifth ring.
Rings go on by a click in the open inventory, as a player does it, items come and go by the console.
The caller holds the machine lock. The installed load order says at which index each plugin stands, nothing is written by hand.
"""
import json
import os
from pathlib import Path
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "komp-combat"), str(HERE / "komp-texts")]
os.environ["KOMP_CALM"] = "1"
import komp_session as session  # noqa: E402

DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
SAVES = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames"
CELL, CHEST = "ICWaterfrontShackForSale", "0016FE"          # PCChestClutterLowerSame01, never respawns
SABRE, SABRES = "000055AB", "Хорошая стальная сабля"
RINGS, FIFTH = ("00038011", "00038012", "00038013", "00038014"), "00038015"
SETTLE = 47   # actions.lua refuses the console for 45 s after a journey
ITEMS = r"""
 local out={}
 for _,e in ipairs(inventory():GetInventory()) do
  local r=e:get()
  local ring=r.Type==1 and valid(r.Icon) and r.Icon:GetFName():ToString()=="T_ring"
  out[#out+1]=(r.bIsEquiped and "1" or "0").."\t"..(ring and "1" or "0").."\t"..r.Count.."\t"..r.Name:ToString()
 end
 return table.concat(out,"\n")
"""


def chest():
    order = [x.strip().lower() for x in (DATA / "Plugins.txt").read_text("utf-8-sig").splitlines() if x.strip()]
    session.say("plugins", len(order), "foreign slider", "difficulty slider fixed.esp" in order)
    return f"{order.index('housebasements.esp'):02X}{CHEST}"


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

    def items(self):
        """[(worn, ring, count, name)] from the open inventory"""
        self.texts.play()
        self.texts.open("Inventory")
        rows = [r.split("\t") for r in self.texts.ask(ITEMS).split("\n") if r.count("\t") == 3]
        if not rows:
            raise SystemExit("the inventory is empty or was not read")
        return [(w == "1", ring == "1", int(float(n)), name) for w, ring, n, name in rows]

    def rings(self, worn):
        return sorted(name for on, ring, _, name in self.items() if ring and on == worn)

    def click(self, name):
        self.send("wearring", name)
        time.sleep(2)

    def count(self, name):
        return sum(n for _, _, n, x in self.items() if x == name)


def make(run, start, out):
    ref, out = chest(), Path(out)
    if out.exists():
        raise SystemExit("the folder for the saves is there already")
    session.start(run, "kumm-space", start)
    hero = Hero(run)
    hero.console(*(f"player.removeitem {r} 9" for r in (*RINGS, FIFTH)), f"player.removeitem {SABRE} 99")
    for name in hero.rings(True):   # his own rings come off, the four of the test need the room
        hero.click(name)
    own = hero.rings(False)
    hero.texts.play()
    hero.send("kcscmd", "coc " + CELL)
    time.sleep(SETTLE)
    hero.console(f"{ref}.additem {SABRE} 3", *(f"player.additem {r} 1" for r in RINGS))
    new = [n for n in hero.rings(False) if n not in own]
    session.say("new rings", new)
    if len(new) != 4 or hero.count(SABRES):
        raise SystemExit("not four new rings, or a sabre in the pockets already")
    hero.items()
    for name in new:
        hero.click(name)
    worn = hero.rings(True)
    hero.texts.still("rings")
    session.say("worn", worn)
    if worn != sorted(new):
        raise SystemExit("not exactly these four rings are on")
    hero.texts.play()
    began = time.time()
    hero.send("quicksave")
    for _ in range(40):
        time.sleep(.5)
        saved = [p for p in SAVES.glob("quicksave*.sav") if p.stat().st_mtime > began]
        if saved and time.time() - saved[0].stat().st_mtime > 2:
            break
    else:
        raise SystemExit("no quicksave")
    out.mkdir(parents=True)
    # The list of saves goes along, so that Continue finds the quicksave. His other saves stay where they are.
    for file in (saved[0], SAVES / "saves_meta.sav", SAVES / "Save_Settings.sav"):
        shutil.copy2(file, out / file.name)
    (out / "expected.json").write_text(json.dumps({"rings": worn, "sabres": 3}, ensure_ascii=False), "utf-8")
    session.say("PASS made", ref, saved[0].name, saved[0].stat().st_size)
    session.stop(run)


def check(run, saves):
    ref, expected = chest(), json.loads((Path(saves) / "expected.json").read_text("utf-8"))
    session.start(run, "kumm-space", saves)
    hero, good = Hero(run), True

    def verdict(ok, *what):
        nonlocal good
        good = good and ok
        session.say("PASS" if ok else "FAIL", *what)
    worn, before = hero.rings(True), hero.count(SABRES)
    verdict(worn == expected["rings"], "the four rings are on after the load", worn)
    hero.console(f"{ref}.removeallitems player")
    time.sleep(1)
    got = hero.count(SABRES) - before
    verdict(got == expected["sabres"], f"sabres out of the chest {ref}:", got)
    spare = hero.rings(False)
    hero.console(f"player.additem {FIFTH} 1")
    fifth, = [n for n in hero.rings(False) if n not in spare]
    hero.click(fifth)
    session.say("on the screen", [r for r in hero.texts.screen("fifth_ring") if "кол" in r.lower() or "ring" in r.lower()][:8])
    verdict(hero.rings(True) == worn, "the fifth ring is refused:", fifth)
    session.stop(run)
    raise SystemExit(0 if good else 1)


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "make":
        make(*sys.argv[2:])
    elif len(sys.argv) == 4 and sys.argv[1] == "check":
        check(*sys.argv[2:])
    else:
        raise SystemExit(__doc__)
