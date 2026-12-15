"""Replay eligibility checks from the installed Full Lua sources in a test VM."""
from pathlib import Path
import argparse
import hashlib
import json
import sys

parser=argparse.ArgumentParser()
parser.add_argument("catalog",type=Path)
parser.add_argument("--lupa",type=Path)
parser.add_argument("--fixed",action="store_true")
parser.add_argument("--optimized",action="store_true",help="Expect the camera and name editor changes too")
args=parser.parse_args()
if args.lupa:
    sys.path.insert(0,str(args.lupa.resolve()))
from lupa.lua54 import LuaRuntime

cat=json.loads(args.catalog.read_bytes())
profile,=[p for p in cat["profiles"] if p["id"]=="full" and p["language"]=="ru"]
modules={}
for k in profile["artifacts"]:
    a=cat["artifacts"][k]
    if "/ue4ss/Mods/" not in a["path"] or not a["path"].endswith(".lua"):
        continue
    data=(args.catalog.parent/a["source"]).read_bytes()
    if hashlib.sha256(data).hexdigest()!=a["sha256"]: raise ValueError(k)
    name=a["path"].split("/ue4ss/Mods/")[1]
    modules[name]=data.decode("utf-8-sig")
print("Lua",len(modules),sorted(set(s.partition("/")[0] for s in modules)))


def replay(mod, setup, test):
    vm=LuaRuntime()
    vm.execute('''
hooks, keys = {}, {}
local function bind(key, fn)
    hooks[key]=hooks[key] or {}
    table.insert(hooks[key], fn)
end
function RegisterHook(path, fn) bind(path:match("([^:]+)$"), fn) end
function RegisterKeyBind(key, fn) keys[key]=fn end
function NotifyOnNewObject(...) end
function fire(event,...) for _,f in ipairs(hooks[event] or {}) do f(...) end end
function ExecuteInGameThread(fn) fn() end
function ExecuteWithDelay(_,fn) fn() end
function ExecuteInGameThreadWithDelay(_,fn) fn() end
function print(...) end
''')
    vm.execute(setup)
    source, = [v for k,v in modules.items() if k.casefold()==(mod+"/Scripts/main.lua").casefold()]
    vm.execute(source)
    result=vm.execute(test)
    print(mod,result)
    return result


