-- Exercise the exported state machine without modifying any live character.
local root=... or "ue4ss/Mods/KrinikOblivionCharacterSaver/Scripts/"
local function run(values,cancel)
    local queue,reads,saved,failed={},0,0,0
    local env=setmetatable({
        -- Since bug 281 the wait belongs to the timer of the game thread. The old call has to fail here.
        ExecuteInGameThreadWithDelay=function(ms,fn) assert(ms==65);queue[#queue+1]=fn end,
        ExecuteWithDelay=function() error("Lua on a second thread") end,
        StaticFindObject=function() return true end,
        FName=function(n) return n end
    },{__index=_G})
    local S=assert(loadfile(root.."shutter.lua","t",env))()
    local m={}
    function m:IsValid() return true end
    function m:GetOwningPlayer() return self end
    function m:K2_GetPawn() return self end
    function m:K2_GetComponentsByClass() return {{get=function() return m end}} end
    function m:GetClass() return self end
    function m:GetFName() return self end
    function m:ToString() return "VHumanoidHeadComponent" end
    function m:GetMorphTarget(name)
        assert(name=="Blink")
        reads=reads+1
        return assert(values[math.min(#values,reads)])
    end
    local active=true
    S.request(function() if active then return m end end,
        function(_,delay) assert(delay==reads-1);saved=saved+1 end,
        function(err) assert(err=="blink");failed=failed+1 end)
    if cancel then active=false end
    while #queue>0 do assert(reads<=7);table.remove(queue,1)() end
    return saved..":"..failed..":"..reads
end
assert(run({0})=="1:0:1")
assert(run({1,.4,.01})=="1:0:3")
assert(run({1})=="0:1:7")
assert(run({1,0},true)=="0:0:1")
return "OK open, wait, timeout, cancellation"
