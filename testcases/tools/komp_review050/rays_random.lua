-- Random choices, levels, lights, worlds and refused commands over WaterRays.lua: lua rays_random.lua <Scripts> <test_water_rays.lua> [plays] [refusals of 1000]
-- After the storm the engine obeys again, the player switches the row once to the other side and back. Then every value has to be the one of his choice.
local file = assert(io.open(arg[2], "rb")):read("a")
local head = file:sub(1, file:find("local cases = {}", 1, true) - 1)
local tail = [=[
local plays, refuse = tonumber(arg[3] or 2000), tonumber(arg[4] or 30)
local broken, refused = 0, false
local settled = arg[5] == "settled"      -- the light is switched only when the module is through
frames = function(count)
    for _ = 1, count do
        local now = queue
        queue = {}
        for _, job in ipairs(now) do
            job[1] = job[1] - 1
            if job[1] <= 0 then pcall(job[2]) else queue[#queue+1] = job end
        end
    end
end
local real = system.ExecuteConsoleCommand
system.ExecuteConsoleCommand = function(a, b, line, ...)
    if refused and math.random(1000) <= refuse then error("refused " .. line) end
    return real(a, b, line, ...)
end
local function stock(n, own)
    local want = {}
    for k, v in pairs(STOCK) do want[k] = v end
    want[OWN], want[LEVEL], want[RAYS] = own, n, own
    for k, v in pairs(({[0]={Allow=0},{Allow=0},{Allow=1,DownsampleFactor=2,MaxRoughnessToTraceForFoliage=0.2},{Allow=1,DownsampleFactor=1,MaxRoughnessToTraceForFoliage=0.4}})[n]) do want[R..k] = v end
    return want
end
local kinds = {}
for seed = 1, plays do
    math.randomseed(seed)
    local own, lvl, trace = math.random(0, 1), 3, {}
    local water = fresh({[OWN]=own, [RAYS]=own})
    refused = true
    for _ = 1, math.random(1, 9) do
        local what = math.random(6)
        local ok = pcall(function()
            if what <= 2 then local v = math.random(2) == 1 trace[#trace+1] = v and "on" or "off" water.choose(v)
            elseif what == 3 then lvl = math.random(0, 3) trace[#trace+1] = "level" .. lvl level(water, lvl)
            elseif what == 4 then if settled then frames(200) end own = 1 - own trace[#trace+1] = "light" .. own cvars[OWN], cvars[RAYS] = own, own water.follow()
            elseif what == 5 then trace[#trace+1] = "world" copies[#copies+1] = piece() water.world()
            else trace[#trace+1] = "wait" end
        end)
        if not ok then trace[#trace] = trace[#trace] .. "!" end
        local n = math.random(0, 120)
        trace[#trace+1] = "f" .. n
        frames(n)
    end
    refused = false
    frames(400)
    local calm = clash
    clash = nil
    local final = math.random(2) == 1
    -- on the two lower levels nobody reads these two, the reflections are off
    for _, k in ipairs({"DownsampleFactor", "MaxRoughnessToTraceForFoliage"}) do STAYS[R..k] = lvl < 2 or nil end
    water.choose(not final) frames(300) water.choose(final) frames(300)
    local want = stock(lvl, own)
    local ok, why = pcall(function()
        if final then
            for k, v in pairs(WATER) do want[k] = v end
            if own ~= 0 then for k, v in pairs(LIGHT) do want[k] = v end end
            want["r.RayTracing.Nanite.ForceUpdateVisible"] = 1
            same(want) near(true)
        else
            same(want, STAYS) near(false)
        end
        assert(not clash, "the ray world was changed under running rays: " .. tostring(clash))
    end)
    if not ok then
        broken = broken + 1
        local kind = (final and "on: " or "off: ") .. tostring(why):gsub("^.-: ", "", 1)
        kinds[kind] = kinds[kind] or {0, seed, table.concat(trace, " ")}
        kinds[kind][1] = kinds[kind][1] + 1
    end
    if calm then local k = "in the storm, ray world under running rays: " .. calm kinds[k] = kinds[k] or {0, seed, table.concat(trace, " ")} kinds[k][1] = kinds[k][1] + 1 end
end
io.write(plays, " plays, ", refuse, " of 1000 commands refused, ", broken, " end wrong\n")
for k, v in pairs(kinds) do io.write("  ", v[1], " times · ", k, " · first seed ", v[2], ": ", v[3], "\n") end
]=]
local chunk, err = load(head .. tail, "fuzz")
assert(chunk, err)
chunk()