mqk=replay("MoreQuickKeys",'''
Key={Z=1,X=2,V=3,G=4,H=5,Y=6,B=7,N=8}
calls={}
local slots={{ToString=function() return "00038015" end},{ToString=function() return "" end}}
local mqk={IsValid=function() return true end,IsVisible=function()return false end,FormIds=slots,ComputeItemToEquip=function() end,SetIcon=function() end,LoadSlots=function()end}
local sys={ExecuteConsoleCommand=function(_,world,line,pc,keep)
    if pc.Player and world==pc.Player then assert(keep==true) end
    calls[#calls+1]=tostring(line)
end}
function FindFirstOf(name) if name=="WBP_MQK_C" then return mqk end end
function StaticFindObject() return sys end
package.loaded.UEHelpers={GetPlayerController=function() return {player={},Player={},IsValid=function()return true end} end}
''','''
fire("LoadInstanceOfLevels")
keys[2]();fire("ReceiveTick")
local blank=#calls
keys[1]();fire("ReceiveTick")
local selected=#calls
keys[2]();fire("ReceiveTick")
return blank,selected,#calls,table.concat(calls,",")
''')
if args.fixed or args.optimized:
    if mqk!=(0,1,1,"player.equipitem 00038015"):raise ValueError("Empty quick slot dispatched an action")
    lifecycle=replay("MoreQuickKeys",'''
Key={Z=1,X=2,V=3,G=4,H=5,Y=6,B=7,N=8}
local menu=false
local calls,loads,icons,presses,saves=0,0,0,0,0
local p={Player={},IsValid=function()return true end}
local widget
local function valid()return true end
local icon={IsValid=valid,IsA=valid,GetFullName=function()return "Texture2D /Game/Test.Ring" end}
local hovered={IsValid=valid,GetHoveredObjectTESForm=function()
    return {IsValid=valid,GetHexFormID=function()return {ToString=function()return "00038015" end} end}
end}
local menuModel={IsValid=valid,GetInventory=function()
    return {{get=function()return {InventoryIndex=12,Icon=icon} end}}
end}
function FindFirstOf(name)
    if name=="VItemDetailsViewModel" then return hovered end
    if name=="VInventoryMenuViewModel" then return menuModel end
    return widget
end
function FName(path)return {ToString=function()return path end} end
function prepare()
    local ids={}
    local loaded=false
    for i=1,8 do ids[i]={ToString=function()return i==1 and "00038015" or "" end} end
    local image={IsValid=valid,SetOpacity=function(self,x)self.opacity=x end,
        SetBrushFromTexture=function(self,t)self.texture=t end}
    widget={FormIds=ids,IconPaths={FName("None")},Slot1=image,IsValid=valid,IsVisible=function()return menu end,
        LoadSlots=function()loaded=true;loads=loads+1 end,SetIcon=function()icons=icons+1 end,
        SaveSlots=function()assert(loaded);saves=saves+1 end,
        ComputeItemToEquip=function()assert(loaded);presses=presses+1 end}
end
function retire()widget.IsValid=function()return false end;widget=nil end
function assign(v)menu=v end
function verifyIcon()assert(widget.Slot1.opacity==1 and widget.Slot1.texture==icon)end
function totals()return calls,loads,icons,presses,saves end
local sys={ExecuteConsoleCommand=function(_,world,line,pc,keep)
    assert(world==p.Player and pc==p and keep==true and line=="player.equipitem 00038015")
    calls=calls+1
end}
function StaticFindObject(name)if name=="/Game/Test.Ring" then return icon end return sys end
package.loaded.UEHelpers={GetPlayerController=function()return p end}
pending={}
function ExecuteInGameThread(fn)table.insert(pending,fn)end
function flush()for _,fn in ipairs(pending) do fn() end pending={} end
''','''
fire("LoadInstanceOfLevels")
prepare();fire("OnLoadFinished")
fire("RegisterSendItemHoverHandler",nil,{get=function()return 12 end})
assign(true)
fire("RegisterSendItemHoverHandler",nil,{get=function()return 3 end})
fire("RegisterSendItemHoverHandler",nil,{get=function()return 4 end})
keys[1]();flush();verifyIcon();assign(false)
for i=1,8 do keys[i]() end;flush()
keys[1]();fire("LoadInstanceOfLevels");flush()
retire();fire("OnLoadFinished");prepare();fire("OnSaveStarted")
retire();fire("OnLoadFinished");prepare();keys[2]();flush();fire("OnSaveStarted")
retire();prepare();fire("LoadInstanceOfLevels");fire("OnSaveStarted")
retire();prepare();fire("LoadInstanceOfLevels");keys[2]();flush()
assert(not hooks.ReceiveTick)
return totals()
''')
    if lifecycle!=(1,5,2,11,3):raise ValueError("Late widget, assignment or load boundary failed")
elif mqk[:3]!=(1,2,3):raise ValueError("Control no longer exposes the stale command")

