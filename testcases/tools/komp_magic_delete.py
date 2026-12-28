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
 local m for _,w in ipairs(FindAllOf("WBP_ModernMenu_MagicMenu_C") or {}) do
  if valid(w) and w:IsVisible() then
   if m then return "multiple menus" end
   m=w
  end
 end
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
# The outer list owns navigation. A synthetic hover can change the card alone.
# [NOT-TESTED] in game. Compare addresses only within this game-thread call.
TARGET = MENU + """
 local row,index,rest=arg:match("^(%d+) (%d+) (.*)$")
 row,index=tonumber(row),tonumber(index)
 if not row or index<=0 or index>65535 or row>=list:GetSize() then return "invalid row" end
 local item=list:GetItemAt(row)
 if not valid(item) or item:GetInventoryIndex()~=index then return "row changed" end
 if not m:IsActivated() or m.IsQuickWheelOpen~=false then return "inactive" end
 local pc=controller()
 local hud=valid(pc) and pc.MyHUD
 local layout=valid(hud) and hud:GetPrimaryGameLayout()
 if not valid(layout) or not valid(layout.ModalStack) then return "no stack" end
 local player=valid(layout.GameMenuStack) and layout.GameMenuStack.DisplayedWidget
 if not valid(player) or not player:IsActivated() or player:GetViewModelRef():GetCurrentPage()~=2 then
  return "not Magic"
 end
 local modal=layout.ModalStack.DisplayedWidget
 arg=rest
"""
CLEAR = """
 if valid(modal) then return "unexpected modal" end
 for _,w in ipairs(FindAllOf("WBP_ModernMenu_Message_C") or {}) do
  if valid(w) and w:IsVisible() then return "visible message" end
 end
"""
MATCH = """
 local function same(a,b) return valid(a) and valid(b) and a:GetAddress()==b:GetAddress() end
 if not same(list:GetListView(),view) then return "view changed" end
 if list:GetCurrentElementIndex()~=row or not same(item,m.CurrentHoveredItem)
    or not same(item,view:BP_GetSelectedItem()) then return "unsettled" end
"""
MOVE = ' list:NavigateToIndex(row) return "requested"'
LIGHT = TARGET + CLEAR + MOVE
READY = TARGET + CLEAR + MATCH + ' return "ready"'
FOOTER = """
 local function visible(x) return valid(x) and x:IsVisible() and x:GetRenderOpacity()>0 end
 local shortcut=arg=="Удалить" and "Shift + ЛКМ" or "Shift + LMB"
 local hit=nil
 for _,footer in ipairs(FindAllOf("WBP_Modern_Menu_Player_Footer_C") or {}) do
  local box=visible(footer) and footer.BA_Box
  if box and visible(box) then
   for i=0,box:GetChildrenCount()-1 do
    local w=box:GetChildAt(i)
    if visible(w) and visible(w.Text_ActionName) and w.Text_ActionName:GetText():ToString()==arg
      and visible(w.KeyboardOverlay) and visible(w.InputKey) and visible(w.InputKey.text_block)
      and w.InputKey.text_block:GetText():ToString()==shortcut and valid(w.InputActionWidget) then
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
CHECKED_PRESS = TARGET + CLEAR + MATCH + FOOTER
VERIFIED_PROMPT = VISIBLE_QUESTION + r"""
 local vm=FindFirstOf("VMessageMenuViewModel")
 if not valid(vm) then return "gone" end
 local s=question()
 local hex=s:gsub(".",function(c) return ("%02x"):format(c:byte()) end)
 if hex~=arg or hex=="" then return "changed" end
"""
YES = TARGET + MATCH + VERIFIED_PROMPT + ' vm:RegisterSendClickedButton(1) return "answered 1"\n'
CANCEL = VERIFIED_PROMPT + ' vm:RegisterSendClickedButton(0) return "answered 0"\n'
# Only D3 navigates behind a specific, verified question.
CHANGE = TARGET + VERIFIED_PROMPT + MOVE
CHANGED = TARGET + MATCH + VERIFIED_PROMPT + ' return "ready"'


class Magic:
    def __init__(self, name):
        self.r = c.stand(name)
        self.g = self.r.g
        self.target = None

    def page(self):
        self.target = None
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

    def light(self, name, question=None):
        self.target = None
        targets = [x for x in self.rows() if x["name"] == name]
        if not name or len(targets) != 1:
            raise SystemExit("Missing or ambiguous Magic target")
        row = targets[0]
        target = f"{row['row']} {row['index']} "
        arg = target + (question.encode("utf8").hex() if question else "-")
        result = self.g.ask(CHANGE if question else LIGHT, arg)
        if result != "requested":
            raise SystemExit(f"Magic navigation refused: {result}")
        for _ in range(10):
            time.sleep(.15)
            state = self.g.ask(CHANGED if question else READY, arg)
            if state == "ready":
                self.target = (name, target)
                return state
            if state != "unsettled":
                break
        raise SystemExit(f"Magic selection refused: {state}")

    def ready(self):
        if not self.target or self.g.ask(READY, self.target[1] + "-") != "ready":
            raise SystemExit("Magic selection lost or unexpected dialog")
        return "ready"

    def press(self):
        title = {"ru": "Удалить", "en": "Delete"}[self.r.language]
        if not self.target:
            raise SystemExit("No verified Magic selection")
        result = self.g.ask(CHECKED_PRESS, self.target[1] + title)
        if not result.startswith("pressed "):
            raise SystemExit(f"Magic button refused: {result}")
        print("button:", result)

    def ask(self, how):
        """Only the button may open a question here. Delete is a negative control."""
        if how == "button":
            self.press()
        elif how == "key":
            self.ready()
            k.post_key(self.g.pid, DELETE)
        else:
            raise ValueError(how)
        said, _ = self.r.until(lambda: self.g.ask(ASKED) != "", True, 3)
        return self.g.ask(ASKED) if said else ""

    def confirm(self, said, name, changed=None):
        wanted = {"ru": f"Удалить заклинание «{name}»?", "en": f"Delete the spell “{name}”?"}.get(self.r.language)
        reply = "unverified"
        target, self.target = self.target, None
        if (target and target[0] == (changed or name) and wanted and name
                and said.strip() == wanted and self.g.ask(ASKED).strip() == wanted):
            reply = self.g.ask(YES, target[1] + wanted.encode("utf8").hex())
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
        for how in ("key", "button"):
            self.fresh()
            before = self.names()
            self.light(water)
            self.g.still(f"D1_{how}_page", 3840)
            said = self.ask(how)
            if how == "key":
                if said or self.ready() != "ready" or self.names() != before:
                    raise SystemExit("Delete must leave the selected spell and list untouched")
                self.r.check("D1 Delete no longer requests removal", True, "unchanged", "unchanged")
                continue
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
        said = self.ask("button")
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
        expected = {"ru": f"Удалить заклинание «{water}»?", "en": f"Delete the spell “{water}”?"}[self.r.language]
        if night == water or said.strip() != expected:
            raise SystemExit("D3 needs distinct spells and the original question")
        self.light(night, expected)
        self.r.check("D3 the question names the first", water in said, said, water)
        self.confirm(said, water, changed=night)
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
            self.press()
            # Observe the whole interval. Any modal stops this case without answering.
            last, _ = self.r.until(self.ready, None, 3)
            self.r.check(f"D4 no question for «{name}»", last == "ready", last, "ready")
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
