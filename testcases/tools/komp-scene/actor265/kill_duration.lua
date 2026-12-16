-- Run the packaged script against controlled callbacks, with no game writes.
local callbacks, calls, clock = {}, {}, 0
local function obj(name)
    return {IsValid=function() return true end, GetFullName=function() return name end}
end
local hero,other,target = obj("player"), obj("other"), obj("target")
local api = {SetGlobalTimeDilation=function(_,_,scale) calls[#calls+1]=scale end}
function FindFirstOf() return hero end
function StaticFindObject() return api end
function RegisterHook(name,fn) callbacks[name:match(":(%w+)$")]=fn end
package.preload.UEHelpers=function() return {GetPlayer=function() return hero end} end
os.clock=function() return clock end
local function ref(v) return {get=function() return v end} end
local function hit(source)
    callbacks.OnCombatHitDealt(nil,ref({Attacker=source,Target=target}))
end
local duration=assert(tonumber(arg[2]))
assert(loadfile(arg[1]))()
callbacks.ClientRestart()
hit(other)
callbacks.DoRagdoll(ref(target))
assert(#calls==0)
for i=1,2 do
    clock=10*i
    hit(hero)
    callbacks.DoRagdoll(ref(other))
    assert(#calls==2*i-2)
    callbacks.DoRagdoll(ref(target))
    assert(#calls==2*i-1 and calls[#calls]==0.1)
    clock=10*i+duration-0.001
    callbacks.ReceiveTick()
    assert(#calls==2*i-1)
    clock=10*i+duration
    callbacks.ReceiveTick()
    callbacks.ReceiveTick()
    assert(#calls==2*i and calls[#calls]==1)
end
print("PASS",duration,"seconds, 0.1 speed, 2 cycles, unrelated hit and other target ignored")