if args.optimized:
    camera=replay("PlayerCamera",'''
local function valid()return true end
writes,views=0,0
local function tracked(x)
    return setmetatable({},{__index=x,__newindex=function(_,k,v)writes=writes+1;x[k]=v end})
end
local function pawn()
    return tracked({IsValid=valid,IsPlayerControlled=valid,FirstPersonCameraSpringArmComponent={
        IsValid=valid,IsVisible=function()views=views+1;return firstPerson end},
        ThirdPersonCameraSpringArmComponent=tracked({IsValid=valid}),
        CharacterMovement=tracked({IsValid=valid}),bInCombatStance=false})
end
firstPerson=false
actor=pawn()
ctx={get=function()return actor end}
function respawn()actor=pawn()end
function StaticFindObject()return {IsValid=valid,GetAddress=function()return 123 end}end
''','''
fire("ClientRestart");fire("ReceiveTick",ctx)
assert(writes==4 and actor.ThirdPersonCameraSpringArmComponent.bUsePawnControlRotation)
fire("ClientRestart");fire("ReceiveTick",ctx)
assert(writes==4 and #hooks.ReceiveTick==1)
actor.bUseControllerRotationYaw=true
fire("ReceiveTick",ctx)
assert(writes==6 and not actor.bUseControllerRotationYaw)
firstPerson=true;fire("ReceiveTick",ctx)
assert(writes==10 and actor.bUseControllerRotationYaw and not actor.CharacterMovement.bOrientRotationToMovement)
firstPerson=false;actor.bInCombatStance=true;fire("ReceiveTick",ctx)
assert(writes==13 and actor.CharacterMovement.bUseControllerDesiredRotation)
respawn();fire("ClientRestart");fire("ReceiveTick",ctx)
return writes,views,#hooks.ReceiveTick
''')
    if camera!=(17,6,1):raise ValueError("Camera transition or duplicate registration")
    names=replay("KrinikOblivionRussianNames",'''
searches,writes,blank=0,0,true
function NotifyOnNewObject(_,fn)created=fn end
function ExecuteInGameThreadAfterFrames(_,fn)pending=fn end
function FString(s)return s end
function StaticFindObject()return {IsValid=function()return true end,GetAddress=function()return 99 end}end
local set={"A","ё"}
local vm={IsValid=function()return true end,GetAddress=function()return 10 end,
    GetFullName=function()return "name" end,ShouldCheckForWhiteSpaceOnly=function()return blank end,
    SetShouldCheckForWhiteSpaceOnly=function(_,x)blank=x end,ValidCharactersStrings={
    ForEach=function(_,fn)for _,s in ipairs(set) do fn(nil,{get=function()
        return {ToString=function()return s end}
    end}) end end},
    SetValidCharacters=function(_,items)set=items;writes=writes+1 end}
local editor={IsValid=function()return true end}
function visit()fire("GoToPage",{get=function()return editor end})end
function edit(s)
    fire("SetUserInputText",{get=function()return vm end},{get=function()return {ToString=function()return s end} end})
    return blank
end
function ready()editor.PageSwitcher={OverviewPage={PlayerNameEditableText={VAltarEditableTextViewModel=vm}}}end
function FindAllOf()searches=searches+1;if absent then return {} end;return {editor}end
function alphabet()return table.concat(set)end
''','''
assert(searches==0 and not pending)
absent=true;created();created();pending();absent=false
created();pending();pending();pending();pending()
assert(writes==0);ready();visit()
assert(not edit("Я Я") and edit("   ") and not edit("Ёж Алёша") and edit("") and edit("A B"))
created();pending()
return searches,writes,alphabet()
''')
    if names[:2]!=(6,1) or set(names[2])!=set("AЁё"+''.join(map(chr,range(0x410,0x450)))):
        raise ValueError("Startup cost or Cyrillic alphabet")
    sys.exit(0)

camera=replay("PlayerCamera",'''
writes,views=0,0
local function tracked(x)
    return setmetatable(x,{__newindex=function()writes=writes+1 end})
end
local function valid() return true end
local player=tracked({IsValid=valid,FirstPersonCameraSpringArmComponent={IsVisible=function()views=views+1;return false end},
    ThirdPersonCameraSpringArmComponent=tracked({IsValid=valid}),CharacterMovement=tracked({IsValid=valid}),bInCombatStance=false})
local controller={Character=player,IsValid=valid}
function FindFirstOf()return controller end
''','''
fire("ClientRestart")
fire("ReceiveTick")
local first=writes
fire("ReceiveTick")
local second=writes
fire("ClientRestart")
fire("ReceiveTick")
return first,second-first,writes-second,views,#hooks.ReceiveTick
''')
if camera!=(4,4,8,8,2):raise ValueError("Recheck actual camera code")

names=replay("KrinikOblivionRussianNames",'''
searches=0
function LoopAsync(_,fn) for i=1,100 do if fn() then return end end;error("unbounded") end
function FindAllOf() searches=searches+1;return {} end
''',"return searches")
if names!=36:raise ValueError("Recheck editor startup")
