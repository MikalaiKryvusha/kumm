-- Pure test doubles. Read the actual Lua callback, simulate missing and stale endpoints.
local script = assert(arg[1])
local ticket = "a1234567890123456789012345678901"
local function obj(id)
    return {GetAddress=function() return id end}
end
local pc, console, viewport = obj(99), obj(100), obj(101)
pc.Player = {ViewportClient=viewport}
viewport.ViewportConsole = console
local env = setmetatable({arg=ticket,controller=function() return pc end,
                          valid=function(x) return x~=nil end}, {__index=_G})
local probe = assert(loadfile(script, "t", env))
assert(probe() == "CONSOLE47 unavailable")
console.ScrollbackText = {"test", {ToString=function()return "GetQuestRunning 00034EA2" end},
                          "GetQuestRunning >> 1.00"}
assert(probe() == "CONSOLE47 "..ticket.." 99 100 3\ntest\nGetQuestRunning 00034EA2\nGetQuestRunning >> 1.00")
console.ScrollbackText = {"1","2","3","4","5","6","7","8","9"}
assert(probe() == "CONSOLE47 "..ticket.." 99 100 9\n2\n3\n4\n5\n6\n7\n8\n9")
console.ScrollbackText = {"torn\nline"}
assert(probe() == "CONSOLE47 unavailable")
viewport.ViewportConsole = nil
assert(probe() == "CONSOLE47 unavailable")
print("PASS private console callback (mock only)")
