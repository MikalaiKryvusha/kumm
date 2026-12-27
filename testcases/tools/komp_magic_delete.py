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
PROTECTED = {
    "ru": ("Вспышка", "Лечение легких ранений"),
    "en": ("Flare", "Heal Minor Wounds"),
}
MENU = """
 local m for _,w in ipairs(FindAllOf("WBP_ModernMenu_MagicMenu_C") or {}) do if valid(w) and w:IsVisible() then m=w end end
 if not m then return "no menu" end
 local list=m.Magic_Spell_List local view=valid(list) and list.ListView
 if not valid(view) then return "no list" end
"""
# The Self tab omits Flare. This is the actual zero-argument All tab delegate.
ALL_TAB = MENU + """
 m["BndEvt__WBP_ModernMenu_MagicMenu_MagicTabs_K2Node_ComponentBoundEvent_13_OnAllTabClicked__DelegateSignature"](m)
 return "all requested"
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
PRESS = MENU + """
 local function visible(x) return valid(x) and x:IsVisible() and x:GetRenderOpacity()>0 end
 local hit=nil
 for _,footer in ipairs(FindAllOf("WBP_Modern_Menu_Player_Footer_C") or {}) do
  local box=visible(footer) and footer.BA_Box
  if box and visible(box) then
   for i=0,box:GetChildrenCount()-1 do
    local w=box:GetChildAt(i)
    if visible(w) and visible(w.Text_ActionName) and w.Text_ActionName:GetText():ToString()==arg
      and visible(w.KeyboardOverlay) and visible(w.InputKey) and visible(w.InputKey.text_block)
      and w.InputKey.text_block:GetText():ToString()=="Del" and valid(w.InputActionWidget) then
     local action=w.InputActionWidget.EnhancedInputAction
     if valid(action) and not action:GetFName():ToString():lower():find("saveload",1,true) then
      if hit then return "duplicate button" end
      hit=w
     end
    end
   end
  end
 end
 if not hit then return "no button" end
 hit:BP_OnClicked() return "pressed "..hit:GetFName():ToString()
