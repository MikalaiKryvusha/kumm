"""Cases of testcases/TC_komp_hideui263.md inside a run of komp_run.ps1: cases.py <run folder> <step> [<step> ...]

  state             layers, frame counter, cursor, menu flag, cell
  del               press Delete, then state
  del2              two presses 0.1 s apart, the game must be in front already
  reload            load the changed script of the mod again
  shot:<name>       a frame
  third | first     point of view
  turn              look back the way the hero came from (the door after coc)
  use               press E, the ordinary use key, then state after 1.5 s and after 8 s
  npc               stand in front of the nearest living person and look at them
  esc | tab | j | f5 | f9 | console     ordinary keys
  coc:<cell>        travel, 48 s of rest, because the remote refuses commands after a travel
  repair            the smallest repair of the original: VAltarHud:ToggleHUDVisibility()
  global:<0|1>      VUIStateSubsystem:SetGlobalVisibility
  cmd:<text>        one console line
  wait:<seconds>

Every step prints what was read. A frame is judged by eye. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp_hideui263.md]
"""
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from komp_live import Live, scene, user  # noqa: E402

STATE = r"""
 local out={}
 local function add(name,f) local ok,v=pcall(f) out[#out+1]=name.."="..(ok and tostring(v) or "?") end
 local hud=FindFirstOf("VAltarHud")
 local pc=controller()
 add("sameHud",function() return pc.MyHUD:GetAddress()==hud:GetAddress() end)
 add("huds",function() return #(FindAllOf("VAltarHud") or {}) end)
 local layout=hud:GetPrimaryGameLayout()
 add("layouts",function() return #(FindAllOf("WBP_PrimaryGameLayout_C") or {}) end)
 add("layout",function() return ("%.1f/%d"):format(layout:GetRenderOpacity(),layout:GetVisibility()) end)
 for _,n in ipairs({"GameStack","MenuStack","GameMenuStack","ModalStack","FadeWidgetStack","LoadingScreenStack"}) do
  add(n,function() return ("%.1f/%d"):format(layout[n]:GetRenderOpacity(),layout[n]:GetVisibility()) end)
 end
 add("counter",function() local c=FindFirstOf("AltarGraphicsSettingsDebugInfo") return ("%.1f/%s"):format(c:GetRenderOpacity(),tostring(c:IsVisible())) end)
 add("cursor",function() local c=FindFirstOf("VAltarCursor") return ("%.1f/%s/%d"):format(c:GetRenderOpacity(),tostring(c:IsVisible()),c:GetVisibility()) end)
 add("mouse",function() return pc.bShowMouseCursor end)
 add("menu",function() return FindFirstOf("VAltarUISubsystem"):IsMenuVisible() end)
 add("global",function() return FindFirstOf("VUIStateSubsystem"):GetGlobalVisibility() end)
 add("cell",function() return pc:K2_GetPawn().TESRefComponent.CellNameAtRuntime:ToString() end)
 add("at",function() local l=pc:K2_GetPawn():K2_GetActorLocation() return ("%.0f,%.0f,%.0f"):format(l.X,l.Y,l.Z) end)
 return table.concat(out," ")
"""
TURN = """local pc=controller() local r=pc:GetControlRotation()
 pc:SetControlRotation({Pitch=0,Yaw=r.Yaw+180,Roll=0}) return "turned" """
REPAIR = """local h=FindFirstOf("VAltarHud") local ok,e=pcall(function() h:ToggleHUDVisibility() end) return tostring(ok).." "..tostring(e)"""
GLOBAL = """local s=FindFirstOf("VUIStateSubsystem") local ok,e=pcall(function() return s:SetGlobalVisibility(arg=="1") end) return tostring(ok).." "..tostring(e)"""
NPC = """local pc=controller() local h=pc:K2_GetPawn() local a=h:K2_GetActorLocation() local best,far
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and p:GetAddress()~=h:GetAddress() and valid(p.ActorValuesPairingComponent) and p.ActorValuesPairingComponent:GetIntModifiedActorValue(8)>0 then
   local b=p:K2_GetActorLocation() local d=math.sqrt((a.X-b.X)^2+(a.Y-b.Y)^2)
   if not far or d<far then best,far=p,d end
  end
 end
 if not best then return "nobody" end
 local b=best:K2_GetActorLocation() local dx,dy=(a.X-b.X)/far,(a.Y-b.Y)/far
 h:K2_TeleportTo({X=b.X+dx*110,Y=b.Y+dy*110,Z=b.Z+10},h:K2_GetActorRotation())
 pc:SetControlRotation({Pitch=-2,Yaw=math.deg(math.atan(-dy,-dx)),Roll=0})
 return best:GetFullName():match("[^.]+$").." was "..math.floor(far)"""
KEYS = {"del": 0x2E, "esc": 0x1B, "tab": 0x09, "j": 0x4A, "f5": 0x74, "f9": 0x78, "console": 0xC0}


def main(folder, steps):
    g = Live(folder)
    quiet = g.say
    g.say = lambda *a: None

    def state(label):
        text = g.lua(STATE)
        quiet(label, text.removeprefix("OK ").strip())

    for step in steps:
        name, _, arg = step.partition(":")
        if name == "state":
            state("state")
        elif name == "reload":
            quiet("reload", g.lua('RestartMod("KrinikOblivionHideUI") return "queued"'))
            time.sleep(2)
        elif name == "del2":
            for _ in range(2):
                user.keybd_event(0x2E, user.MapVirtualKeyW(0x2E, 0), 0, 0)
                time.sleep(.05)
                user.keybd_event(0x2E, user.MapVirtualKeyW(0x2E, 0), 2, 0)
                time.sleep(.05)
            time.sleep(.6)
            state("del2")
        elif name in KEYS:
            g.key(KEYS[name])
            time.sleep(.6)
            state(name)
        elif name == "shot":
            g.still(arg, 1920)
            quiet("shot", arg)
        elif name in ("third", "first"):
            quiet(name, g.probe(name))
            time.sleep(1)
        elif name == "turn":
            g.lua(TURN)
            time.sleep(1.2)
            state("turn")
        elif name == "npc":
            quiet("npc", g.lua(NPC))
            time.sleep(1.2)
        elif name == "use":
            g.key(0x45)
            time.sleep(1.1)
            state("use +1.5 s")
            time.sleep(6.5)
            state("use +8 s")
        elif name == "coc":
            assert scene.send("kcscmd", "coc " + arg) == "OK submitted"
            time.sleep(48)
            state("coc " + arg)
        elif name == "repair":
            quiet("repair", g.lua(REPAIR))
            time.sleep(1)
            state("repair")
        elif name == "global":
            quiet("global", g.lua(GLOBAL, arg))
            time.sleep(1)
            state("global " + arg)
        elif name == "cmd":
            quiet(arg, scene.send("kcscmd", arg))
            time.sleep(.5)
        elif name == "wait":
            time.sleep(float(arg))
        else:
            raise SystemExit("unknown step " + step)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
