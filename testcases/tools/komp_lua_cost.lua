-- A stopwatch in front of a script of UE4SS, komp_lua_cost.py puts it there for one run. Never a part of the pack.
-- Every function a script hands to UE4SS, a hook, a timer, a notice of a new object, is timed from outside, and every search for objects by itself.
-- os.clock ticks in whole milliseconds on Windows. Over thousands of calls the sum is right all the same, a single call is known to a millisecond only.
local clock = os.clock
local mod = "unknown"
for level = 2, 6 do
    local here = debug.getinfo(level, "S")
    mod = here and here.source:match("Mods[/\\]+([^/\\]+)") or mod
end
local rows, searches, depth, last, number = {}, {}, 0, clock(), 0

local function add(home, label, seconds)
    local r = home[label]
    if not r then r = {0, 0, 0, 0} home[label] = r end
    r[1], r[2] = r[1] + 1, r[2] + seconds
    if seconds > r[3] then r[3] = seconds end
    if seconds >= 0.0015 then r[4] = r[4] + 1 end   -- two ticks. One tick is no proof: a call of 0.1 ms meets the edge of a tick once in ten
end

local function report(now)
    number = number + 1
    for kind, home in pairs({work = rows, search = searches}) do
        for label, r in pairs(home) do
            print(("[KOMPCOST] %s|%d|%s|%.1f|%s|%d|%.3f|%.3f|%d\n"):format(mod, number, kind, now - last, label:gsub("[|\n]", " "), r[1], r[2] * 1000, r[3] * 1000, r[4]))
        end
    end
    rows, searches, last = {}, {}, now
end

local function timed(label, work)
    return function(...)
        depth = depth + 1
        local began = clock()
        local answer = table.pack(pcall(work, ...))
        local now = clock()
        depth = depth - 1
        if depth == 0 then
            add(rows, label, now - began)
            if now - last >= 10 then report(now) end
        end
        if not answer[1] then error(answer[2], 0) end
        return table.unpack(answer, 2, answer.n)
    end
end

for name, original in pairs(_G) do
    if type(original) == "function" and (name:find("^Register") or name:find("^ExecuteInGameThread") or name:find("^LoopInGameThread") or name == "NotifyOnNewObject"
        or name == "LoopAsync" or name == "ExecuteAsync" or name == "ExecuteWithDelay") then
        _G[name] = function(...)
            local given = table.pack(...)
            local label = name .. " " .. (type(given[1]) == "string" and given[1] or "line " .. debug.getinfo(2, "l").currentline)
            for i = 1, given.n do if type(given[i]) == "function" then given[i] = timed(label, given[i]) end end
            return original(table.unpack(given, 1, given.n))
        end
    elseif type(original) == "function" and (name == "FindAllOf" or name == "FindFirstOf" or name == "FindObjects" or name == "FindObject" or name == "ForEachUObject"
        or name == "StaticFindObject" or name == "LoadAsset") then
        _G[name] = function(...)
            local began = clock()
            local answer = table.pack(original(...))
            add(searches, name .. " " .. tostring((select(1, ...))), clock() - began)
            return table.unpack(answer, 1, answer.n)
        end
    end
end