"""
# GetMessage still carries the ticket. Read only the displayed rich text under
# this player's active message, using the remote's ancestor visibility check.
VISIBLE_QUESTION = r"""
 local function question()
   local pc=controller()
   if not valid(pc) then return "" end
   local hud=pc.MyHUD
   if not valid(hud) then return "" end
   local layout=hud:GetPrimaryGameLayout()
   if not valid(layout) then return "" end
   local stack=layout.ModalStack
   if not valid(stack) then return "" end
   local w=stack.DisplayedWidget
   if not valid(w) or not w:IsVisible() or w:GetClass():GetFName():ToString()~="WBP_ModernMenu_Message_C" then return "" end
   local parent=w:GetFullName():match("%S+$")
   if not parent then return "" end
   local found
   for row in actions.widgets("rich_text_block"):gmatch("[^\n]+") do
     local path,label=row:match("^%S+%s+(.-)\t(.*)$")
     if path and path:sub(1,#parent)==parent then
       local suffix=path:sub(#parent+1):gsub("WidgetTree_%d+","WidgetTree")
       if suffix==".WidgetTree.WBP_MessageMenuSpecific_Default.WidgetTree.message_text.WidgetTree.rich_text_block" then
         if found then return "" end
         found=label:match("^%s*(.-)%s*$")
       end
     end
   end
   return found or ""
 end
"""
ASKED = VISIBLE_QUESTION + "return question()"
NO = """
 local vm=FindFirstOf("VMessageMenuViewModel") if not valid(vm) then return "no message" end
 vm:RegisterSendClickedButton(0) return "answered 0"
"""
# Compare and click in one game-thread call. Send no player text as Lua source.
HOVERED = MENU + """
 local i=tonumber(arg)
 local e=view:GetListItems()[i+1]
 local h=m.CurrentHoveredItem
 if not e or not valid(h) or h:GetAddress()~=e:get():GetAddress() then return "NOT LIT" end
 return tostring(h:GetInventoryIndex())
"""
VERIFIED_PROMPT = VISIBLE_QUESTION + r"""
 local vm=FindFirstOf("VMessageMenuViewModel")
 if not valid(vm) then return "gone" end
 local s=question()
 local hex=s:gsub(".",function(c) return ("%02x"):format(c:byte()) end)
 if hex~=arg or hex=="" then return "changed" end
"""
YES = VERIFIED_PROMPT + ' vm:RegisterSendClickedButton(1) return "answered 1"\n'
CANCEL = VERIFIED_PROMPT + ' vm:RegisterSendClickedButton(0) return "answered 0"\n'
# D3 must still be on the second row in the very call that sends the answer.
YES_CHANGED = r"""
 local row,index,question=arg:match("^(%d+) (%d+) (%x+)$")
 if not row then return "bad selection" end
 local function current(arg)
""" + HOVERED + """
 end
 if current(row)~=index then return "selection changed" end
 arg=question
""" + YES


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
            result = self.g.ask(PRESS, {"ru": "Удалить", "en": "Delete"}[self.r.language])
            print("button:", result)
            if not result.startswith("pressed "):
                raise SystemExit("No delete button was pressed")
        else:
            k.post_key(self.g.pid, DELETE)
        said, _ = self.r.until(lambda: self.g.ask(ASKED) != "", True, 3)
        return self.g.ask(ASKED) if said else ""

    def decline(self):
        print(self.g.ask(NO))
        time.sleep(1.2)

    def confirm(self, said, name, changed=None):
        wanted = {"ru": f"Удалить заклинание «{name}»?", "en": f"Delete the spell “{name}”?"}.get(self.r.language)
        reply = "unverified"
        if wanted and name and said.strip() == wanted and self.g.ask(ASKED).strip() == wanted:
            encoded = wanted.encode("utf8").hex()
            if changed is None:
                reply = self.g.ask(YES, encoded)
            else:
                reply = self.g.ask(YES_CHANGED, f"{changed['row']} {changed['index']} {encoded}")
        if reply != "answered 1":
            self.r.check("Magic confirmation refused", False, (said, reply), wanted)
            raise SystemExit("Unsafe Magic prompt. Stopping before Yes.")
        print(reply)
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
            self.confirm(said, water)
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
            self.cancel(way, said, water)
            known = sorted(x["name"] for x in self.page())
            self.r.check(f"D2 {way}: nothing is lost", known == before, sorted(set(before) ^ set(known)), [])
        self.light(water)
        said = self.ask("key")
        self.confirm(said, water)
        known = sorted(x["name"] for x in self.page())
        self.r.check("D2 a request after three refusals works", known == sorted(x for x in before if x != water), sorted(set(before) ^ set(known)), [water])

    def cancel(self, way, said, name):
        """Judge the requested action before cleanup can hide a missed cancellation."""
        expected = {"ru": f"Удалить заклинание «{name}»?", "en": f"Delete the spell “{name}”?"}[self.r.language]
        if not name or said.strip() != expected:
            raise SystemExit("Unsafe cancellation prompt")
        if way == "Escape":
            k.post_key(self.g.pid, ESCAPE)
            time.sleep(1.5)
        elif way == "leave":
            self.r.close()
        elif way != "No":
            raise ValueError(way)
        remaining = self.g.ask(ASKED)
        if way != "No":
            self.r.check(f"D2 {way}: dismissed without fallback", remaining == "", remaining, "none")
            if remaining == "":
                return
        if remaining.strip() != expected:
            raise SystemExit("Cancellation prompt changed")
        # Compare again on the game thread. The dialog may change between calls.
        reply = self.g.ask(CANCEL, expected.encode("utf8").hex())
        if reply != "answered 0":
            raise SystemExit(f"Cancellation refused: {reply}")
        time.sleep(1.2)
        if self.g.ask(ASKED) != "":
            raise SystemExit("Prompt still visible after No")

    def d3(self):
        """The light goes to another spell while the question stands: Yes deletes nothing."""
        water, night = self.new(WATER), self.new(NIGHT)
        self.fresh()
        before = self.names()
        self.light(water)
        said = self.ask("button")
        targets = [x for x in self.rows() if x["name"] == night]
        if len(targets) != 1 or night == water:
            raise SystemExit("D3 needs two distinct unambiguous rows")
        target = targets[0]
        result = self.g.ask(LIGHT, target["row"])
        if result not in ("lit by the list", "lit by the event of the pointer"):
            raise SystemExit(f"D3 cannot move selection: {result}")
        for _ in range(10):
            time.sleep(.15)
            if self.g.ask(HOVERED, target["row"]) == target["index"]:
                break
        else:
            raise SystemExit("D3 did not observe the new hover")
        self.r.check("D3 the question names the first", water in said, said, water)
        self.confirm(said, water, changed=target)
        known = sorted(x["name"] for x in self.page())
        self.r.check("D3 nothing is deleted, neither the one nor the other", known == before, sorted(set(before) ^ set(known)), [])
        self.light(night)
        said = self.ask("button")
        self.r.check("D3 the next request asks for the second", night in said, said, night)
        self.confirm(said, night)
        known = sorted(x["name"] for x in self.page())
        self.r.check("D3 and deletes it alone", known == sorted(x for x in before if x != night), sorted(set(before) ^ set(known)), [night])

    def all_rows(self):
        wanted = PROTECTED[self.r.language]
        if self.g.ask(ALL_TAB) != "all requested":
            raise SystemExit("D4 cannot open the All tab")
        for _ in range(12):
            time.sleep(.25)
            rows = self.rows()
            names = [x["name"] for x in rows]
            if all(names.count(name) == 1 for name in wanted):
                return rows
        raise SystemExit(f"D4 needs both unique starter spells on All: {wanted!r}, saw {names!r}")

    def d4(self):
        """The two spells of every hero and what is no spell keep their place."""
        self.fresh(FLARE, HEAL)
        rows = self.all_rows()
        before = sorted(x["name"] for x in rows)
        first = PROTECTED[self.r.language]
        others = [x["name"] for x in rows if x["name"] not in first and
                  (x["category"] != "4" or x["kind"] == "8")][:3]
        for name in (*first, *others):
            self.light(name)
            said = self.ask("button")
            self.r.check(f"D4 no question for «{name}»", said == "", said, "none")
            if said:
                self.decline()
        self.page()
        known = sorted(x["name"] for x in self.all_rows())
        self.r.check("D4 nothing is lost", before == known, known, before)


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
