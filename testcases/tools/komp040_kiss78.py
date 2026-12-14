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
local mqk={IsValid=function() return true end,FormIds=slots,ComputeItemToEquip=function() end,SetIcon=function() end}
local sys={ExecuteConsoleCommand=function(_,_,line) calls[#calls+1]=tostring(line) end}
function FindFirstOf(name) if name=="WBP_MQK_C" then return mqk end end
function StaticFindObject() return sys end
package.loaded.UEHelpers={GetPlayerController=function() return {player={},IsValid=function()return true end} end}
''','''
fire("LoadInstanceOfLevels")
keys[2]();fire("ReceiveTick")
local blank=#calls
keys[1]();fire("ReceiveTick")
local selected=#calls
keys[2]();fire("ReceiveTick")
return blank,selected,#calls,table.concat(calls,",")
''')
if args.fixed:
    if mqk!=(0,1,1,"player.equipitem 00038015"):raise ValueError("Empty quick slot dispatched an action")
elif mqk[:3]!=(1,2,3):raise ValueError("Control no longer exposes the stale command")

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
