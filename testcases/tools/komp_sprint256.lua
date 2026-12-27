-- Load the entire Tweaks script and exercise the real event callbacks.
local pending,states,scans={}, {}, 0
local events={}
function StaticFindObject() return {} end
function RegisterHook(path,fn) events[path]=fn end
function NotifyOnNewObject(path,fn) events[path]=fn end
function ExecuteInGameThread(fn) fn() end
function ExecuteInGameThreadAfterFrames(n,fn) assert(n==3); pending[#pending+1]=fn end
function LoopAsync(period,fn) assert(period==500 and not counter); counter=fn end
function FindAllOf(name)
    if name=="WBP_BasicDebugInfo_C" then return {} end
    assert(name=="ASP_CameraSettings_C")
    scans=scans+1
    return states
end
local function make(name,a,b,c)
    local function offset(n)
        return {DesiredOffsetToAddFieldOfView=n,DesiredArmLength=310,TransitionDuration=0.8}
    end
    return {IsValid=function()return true end,GetFullName=function()return name end,
        CameraSettings={FirstPersonCameraSettingData=offset(a),ThirdPersonCameraSettingDataClose=offset(b),
            ThirdPersonCameraSettingDataFar=offset(c)}}
end
local function check(m,a,b,c)
    local t=m.CameraSettings
    assert(t.FirstPersonCameraSettingData.DesiredOffsetToAddFieldOfView==a)
    assert(t.ThirdPersonCameraSettingDataClose.DesiredOffsetToAddFieldOfView==b)
    assert(t.ThirdPersonCameraSettingDataFar.DesiredOffsetToAddFieldOfView==c)
    for _,v in pairs(t) do assert(v.DesiredArmLength==310 and v.TransitionDuration==0.8) end
end
local function tick()
    assert(#pending==1)
    table.remove(pending)()
end
local path="ASP_CameraSettings_C /Game/Maps/World/L_Tamriel.L_Tamriel:PersistentLevel.BP_AltarPlayerCameraManager_C_1.State Machine.AST_Sprinting_C_2.ASP_CameraSettings_C_5"
dofile(arg[1])
local created=assert(events["/Game/Dev/StateMachine/Camera/AST_Sprinting.AST_Sprinting_C"])
local restart=assert(events["/Script/Engine.PlayerController:ClientRestart"])
tick()
local actual=make(path,4.5,3,3)
local aiming=make(path:gsub("Sprinting","Zooming"),4.5,3,3)
local changed=make(path,4.5,2,3)
local template=make("Default__AST_Sprinting_C",4.5,3,3)
states={{IsValid=function()return false end},actual,aiming,changed,template}
created();restart();created();tick()
check(actual,0,0,0);check(aiming,4.5,3,3);check(changed,4.5,2,3);check(template,4.5,3,3)
restart();tick();check(actual,0,0,0)
local replacement=make(path,4.5,3,3)
states={replacement}
restart();tick();check(replacement,0,0,0)
assert(scans==4 and #pending==0)
print("PASS: live identity, camera changes, incompatible state, repeated attachment, reload")
