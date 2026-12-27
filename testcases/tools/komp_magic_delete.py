"""The button «Удалить» of the menu of magic, cases of testcases/TC_komp_magic_delete.md, KUMM bug 251. Beside an open game of the seat, on a save nobody plays:

  stand.py do <run> testcases/tools/komp_magic_delete.py look                 the rows of the list, the button of the footer, two stills
  stand.py do <run> testcases/tools/komp_magic_delete.py d1|d2|d3|d4 [...]    the cases, each gives the hero its spells itself

A row is lit by the list of the menu, the button is pressed by the event of its own click, keys go to the window of the game as messages. The answer to the question goes the
way of its own button. What the hero knows is read from the list after the page was closed and opened again, never from the list on the screen. [NOT-TESTED]
"""
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(ROOT / ".work/pack15")]
import cases15 as c  # noqa: E402

k = c.common
DELETE, ESCAPE = 0x2E, 0x1B
# Every number is read from Oblivion.esm, komp_magic.py: a scroll given as a spell, 0008AD9E, ended the game in run r23b, 6607D68 calls what the record does not have.
# WATER is StandardLight1Novice, NIGHT StandardFeather2Apprentice, both on the hero himself: the page opens on that tab and shows no other. The module leaves FLARE and HEAL to every hero.
WATER, NIGHT, FLARE, HEAL = "000A9825", "000A9800", "000A97DF", "00000136"
MENU = """
 local m for _,w in ipairs(FindAllOf("WBP_ModernMenu_MagicMenu_C") or {}) do if valid(w) and w:IsVisible() then m=w end end
 if not m then return "no menu" end
 local list=m.Magic_Spell_List local view=valid(list) and list.ListView
 if not valid(view) then return "no list" end
"""
ROWS = MENU + """
 local out,items={},view:GetListItems()
 for i,e in ipairs(items) do local p=e:get():GetProperties()
  out[#out+1]=("%d|%d|%d|%d|%s"):format(i-1,p.InventoryIndex,p.Category,p.Type,p.Name:ToString()) end
 return table.concat(out,"\\n")
"""
# The light of the list as a gamepad moves it. When the list keeps it to itself, the menu gets the event it gets from the pointer.
LIGHT = MENU + """
 local item=view:GetListItems()[tonumber(arg)+1] if not item then return "no row" end item=item:get()
 view:NavigateToIndex(tonumber(arg))
 local function lit() local h=m.CurrentHoveredItem return valid(h) and h:GetAddress()==item:GetAddress() end
 if lit() then return "lit by the list" end
 m["BndEvt__WBP_ModernMenu_MagicMenu_Magic_Spell_List_K2Node_ComponentBoundEvent_7_OnItemHovered__DelegateSignature"](m,item)
 return lit() and "lit by the event of the pointer" or "NOT LIT"
"""
PRESS = """
 for _,t in ipairs(FindAllOf("CommonTextBlock") or {}) do
  if valid(t) and t:IsVisible() then local s=t:GetText():ToString()
   if s:find("Удалить",1,true) and s:find("Del",1,true) or s=="Del  Delete" then
    local w=t:GetOuter() while valid(w) and not w:IsA(StaticFindObject("/Script/CommonUI.CommonButtonBase")) do w=w:GetOuter() end
    if valid(w) then w:BP_OnClicked() return "pressed "..w:GetFName():ToString() end
   end end end
 return "no button"
"""
ASKED = """
 local w=FindFirstOf("WBP_ModernMenu_Message_C") if not (valid(w) and w:IsVisible()) then return "" end
 return FindFirstOf("VMessageMenuViewModel"):GetMessage():ToString()
"""
ANSWER = """
 local vm=FindFirstOf("VMessageMenuViewModel") if not valid(vm) then return "no message" end
 vm:RegisterSendClickedButton(tonumber(arg)) return "answered "..arg
"""


