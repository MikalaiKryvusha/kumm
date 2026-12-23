"""The texts of 0.4.3 on the screen of the running game, TC_komp043 T3 to T8. The run comes from komp_session.start().

  texts.py <run folder> names           T3, T6: things given to the hero, their rows in the inventory
  texts.py <run folder> whistle         T4: the spell by its name in the Magic menu, cast without a horse, the message
  texts.py <run folder> delete <x> <y>  T5: Left Shift and left click at a point of a 1600 wide still of the Magic menu
  texts.py <run folder> look <base>     T6: a thing placed before the hero, the name under the crosshair
  texts.py <run folder> travel <cell>   T6: coc, the name of the place on the screen and in the save
  texts.py <run folder> screen [words]  every text on the screen now, a still beside it

Everything is read from the widgets the player sees, a still goes with it. Form numbers belong to the load order of 0.4.3. [NOT-TESTED]
"""
from pathlib import Path
import sys
import time

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[1] / "komp-combat")]
from cases import Combat, scene  # noqa: E402
from komp_live import user  # noqa: E402

THINGS = {"000055AB": "steel cutlass, T3", "32005FD8": "cloak of RobesUnlocker, T6", "00000194": "varla stone of the game"}
WHISTLE = "2D002A2A"
MENU = r"""
 local i=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local a=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_Open"..arg.."Menu.IA_Game_Default_Open"..arg.."Menu")
 assert(valid(i) and valid(a)) i:InjectInputVectorForAction(a,{X=1,Y=0,Z=0},{},{}) return arg
"""
ROWS = r"""
 local out={}
 for _,e in ipairs(inventory():GetInventory()) do local r=e:get() out[#out+1]=r.Name:ToString() end
 return table.concat(out,"\n")
"""


class Texts(Combat):
    def screen(self, label, words=""):
        """The visible texts as rows «widget | text», all of them in <label>.txt, the wanted ones returned."""
        rows = []
        for line in scene.send("widgets").splitlines():
            path, _, shown = line.partition("\t")
            if shown.strip():
                rows.append(path.rsplit(".", 1)[-1] + " | " + shown.strip())
        (self.run / (label + ".txt")).write_text("\n".join(rows), "utf-8")
        self.still(label)
        return [r for r in dict.fromkeys(rows) if not words or any(w.lower() in r.lower() for w in words.split(";"))]

    def open(self, name):
        self.focus()
        self.ask(MENU, name)
        time.sleep(2)

    def close(self):
        self.key(0x1B)
        time.sleep(1)

    def names(self):
        for form in THINGS:
            self.console(f"player.additem {form} 1")
        self.say("message", self.screen("T3_message", "саб;cutlass;плащ;cloak;варл;varla"))
        self.open("Inventory")
        rows = self.ask(ROWS).splitlines()
        (self.run / "T3_rows.txt").write_text("\n".join(rows), "utf-8")
        self.say(len(rows), "rows", [r for r in rows if any(w in r.lower() for w in ("саб", "cutlass", "плащ", "cloak", "накид", "варл", "varla", "loc_"))])
        self.still("T3_inventory")
        self.close()

    def whistle(self):
        self.console("player.addspell " + WHISTLE)
        self.open("Magic")
        self.say("magic menu", self.screen("T4_menu", "свист;whistle;LOC_"))
        self.close()
        self.ready()
        self.console("SelectPlayerSpell " + WHISTLE)
        self.press("Combat/IA_Game_Combat_Cast", 3)
        for second in range(5):
            time.sleep(1)
            seen = self.screen(f"T4_cast{second}", "лошад;horse;LOC_")
            self.say("cast", second + 1, seen)
            if seen:
                break

    def delete(self, x, y):
        self.focus()
        user.keybd_event(0xA0, 0x2A, 0, 0)
        time.sleep(.15)
        try:
            self.click(float(x) * 2.4, float(y) * 2.4)
        finally:
            user.keybd_event(0xA0, 0x2A, 2, 0)
        time.sleep(1)
        self.say("question", self.screen("T5_question", "удал;delete;LOC_;да;нет"))

    def look_at(self, base):
        self.console(f"player.placeatme {base} 1 120 0")
        time.sleep(3)
        self.say(base, self.screen("T6_" + base)[-25:])

    def travel(self, cell):
        self.console("coc " + cell)
        time.sleep(47)  # the remote refuses commands for 45 s after a travel
        self.say(cell, self.screen("T6_" + cell)[-25:])


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in ("names", "whistle", "delete", "look", "travel", "screen"):
        raise SystemExit(__doc__)
    game = Texts(sys.argv[1])
    action, *rest = sys.argv[2:]
    if action == "screen":
        print("\n".join(game.screen("screen_" + time.strftime("%H%M%S"), *rest)))
    else:
        getattr(game, "look_at" if action == "look" else action)(*rest)
