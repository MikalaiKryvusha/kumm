"""p7.py <run> open|hit x y: the Magic page, then Left Shift + left click at a point of a 1600 wide still, and what the screen says 3 s later."""
import sys
import time

sys.path.insert(0, "testcases/tools")
from komp_live import Live, user

g = Live(".work/komp042/_work/runs/" + sys.argv[1])
g.say = lambda *a: None
SAY = """local v=FindFirstOf("WBP_ModernMenu_Message_C") if valid(v) and v:IsVisible() then return "DIALOG "..FindFirstOf("VMessageMenuViewModel"):GetMessage():ToString() end return "no dialog" """
if sys.argv[2] == "open":
    g.focus()
    g.lua("""local i=FindFirstOf("EnhancedInputLocalPlayerSubsystem") local a=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_OpenMagicMenu.IA_Game_Default_OpenMagicMenu")
 assert(valid(i) and valid(a)) i:InjectInputVectorForAction(a,{X=1,Y=0,Z=0},{},{}) return "magic" """)
    time.sleep(1.8)
    g.still("P7_magic")
else:
    g.focus()
    user.keybd_event(0xA0, 0x2A, 0, 0)
    time.sleep(.15)
    try:
        g.click(float(sys.argv[3]) * 2.4, float(sys.argv[4]) * 2.4)
    finally:
        user.keybd_event(0xA0, 0x2A, 2, 0)
    print("at once", g.lua(SAY))
    time.sleep(3)
    print("3 s later", g.lua(SAY))
    g.still("P7_question")
