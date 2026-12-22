"""pcases.py <run> <action> [args]: poison cases through the ordinary inventory.

  open | close            the inventory window
  list [text ...]         rows whose name holds one of the texts, and everything worn
  click <name>            the ordinary click on that row, then what the screen says
  answer <0|1>            press a button of the open message
"""
import sys
import time

sys.path.insert(0, "testcases/tools")
from komp_live import Live, scene

g = Live(".work/komp042/_work/runs/" + sys.argv[1])
g.say = lambda *a: None
HEAD = r"""
 local function dialog()
  local v=FindFirstOf("WBP_ModernMenu_Message_C")
  if valid(v) and v:IsVisible() then return "DIALOG "..FindFirstOf("VMessageMenuViewModel"):GetMessage():ToString() end
  return "no dialog"
 end
"""
LIST = HEAD + r"""
 local want={} for w in arg:gmatch("[^;]+") do want[#want+1]=w end
 local out={}
 for _,e in ipairs(inventory():GetInventory()) do
  local r=e:get() local n=r.Name:ToString() local show=r.bIsEquiped
  for _,w in ipairs(want) do if n:find(w,1,true) then show=true end end
  if show then out[#out+1]=("%d %s x%d flags=%d%s"):format(r.InventoryIndex,n,r.Count,r.StatusFlags,r.bIsEquiped and " WORN" or "") end
 end
 return dialog().." || "..table.concat(out," | ")
"""
CLICK = r"""
 local hit
 for _,e in ipairs(inventory():GetInventory()) do
  local r=e:get()
  if r.Name:ToString()==arg or arg=="#"..r.InventoryIndex then assert(not hit,"two rows "..arg) hit=r.InventoryIndex end
 end
 assert(hit,"no row "..arg)
 inventory():RegisterSendClickOnItemHandler(hit)
 return "clicked "..hit
"""
ANSWER = r"""
 local m=FindFirstOf("VMessageMenuViewModel") m:RegisterSendClickedButton(tonumber(arg)) return "pressed "..arg
"""
WATCH = ("Яд", "яд", "отрав", "Железный кинжал", "Железный короткий", "Посох", "Лук", "лук", "Poison", "Iron Dagger", "Iron Shortsword", "Staff", "Bow")


def rows(label=""):
    text = g.lua(LIST, ";".join(WATCH))
    print(time.strftime("%H:%M:%S"), label, text[3:], flush=True)
    return text


def openinv():
    g.focus()
    g.lua("""local i=FindFirstOf("EnhancedInputLocalPlayerSubsystem") local a=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_OpenInventoryMenu.IA_Game_Default_OpenInventoryMenu")
 assert(valid(i) and valid(a)) i:InjectInputVectorForAction(a,{X=1,Y=0,Z=0},{},{}) return "inventory" """)
    time.sleep(1.6)
    rows("open")


def click(name):
    g.lua(CLICK, name)
    time.sleep(.8)
    text = rows("click " + name)
    if "DIALOG" in text:
        g.still("dialog_" + str(int(time.time())))


def main():
    what, args = sys.argv[2], sys.argv[3:]
    if what == "open":
        openinv()
    elif what == "close":
        g.key(0x1B)
    elif what == "list":
        rows()
    elif what == "click":
        for a in args:
            click(a)
    elif what == "answer":
        g.lua(ANSWER, args[0])
        time.sleep(.8)
        rows("answer")
    elif what == "still":
        g.still(args[0])


main()
