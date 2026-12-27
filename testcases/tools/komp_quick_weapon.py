"""The quick key of a worn weapon, cases of testcases/TC_komp_quick_weapon.md, KUMM bug 206. Beside an open game of the seat:

  stand.py do <run> testcases/tools/komp_quick_weapon.py kit                  a hero with nine things, five of them on the keys 1 to 5, he is saved at once
  stand.py do <run> testcases/tools/komp_quick_weapon.py q0|q1|q2|... [...]   the cases, each begins with sword and arrows worn and the sword in the hand
  stand.py do <run> testcases/tools/komp_quick_weapon.py film <label> <key>   both presses in every frame of 60 a second, by komp-foliage/film.py

A press is the player's own input action. What the hero wears is read in the memory of the game, komp_forms.py.
"""
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-foliage"), str(ROOT / ".work/pack15")]
import cases15 as c  # noqa: E402
from komp_rings import LIGHT, UI_KEY  # noqa: E402

k = c.common
SWORD, BOW, ARROWS, RING, TORCH, POTION, SPELL = "00000C0C", "00025231", "00017829", "00091AC1", "0002CF9F", "00098496", "000A97E2"
KEYS = {"sword": 1, "bow": 2, "ring": 3, "torch": 4, "arrows": 5}
FORMS = {"sword": SWORD, "bow": BOW, "ring": RING, "torch": TORCH, "arrows": ARROWS}
READY = "Combat/IA_Game_Combat_ReadyItem"
# The hand as Unreal has it, the socket and the kind of the weapon that hangs on the hero.
HAND = """
 local h=controller():K2_GetPawn() local w=h.WeaponsPairingComponent if not valid(w) then return "no component" end
 local a=w:GetEquippedWeaponActor() if not valid(a) then return tostring(w:IsWeaponDrawn()).." nothing" end
 return tostring(w:IsWeaponDrawn()).." "..a:GetAttachParentSocketName():ToString()
"""