class Magic:
    def __init__(self, name):
        self.r = c.stand(name)
        self.g = self.r.g

    def page(self):
        self.r.close()
        self.r.open("Magic")
        time.sleep(1)
        return self.rows()

    def rows(self):
        said = self.g.ask(ROWS)
        assert "|" in said, said
        return [dict(zip(("row", "index", "category", "kind", "name"), line.split("|", 4))) for line in said.splitlines()]

    def names(self):
        return sorted(x["name"] for x in self.rows())

    def light(self, name):
        row = next(x for x in self.rows() if x["name"] == name)
        said = self.g.ask(LIGHT, row["row"])
        assert "NOT" not in said and "no " not in said, said
        time.sleep(.6)
        return said

    def ask(self, how):
        """The question after the button or the key. "" when none came in three seconds."""
        if how == "button":
            print("button:", self.g.ask(PRESS))
        else:
            k.post_key(self.g.pid, DELETE)
        said, _ = self.r.until(lambda: self.g.ask(ASKED) != "", True, 3)
        return self.g.ask(ASKED) if said else ""

    def answer(self, number):
        print(self.g.ask(ANSWER, str(number)))
        time.sleep(1.2)

    def fresh(self, *spells):
        self.r.close()
        self.r.con(*(f"player.addspell {s}" for s in (WATER, NIGHT, *spells)))
        time.sleep(1)
        self.page()

    def new(self, form):
        """The name a spell has in the list, read by taking it away and giving it back."""
        self.r.close()
        self.r.con(f"player.addspell {form}")
        with_it = {x["name"] for x in self.page()}
        self.r.close()
        self.r.con(f"player.removespell {form}")
        name, = with_it - {x["name"] for x in self.page()}
        self.r.close()
        self.r.con(f"player.addspell {form}")
        self.page()
        return name

    # ---- cases
    def look(self):
        self.fresh()
        for row in self.rows():
            print(row)
        self.g.still("look_page", 3840)
        water = self.new(WATER)
        print("light:", self.light(water))
        self.g.still("look_lit", 3840)

    def d1(self):
        water = self.new(WATER)
        for how in ("button", "key"):
            self.fresh()
            before = self.names()
            self.light(water)
            self.g.still(f"D1_{how}_page", 3840)
            said = self.ask(how)
            self.g.still(f"D1_{how}_question", 3840)
            self.r.check(f"D1 {how}: one question with the name of the spell", water in said, said, water)
            if not said:
                continue
            self.answer(1)
            shown, known = self.names(), sorted(x["name"] for x in self.page())
            wanted = sorted(x for x in before if x != water)
            self.r.check(f"D1 {how}: the list on the screen has lost it alone", shown == wanted, sorted(set(before) ^ set(shown)), [water])
            self.r.check(f"D1 {how}: the hero has lost it alone", known == wanted, sorted(set(before) ^ set(known)), [water])
            self.r.check(f"D1 {how}: no second question", self.g.ask(ASKED) == "", self.g.ask(ASKED), "none")
            self.g.still(f"D1_{how}_after", 3840)

    def d2(self):
        """No, Escape and leaving the page keep every spell, the next request works."""
        water = self.new(WATER)
        self.fresh()
        before = self.names()
        for way in ("No", "Escape", "leave"):
            self.light(water)
            said = self.ask("button")
            self.r.check(f"D2 {way}: the question came", water in said, said, water)
            if way == "No":
                self.answer(0)
            elif way == "Escape":
                k.post_key(self.g.pid, ESCAPE)
                time.sleep(1.5)
                if self.g.ask(ASKED):
                    print("the window did not take Escape as a message, it is answered No")
                    self.answer(0)
            else:
                self.r.close()
                if self.g.ask(ASKED):
                    self.answer(0)
            known = sorted(x["name"] for x in self.page())
            self.r.check(f"D2 {way}: nothing is lost", known == before, sorted(set(before) ^ set(known)), [])
        self.light(water)
        said = self.ask("key")
        self.answer(1)
        known = sorted(x["name"] for x in self.page())
        self.r.check("D2 a request after three refusals works", known == sorted(x for x in before if x != water), sorted(set(before) ^ set(known)), [water])

    def d3(self):
        """The light goes to another spell while the question stands: Yes deletes nothing."""
        water, night = self.new(WATER), self.new(NIGHT)
        self.fresh()
        before = self.names()
        self.light(water)
        said = self.ask("button")
        print("the light goes on:", self.g.ask(LIGHT, next(x for x in self.rows() if x["name"] == night)["row"]))
        self.r.check("D3 the question names the first", water in said, said, water)
        self.answer(1)
        known = sorted(x["name"] for x in self.page())
        self.r.check("D3 nothing is deleted, neither the one nor the other", known == before, sorted(set(before) ^ set(known)), [])
        self.light(night)
        said = self.ask("button")
        self.r.check("D3 the next request asks for the second", night in said, said, night)
        self.answer(1)
        known = sorted(x["name"] for x in self.page())
        self.r.check("D3 and deletes it alone", known == sorted(x for x in before if x != night), sorted(set(before) ^ set(known)), [night])

    def d4(self):
        """The two spells of every hero and what is no spell keep their place."""
        self.fresh()
        before = self.names()
        first = [self.new(FLARE), self.new(HEAL)]
        self.fresh(FLARE, HEAL)
        others = [x["name"] for x in self.rows() if x["category"] != "4" or x["kind"] == "8"][:3]
        for name in (*first, *others):
            self.light(name)
            said = self.ask("button")
            self.r.check(f"D4 no question for «{name}»", said == "", said, "none")
            if said:
                self.answer(0)
        known = sorted(x["name"] for x in self.page())
        self.r.check("D4 nothing is lost", set(before) <= set(known), sorted(set(before) - set(known)), [])


def main(name, *words):
    m = Magic(name)
    for word in words:
        m.r.case(word.upper(), getattr(m, word))
    m.r.close()
    return c.end(m.r)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    sys.exit(main(*sys.argv[1:]))
