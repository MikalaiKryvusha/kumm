"""Wear of soul gems in the running game, TC_komp_souls101 E1 to E9. The game comes from souls.py start <run> <folder with the DLL>.

  wear.py <run folder> ready            the hero of souls.py, a grand gem, the claymore 000149E6 (4240 charge) in the hand
  wear.py <run folder> fill <n>         n rats into the gem, 150 each
  wear.py <run folder> drain <n>        n blows at a man who survives them, about 110 charge each
  wear.py <run folder> window <gem>     the recharge window of the gem of that name: its texts and a still
  wear.py <run folder> charge           R in the open window, then what the plugin wrote and what the gem says now
  wear.py <run folder> gems             rows of the inventory with «камень» or «звезда», the details page beside them

The number of the gem has to stand in the window, the row and the details (E2). [NOT-TESTED]
"""
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "komp-combat"), str(HERE.parent / "komp-texts")]
from souls import GRAND, RAT, Souls  # noqa: E402
from texts import Texts  # noqa: E402

CLAYMORE = "000149E6"
CLICK = r"""
 local hit
 for _,e in ipairs(inventory():GetInventory()) do
  local r=e:get() if r.Name:ToString()==arg then hit=r.InventoryIndex end
 end
 if not hit then return "no row" end
 inventory():RegisterSendClickOnItemHandler(hit) return "clicked "..hit
"""
FIELDS = r"""
 local out={}
 for _,e in ipairs(inventory():GetInventory()) do
  local r=e:get() local n=r.Name:ToString()
  if n:find("камень душ") or n:find("Звезда") or n:lower():find("soul gem") then out[#out+1]=n.." x"..r.Count end
 end
 return table.concat(out," | ")
"""


class Wear(Texts):
    def __init__(self, run):
        super().__init__(run)
        self.souls = Souls(str(self.run))

    def ready_up(self):
        self.souls.dress()
        for line in (f"player.additem {GRAND} 1", f"player.additem {CLAYMORE} 1", "player.setav blade 100", f"player.equipitem {CLAYMORE}"):
            self.console(line)

    def fill(self, n):
        for _ in range(int(n)):
            self.souls.trap(RAT)

    def drain(self, n):
        self.place(distance=200)
        self.console("player.equipitem " + CLAYMORE)
        self.step(110, "front")
        self.first_person()
        for _ in range(int(n)):
            self.track("body", "Combat/IA_Game_Combat_Attack", 5, 9, 50)
            time.sleep(1.6)
        self.say(self.look())

    def window(self, gem):
        self.play()
        self.open("Inventory")
        self.say(self.ask(FIELDS))
        self.say(self.ask(CLICK, gem))
        time.sleep(1.5)
        self.say("window", [r for r in self.screen("E_window") if any(w in r for w in ("/", "Заключ", "Contain", "душ", "+", "LOC_"))])

    def charge(self):
        self.key(0x52)
        time.sleep(1.5)
        self.souls.line()
        self.say("after", [r for r in self.screen("E_after") if any(w in r for w in ("/", "Заключ", "душ", "LOC_"))])

    def gems(self):
        self.play()
        self.open("Inventory")
        self.say(self.ask(FIELDS))
        self.still("E_gems")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in ("ready", "fill", "drain", "window", "charge", "gems"):
        raise SystemExit(__doc__)
    case = Wear(sys.argv[1])
    getattr(case, "ready_up" if sys.argv[2] == "ready" else sys.argv[2])(*sys.argv[3:])