class Keys:
    def __init__(self, name):
        from komp_live import Live
        from run import CLOSE
        if "closed" in Live(c.RUNS / name).lua(CLOSE):          # a bag left open by the step before holds the world
            time.sleep(2)
        self.r = c.stand(name)
        self.g = self.r.g

    def hand(self):
        drawn, _, place = self.g.ask(HAND).partition(" ")
        return drawn == "true", place

    def worn(self, what):
        """Whether the thing has a mark «worn», 1B, read in the bag of the game in memory. The walk is that of komp_rings.marks, for every kind of thing."""
        f, wanted = self.r.forms, int(FORMS[what], 16)
        entry = f.u64(f.form(0x14) + 0x90)
        while entry and f.kind(entry) != 0x1A:
            entry = f.u64(entry + 0x10)
        node = f.u64(f.u64(entry + 0x18)) if entry else 0
        while node:
            row, node = f.u64(node), f.u64(node + 8)
            thing = row and f.u64(row + 0x10)
            if not thing or f.u32(thing + 0x10) != wanted:
                continue
            data = f.u64(row)
            while data:
                extra, data = f.u64(data), f.u64(data + 8)
                if extra and f.read(extra + 0x13, 1)[0] & 0x18:
                    return True
        return False

    def press(self, what, wait=2.2):
        self.g.press(f"QuickKeys/Keyboard/IA_Game_QuickKeys_Keyboard_{KEYS.get(what, what)}", 2)
        time.sleep(wait)
        return self.hand()

    def f(self, wait=2.2):
        self.g.press(READY, 4)
        time.sleep(wait)
        return self.hand()

    def start(self, weapon="sword"):
        """The weapon worn and in the hand, brought there without a quick key."""
        self.r.con(f"player.equipitem {FORMS[weapon]}")
        time.sleep(1.2)
        if not self.hand()[0]:
            self.f()
        at = self.hand()
        assert at[0] and at[1] not in ("nothing", ""), f"the {weapon} is not in the hand: {at}"
        return at

    def kit(self):
        self.r.con("player.removeallitems", *(f"player.additem {form} {n}" for form, n in ((SWORD, 1), (BOW, 1), (ARROWS, 40), (RING, 1), (TORCH, 3), (POTION, 5))), f"player.addspell {SPELL}",
                   f"player.equipitem {ARROWS}", f"player.equipitem {SWORD}")
        rows = self.r.bag()
        print("bag", rows)
        self.g.still("kit_bag", 1920)

    def assign(self, *pairs):
        """assign sword=3 bow=1 next ring=0: the light on the row of the page that opens, counted from 0 in the still of `kit`, then the number. next: the next page."""
        self.r.bag()
        for pair in pairs:
            if pair == "next":
                self.g.ask(UI_KEY, "Specific/Common/IA_UI_Specific_Common_NextTab")
                time.sleep(1.5)
                self.g.still(f"kit_page_{time.time():.0f}", 1920)
                continue
            what, row = pair.split("=")
            print(what, self.g.ask(LIGHT, row))
            time.sleep(.7)
            self.g.ask(UI_KEY, f"Specific/QuickKeys/IA_UI_Specific_QuickKeys_Keyboard_{KEYS[what]}")
            time.sleep(.8)
        self.g.still("kit_keys", 1920)
        self.r.close()

    # ---- cases
    def twice(self, case, weapon):
        held = self.start(weapon)
        said = self.r.said_after(lambda: self.press(weapon, .2), 2.5)
        said = [x for x in said if not x.isdigit()]          # the counter of frames in the corner
        away = self.hand()
        self.r.check(f"{case} the key puts the {weapon} away", not away[0] and away[1] not in ("nothing", held[1]), away, f"not drawn, on another socket than {held[1]}")
        self.r.check(f"{case} it is still worn", self.worn(weapon), self.worn(weapon), True)
        self.r.check(f"Q12 nothing is said about it, {weapon}", not said, said, "no new text")
        self.g.still(f"{case}_{weapon}_away", 1920)
        back = self.press(weapon)
        self.r.check(f"{case} the next press draws it", back == held, back, held)
        self.g.still(f"{case}_{weapon}_drawn", 1920)

    def q0(self):
        held = self.start()
        now = self.press("sword")
        self.r.check("Q0 build 4 takes the sword off", now[1] == "nothing" and not self.worn("sword"), f"{held} to {now}, worn {self.worn('sword')}", "nothing hangs, not worn")

    def q1(self):
        self.twice("Q1", "sword")

    def q2(self):
        self.r.con(f"player.equipitem {ARROWS}")
        self.twice("Q2", "bow")
        self.r.check("Q2 the arrows are still worn", self.worn("arrows"), self.worn("arrows"), True)

    def q3(self):
        self.start()
        seen = [self.press("sword")[0], self.f()[0], self.press("sword")[0], self.f()[0]]
        self.r.check("Q3 key, F, key, F", seen == [False, True, False, True], seen, [False, True, False, True])

    def q4(self):
        held = self.start()
        self.press("sword", .2)
        self.press("sword", 3)
        two = self.hand()
        for _ in range(6):
            self.press("sword", .2)
        time.sleep(3)
        six = self.hand()
        self.r.check("Q4 after two and after six fast presses hand and socket agree", all((s[0] and s[1] == held[1]) or (not s[0] and s[1] not in ("nothing", held[1])) for s in (two, six)), f"{two} {six}", f"in the hand {held}, or on its place")
        self.r.check("Q4 the sword is still worn", self.worn("sword"), self.worn("sword"), True)
        now = self.press("sword")
        self.r.check("Q4 the next press works", now[0] != six[0], f"{six} to {now}", "the other state")

    def q5(self):
        self.start()
        bow = self.press("bow", 3)
        self.r.check("Q5 the bow comes for the sword", self.worn("bow") and not self.worn("sword") and bow[0], bow, "the bow is worn and drawn")
        away = self.press("bow")
        self.r.check("Q5 its key puts it away then", not away[0] and self.worn("bow"), away, "not drawn, worn")

    def q6(self):
        self.start()
        for what in ("ring", "torch", "arrows"):
            if not self.worn(what):
                self.press(what, 1.5)
            on, hand = self.worn(what), self.hand()
            said = self.r.said_after(lambda: self.press(what, .2), 2.5)
            self.r.check(f"Q6 {what}: worn, its key takes it off", on and not self.worn(what), f"before {on}, after {self.worn(what)}", "True, False")
            self.r.check(f"Q6 {what}: the game says so and the sword does not move", bool(said) and self.hand() == hand, f"{said} {self.hand()}", hand)

    def q7(self):
        held = self.start()
        self.r.check("Q7 an empty key does nothing", self.press(8) == held, self.hand(), held)

    def q8(self):
        self.r.travel("coc WawnetInnTavern")
        self.r.windows()
        self.twice("Q8 behind a door", "sword")
        self.r.save("quick206")
        self.g.ask('local pc=controller() pc:QuickLoadInput_Pressed() pc:QuickLoadInput_Released() return "asked for the quick save"')
        time.sleep(40)
        self.r.windows()
        self.twice("Q8 after a load", "sword")

    def q9(self):
        self.g.crouch(True)
        self.twice("Q9 crouching", "sword")
        self.g.crouch(False)
        self.g.first_person()
        self.twice("Q9 first person", "sword")

    def q10(self):
        self.start()
        self.g.press("Combat/IA_Game_Combat_Attack", 2)
        time.sleep(.25)
        self.press("sword", 3)
        self.r.check("Q10 in a stroke the sword stays worn", self.worn("sword") and self.hand()[1] != "nothing", self.hand(), "worn, in the hand or on its place")

    def q11(self):
        self.start()
        self.r.con(f"player.unequipitem {SWORD}")
        time.sleep(1.5)
        self.r.check("Q11 taken off by another way it goes off", not self.worn("sword") and self.hand()[1] == "nothing", self.hand(), "nothing hangs")

    def film(self, label, key, frames=300):
        """Both presses, the first at frame 30, the second in the middle. The view is that of the player."""
        import importlib.util
        spec = importlib.util.spec_from_file_location("foliage_film", HERE / "komp-foliage/film.py")      # another film.py lies on the way of the stand
        film = importlib.util.module_from_spec(spec)
        ours = sys.modules.pop("run")          # two stands have a run.py
        sys.path.insert(0, str(HERE / "komp-foliage"))
        spec.loader.exec_module(film)
        sys.path.pop(0)
        sys.modules["run"] = ours
        presses = (30, int(frames) // 2 + 20)
        extra = f"""if n=={presses[0]} or n=={presses[0] + 1} or n=={presses[1]} or n=={presses[1] + 1} then
   local i=FindFirstOf("EnhancedInputLocalPlayerSubsystem") local a=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/QuickKeys/Keyboard/IA_Game_QuickKeys_Keyboard_{key}.IA_Game_QuickKeys_Keyboard_{key}")
   i:InjectInputVectorForAction(a,{{X=1,Y=0,Z=0}},{{}},{{}}) end
  if n<total then"""
        assert film.STEPS.count("if n<total then") == 1
        film.STEPS, film.camera = film.STEPS.replace("if n<total then", extra), lambda g, view: None
        film.game = lambda name: self.g
        film.film(self.g.run.name, label, "the player's own", frames)


def main(name, *words):
    keys = Keys(name)
    if words[0] == "save":
        keys.start()
        keys.r.save("quick206")
        return c.end(keys.r)
    if words[0] in ("kit", "assign", "film"):
        getattr(keys, words[0])(*words[1:])
        return c.end(keys.r)
    for case in words:
        keys.r.case(case, getattr(keys, case))
    keys.g.log("quick key|weapon keys|FAULT")
    return c.end(keys.r)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
