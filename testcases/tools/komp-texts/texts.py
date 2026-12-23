"""The texts of 0.4.3 on the screen of the running game, TC_komp043 T3 to T8. The run comes from komp_session.start().

  texts.py <run folder> names           T3, T6: things given to the hero, their rows in the inventory
  texts.py <run folder> whistle         T4: the spell by its name in the Magic menu, cast without a horse, the message
  texts.py <run folder> delete <x> <y>  T5: Left Shift and left click at a point of a 1600 wide still of the Magic menu
  texts.py <run folder> look <base>     T6: a thing placed before the hero, the name under the crosshair
  texts.py <run folder> use <base> [words]  T8: a shrine or a bag placed before the hero and used, what the game says
  texts.py <run folder> travel <cell>   T6: coc, the name of the place on the screen and in the save
  texts.py <run folder> screen [words]  every text on the screen now, a still beside it
  texts.py <run folder> skills          T2: the 21 descriptions of the character menu
  texts.py <run folder> journal <var>   T10: TG05 at stage 15 with its second text, var is UOPPlayerIsArchmage
  texts.py <run folder> round           names, whistle, skills and delete in one go, for the English edition and the control

Everything is read from the widgets the player sees, a still goes with it. Numbers given by hand belong to the installed load order, the Russian and the English one differ. [TESTED: 2026-12-23 · testcases/reports/2026-12-23_komp043_game.md, without journal and round]
"""
from pathlib import Path
import sys
import time

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[1] / "komp-combat")]
from cases import Combat, scene  # noqa: E402
from komp_live import user  # noqa: E402

PLUGINS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Plugins.txt")


def form(what):
    """The number for the console. The Russian edition loads more plugins than the English one, so their first byte differs."""
    if isinstance(what, str):
        return what
    order = [x.strip().lower() for x in PLUGINS.read_text("utf-8-sig").splitlines() if x.strip() and x[0] != "#"]
    return f"{order.index(what[0].lower()):02X}{what[1]:06X}"


THINGS = ("000055AB", ("RobesUnlocker.esp", 0x5FD8), "00000194")  # steel cutlass, cloak, varla stone
WHISTLE = ("Horse Whistle.esp", 0x2A2A)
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

# Every created thing carries its reference in a component, people and creatures too.
REFS = r"""
 local out={}
 for _,o in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  if valid(o) and o.FormIDInstance>=0xff000000 then out[#out+1]=("%08x"):format(o.FormIDInstance) end end
 return table.concat(out," ")
"""
FACE = r"""
 local pc=controller() local h=pc:K2_GetPawn()
 for _,o in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  if valid(o) and ("%08x"):format(o.FormIDInstance)==arg then
   local owner=o:GetOwner() local at,size={},{} owner:GetActorBounds(true,at,size,false)
   local t=owner:K2_GetActorLocation() if at.Origin then t=at.Origin end
   local c=pc.PlayerCameraManager:GetCameraLocation() local x,y,z=t.X-c.X,t.Y-c.Y,t.Z-c.Z
   pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),Yaw=math.deg(math.atan(y,x)),Roll=0})
   return owner:GetFullName():match("[^.]+$")..(" at %.0f"):format(math.sqrt(x*x+y*y+z*z))
  end
 end
 return "gone"
"""

SKILLS = r"""
 local out={} local function s(x) return type(x)=="string" and x or x:ToString() end
 FindFirstOf("VStatsMenuViewModel").SkillItemProperties:ForEach(function(_,e) local r=e:get()
  out[#out+1]=s(r.Name).."|"..s(r.LevelName).."|"..s(r.Description) end)
 return table.concat(out,"@@")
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

    def play(self):
        """Back to the running world from whatever menu is open. One Esc too many opens the pause menu, so look before each one."""
        for _ in range(4):
            if self.ask('return FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()') == "false":
                return self.ready()
            self.close()
        raise RuntimeError("a menu stays open")

    def put(self, base, distance=120):
        """Place a thing before the hero, look at it, return its reference number."""
        before = set(self.ask(REFS).split())
        self.console(f"player.placeatme {base} 1 {distance} 0")
        fresh = set()
        for _ in range(10):
            time.sleep(.5)
            fresh = set(self.ask(REFS).split()) - before
            if fresh:
                break
        assert len(fresh) == 1, f"new things: {fresh}"
        ref = fresh.pop()
        time.sleep(1)
        self.say(base, ref, self.ask(FACE, ref))
        time.sleep(1)
        return ref

    def use(self, base, words="", waits=3):
        """T8: place it, press the player's own Activate, read what the game says."""
        self.put(base)
        self.say("under the crosshair", self.screen("use_" + base))
        self.press("Actions/IA_Game_Actions_Activate", 3)
        for second in range(int(waits)):
            time.sleep(1)
            self.say("after", second + 1, self.screen(f"use_{base}_{second}", words))

    def names(self):
        for thing in THINGS:
            self.console(f"player.additem {form(thing)} 1")
        self.say("message", self.screen("T3_message", "саб;cutlass;плащ;cloak;варл;varla;LOC_"))
        self.open("Inventory")
        rows = self.ask(ROWS).splitlines()
        (self.run / "T3_rows.txt").write_text("\n".join(rows), "utf-8")
        self.say(len(rows), "rows", [r for r in rows if any(w in r.lower() for w in ("саб", "cutlass", "плащ", "cloak", "накид", "варл", "varla", "loc_"))])
        self.still("T3_inventory")
        self.close()

    def whistle(self):
        self.console("player.addspell " + form(WHISTLE))
        self.play()
        self.open("Magic")
        self.say("magic menu", self.screen("T4_menu", "свист;whistle;LOC_"))
        self.close()
        self.ready()
        self.console("SelectPlayerSpell " + form(WHISTLE))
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

    def skills(self):
        self.play()
        self.open("Stats")
        rows = self.ask(SKILLS).split("@@")
        (self.run / "T2_skills.txt").write_text("\n\n".join(rows), "utf-8")
        self.say(len(rows), "skills")
        for row in rows:
            if row.lower().startswith(("блок", "легк", "тяж", "скрыт", "клинк", "block", "light", "heavy", "sneak", "blade")):
                self.say("*", row)
        self.play()

    def journal(self, variable):
        self.play()
        self.console("setstage TG05Misdirection 4")
        time.sleep(2)
        self.console(f"set TG05Misdirection.{variable} to 1")
        self.console("setstage TG05Misdirection 15")
        for second in range(3):
            time.sleep(1.5)
            self.say("journal", self.screen(f"T10_journal{second}", "Traven;Травен;Mages Guild;Гильдия магов;LOC_;Methredhel;Метредель"))

    def round(self):
        self.names()
        self.whistle()
        self.skills()
        self.open("Magic")
        self.delete(290, 377)

    def look_at(self, base):
        self.put(base)
        self.say(base, self.screen("T6_" + base))

    def travel(self, cell):
        self.console("coc " + cell)
        time.sleep(47)  # the remote refuses commands for 45 s after a travel
        self.say(cell, self.screen("T6_" + cell)[-25:])


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in ("names", "whistle", "delete", "look", "use", "travel", "screen", "play", "skills", "journal", "round"):
        raise SystemExit(__doc__)
    game = Texts(sys.argv[1])
    action, *rest = sys.argv[2:]
    if action == "screen":
        print("\n".join(game.screen("screen_" + time.strftime("%H%M%S"), *rest)))
    else:
        getattr(game, "look_at" if action == "look" else action)(*rest)
