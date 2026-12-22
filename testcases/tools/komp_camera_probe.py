"""First look at the camera distance in the live game: komp_camera_probe.py <run folder> <part>.

Parts, in this order. Each one is its own request, so a crash names its culprit (EXP-0403).
  names    functions of the player controller and the camera manager with their parameters
  states   lengths, times and offsets of every live camera state, the current state and view
  listen   log lines from every event that could see the wheel, until the game exits
  wheel    turns the wheel by one notch in the world and reads view and arm length after each, needs listen
Read-only for the game except `wheel`, which sends real mouse input. Research: OblivionRemastered feature/camera-wheel,
researches/NEW_camera_wheel.md.

[TESTED: 2026-12-22 · all four parts answered, testcases/reports/2026-12-22_camera_wheel_look.md]
"""
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_live import Live, user  # noqa: E402

NAMES = r"""
 local out={}
 local function describe(path)
  local class=StaticFindObject(path)
  if not valid(class) then out[#out+1]="missing "..path return end
  while valid(class) do
   local name=class:GetFName():ToString()
   if name=="PlayerController" or name=="PlayerCameraManager" or name=="Actor" then break end
   out[#out+1]="== "..name
   class:ForEachFunction(function(f)
    local n=f:GetFName():ToString()
    local low=n:lower()
    if low:find("pov") or low:find("camera") or low:find("wheel") or low:find("transition") or low:find("anykey") then
     local args={}
     f:ForEachProperty(function(p) args[#args+1]=p:GetFName():ToString()..":"..p:GetClass():GetFName():ToString() end)
     out[#out+1]="  "..n.."("..table.concat(args,", ")..")"
    end
   end)
   class=class:GetSuperStruct()
  end
 end
 describe("/Game/Dev/Controllers/BP_AltarPlayerController.BP_AltarPlayerController_C")
 describe("/Game/Dev/Controllers/BP_AltarPlayerCameraManager.BP_AltarPlayerCameraManager_C")
 return table.concat(out,"\n")
"""

VIEW = r"""
 local function view()
  local pc=controller()
  local arm=pc:K2_GetPawn().ThirdPersonCameraSpringArmComponent
  local machine=pc.PlayerCameraManager.StateMachineComponent.StateMachineInstance
  local state=machine
  for _=1,4 do
   local next_=valid(state) and state.CurrentState
   if not valid(next_) then break end
   state=next_
   if not state:GetFName():ToString():find("^ASM_") then break end
  end
  return ("POV=%s wanted=%s locked=%s arm=%.1f state=%s"):format(tostring(pc.POV),tostring(pc.WantedPOV),
   tostring(pc.bIsPOVChangeLocked),arm.TargetArmLength,valid(state) and state:GetFName():ToString() or "-")
 end
"""

STATES = VIEW + r"""
 local out={view()}
 local owner=controller().PlayerCameraManager:GetFullName():gsub("^%S+ ","")
 local seen=0
 controller().PlayerCameraManager.StateMachineComponent.StateInstances:ForEach(function(_,value)
  local s=value:get()
  seen=seen+1
  local name=s:GetFName():ToString()
  if name:find("^AST_") then
   local d=s.CameraSettings
   local function side(x) return ("%.0f in %.2f s lag %.0f max %.0f socket %.0f %.0f %.0f"):format(x.DesiredArmLength,x.TransitionDuration,
    x.PositionLagSpeed,x.CameraLagMaxDistance,x.DesiredSocketOffset.X,x.DesiredSocketOffset.Y,x.DesiredSocketOffset.Z) end
   out[#out+1]=name:gsub("_C_%d+$","").." | close "..side(d.ThirdPersonCameraSettingDataClose).." | far "..
    side(d.ThirdPersonCameraSettingDataFar).." | always close "..tostring(d.bAlwaysUseCloseThirdPersonSetting)
  end
 end)
 out[#out+1]="states in the map "..seen.." of "..owner
 return table.concat(out,"\n")
"""

LISTEN = r"""
 if KompCameraListen then return "already listening" end
 KompCameraListen=true
 local out={}
 local function hook(path,read)
  if not valid(StaticFindObject(path)) then out[#out+1]="missing "..path return end
  local ok,err=pcall(RegisterHook,path,function(...)
   local fine,text=pcall(read,...)
   print("[KompCamera] "..path:match("[^:]+$").." "..tostring(text).."\n")
  end)
  out[#out+1]=(ok and "hooked " or "refused ")..path..(ok and "" or " "..tostring(err))
 end
 local bp="/Game/Dev/Controllers/BP_AltarPlayerController.BP_AltarPlayerController_C:"
 for _,n in ipairs({"1","2"}) do
  hook(bp.."InpActEvt_AnyKey_K2Node_InputKeyEvent_"..n,function(_,key) return key:get().KeyName:ToString() end)
 end
 for path in arg:gmatch("%S+") do hook(path,function(_,first)
  local ok,value=pcall(function() return first:get() end)
  return ok and type(value)~="userdata" and tostring(value) or "called"
 end) end
 return table.concat(out,"\n")
"""


def main(run, part, *extra):
    g = Live(run)
    if part == "names":
        print(g.lua(NAMES, label="camera_names"))
    elif part == "states":
        print(g.lua(STATES, label="camera_states"))
    elif part == "listen":
        # The native handlers are given by their full paths, taken from the answer of `names`.
        print(g.lua(LISTEN, " ".join(extra), label="camera_listen"))
    elif part == "wheel":
        g.ready()
        g.focus()
        print("before", g.lua(VIEW + " return view()"))
        for step in (-1, -1, -1, 1, 1, 1, 1):
            user.mouse_event(0x800, 0, 0, 120 * step, 0)
            time.sleep(1.4)
            print("notch", step, g.lua(VIEW + " return view()"))
    else:
        raise SystemExit("unknown part " + part)


if __name__ == "__main__":
    main(*sys.argv[1:])
