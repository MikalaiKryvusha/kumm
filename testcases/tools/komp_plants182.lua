-- The distance of the shrubs without the game: komp_plants182.lua <KrinikOblivionGraphics/Scripts/plants.lua> [broken]
-- Case F2 of TC_komp_sliders8.md. A world of holders and groups of plants with the distances of the game, a clock of frames, the calls of the engine counted.
-- With "broken" one part of the script is changed each time, every copy has to fail.
-- GAP: that the engine takes SetCullDistances, draws by it, and that a holder's ReceiveBeginPlay comes when a cell is loaded, is proven in the game only.
local path, broken = arg[1], arg[2] == "broken"
local source = assert(io.open(path, "rb")):read("a"):gsub("\r\n", "\n")
local function yes() return true end

local function run(code)
    local frame, now, loops, timers, errors, calls, busiest, looks = 0, 0, {}, {}, {}, 0, 0, 0
    local asked, most = 0, 0        -- questions whether a group lives, the most of them in one frame
    local world = {["/Script/Altar.VDressingSwitcher"] = {}, ["/Script/Foliage.InstancedFoliageActor"] = {}}
    local all, handles, refuse = {}, 0, 0
    local function group(distance)
        local g = {alive = true, own = distance, InstanceStartCullDistance = 0, InstanceEndCullDistance = distance}
        function g:IsValid() asked = asked + 1 return self.alive end
        function g:SetCullDistances(from, to)
            assert(self.alive, "a dead group was touched")
            assert(math.type(to) == "integer" and math.type(from) == "integer", "the engine wants whole numbers")
            calls = calls + 1
            if refuse > 0 then refuse = refuse - 1 self.refused = true error("the engine has refused") end
            self.refused = nil
            self.InstanceStartCullDistance, self.InstanceEndCullDistance = from, to
        end
        all[#all + 1] = g
        return g
    end
    local function holder(kind, distances)
        local h = {alive = true, groups = {}}
        for _, d in ipairs(distances) do h.groups[#h.groups + 1] = group(d) end
        function h:IsValid() return self.alive end
        function h:K2_GetComponentsByClass()
            assert(self.alive, "a dead holder was opened")
            calls = calls + 1
            local out = {}
            for n, g in ipairs(self.groups) do out[n] = {get = function() return g end} end
            return out
        end
        table.insert(world[kind], h)
        return h
    end
    local env = setmetatable({
        StaticFindObject = function(name)
            return {name = name, GetAllActorsOfClass = function(_, _, kind, out)
                looks = looks + 1
                for n, h in ipairs(world[kind.name]) do out[n] = {get = function() return h end} end
            end}
        end,
        FindFirstOf = function() return {IsValid = yes, GameViewport = {IsValid = yes, World = {IsValid = yes}}} end,
        LoopInGameThreadAfterFrames = function(n, f) assert(n == 1) handles = handles + 1 loops[handles] = f return handles end,
        CancelDelayedAction = function(h) loops[h], timers[h] = nil, nil end,
        MakeActionHandle = function() handles = handles + 1 return handles end,
        RetriggerableExecuteInGameThreadWithDelay = function(h, ms, f) timers[h] = {at = now + ms, f = f} end,
        print = function(s) errors[#errors + 1] = s end,
    }, {__index = _G})
    local Plants = assert(load(code, "plants.lua", "t", env))()
    -- Time goes on: a frame has 10 ms.
    local function wait(ms)
        for _ = 1, ms // 10 do
            frame, now = frame + 1, now + 10
            local before, begin = calls, asked
            for h, t in pairs(timers) do if t.at <= now then timers[h] = nil t.f() end end
            local list = {}
            for h, f in pairs(loops) do list[#list + 1] = {h, f} end
            for _, l in ipairs(list) do if loops[l[1]] then l[2]() end end
            busiest, most = math.max(busiest, calls - before), math.max(most, asked - begin)
        end
    end
    local function idle(what) assert(next(loops) == nil and next(timers) == nil, what .. ": something still works") end
    local function clean(what) assert(#errors == 0, what .. ": " .. tostring(errors[1])) end
    local function right(x, what)
        for _, g in ipairs(all) do
            if g.alive and not g.foreign and not g.refused then
                local want, has = g.own * x, g.InstanceEndCullDistance
                assert(x == 1 and has == g.own or x ~= 1 and math.abs(has - want) <= 13, ("%s: a group of %d has %d, not %d"):format(what, g.own, has, want))
            end
        end
    end

    -- Every distance of the game at every place of the slider and back, by way of another place too.
    local steps = {}
    for n = 8, 40 do steps[#steps + 1] = n * 5 / 100 end
    for _, d in ipairs({7500, 10000, 15000, 20000, 6000, 8000, 12000, 16000}) do
        assert(Plants.goal(d, 1) == d, "1 is not the world of before")
        for _, a in ipairs(steps) do
            local first = Plants.goal(d, a)
            assert(math.abs(first - d * a) <= 13, ("%d at %.2f is %d"):format(d, a, first))
            assert(Plants.goal(first, 1) == d, ("%d does not come back from %.2f"):format(d, a))
            assert(Plants.goal(first, a) == first, "a second look changes the number")
            for _, b in ipairs(steps) do assert(Plants.goal(first, b) == Plants.goal(d, b), ("%d by way of %.2f to %.2f"):format(d, a, b)) end
        end
    end
    for _, d in ipairs({0, 5000, 30000}) do assert(Plants.goal(d, 2) == d, "a distance of somebody else was changed") end

    local DRESSING, FOLIAGE = "/Script/Altar.VDressingSwitcher", "/Script/Foliage.InstancedFoliageActor"
    local few = {15000, 7500, 0, 15000, 20000, 10000}
    for _ = 1, 100 do holder(DRESSING, few) end
    for _ = 1, 40 do holder(FOLIAGE, {20000, 16000, 12000, 7500, 0}) end
    local strange = holder(FOLIAGE, {5000}).groups[1] strange.foreign = true

    -- On 1 nothing works, not at the start, not in a new world, not when plants come.
    Plants.set(1) Plants.enter() Plants.coming() Plants.arrive(world[DRESSING][1])
    idle("on 1") assert(calls == 0 and looks == 0, "on 1 the engine was asked")

    -- A pull over the whole track: one pass, after the hand has rested, and no frame does more than its share.
    for n = 21, 40 do Plants.set(n * 5 / 100) wait(20) end
    assert(calls == 0, "the world was changed while the hand moved")
    wait(1500)
    clean("a pull") idle("a pull") right(2, "a pull")
    assert(looks == 2, "the world was looked through " .. looks .. " times for one pull")
    assert(busiest <= Plants.hand + 1, "one frame made " .. busiest .. " calls")
    assert(strange.InstanceEndCullDistance == 5000, "a distance of somebody else was changed")

    -- The same place once more costs nothing.
    calls = 0 Plants.set(2) wait(500) idle("the same") assert(calls == 0, "the same number costs calls")

    -- A journey: a holder of the game begins to play, one of the engine comes without a word, thinly spread.
    busiest = 0
    local old, new = world[DRESSING][1], nil
    old.alive = false for _, g in ipairs(old.groups) do g.alive = false end table.remove(world[DRESSING], 1)
    local many = {} for n = 1, 90 do many[n] = few[n % 6 + 1] end
    for n = 1, 5 do new = holder(DRESSING, n == 3 and many or few) Plants.arrive(new) wait(50) end
    holder(FOLIAGE, {20000, 7500})
    wait(6000)
    clean("a journey") idle("a journey") right(2, "a journey")
    assert(busiest <= Plants.world + 1, "a journey made " .. busiest .. " calls in one frame")

    -- Shrubs alone, no holder of the game beside them: they are told of when they are made, twelve of them within half a second, and looked through once.
    looks, busiest = 0, 0
    for _ = 1, 12 do Plants.coming() holder(FOLIAGE, {20000, 15000, 7500}) wait(40) end
    wait(3000) clean("shrubs alone") idle("shrubs alone") right(2, "shrubs alone")
    assert(looks == 1 and busiest <= Plants.world + 1, "shrubs alone: " .. looks .. " looks, " .. busiest .. " calls in a frame")

    -- Plants that go away in the middle of a pass are left alone, the pass goes on.
    Plants.set(.4) wait(210)
    for n = 1, #all, 3 do all[n].alive = false end
    for _, h in ipairs({world[FOLIAGE][2], world[DRESSING][1]}) do h.alive = false for _, g in ipairs(h.groups) do g.alive = false end end
    wait(1500) clean("plants that go") idle("plants that go") right(.4, "plants that go")

    -- A whole forest unloaded in the middle of a journey is thrown away a part at a time, it costs a frame no more than living groups do (audit79, A3).
    local forest = {} for n = 1, 2500 do forest[n] = 10000 end
    local wood = holder(DRESSING, forest) Plants.arrive(wood) wait(30)
    wood.alive = false for _, g in ipairs(wood.groups) do g.alive = false end
    most = 0 wait(3000) clean("a forest that goes") idle("a forest that goes") assert(most <= Plants.world * 10 + 1, "one frame asked " .. most .. " groups")
    table.remove(world[DRESSING])

    -- A new number in the middle of a pass: the last one stands everywhere.
    Plants.set(1.5) wait(220) Plants.set(.8) wait(2000) clean("two numbers") idle("two numbers") right(.8, "two numbers")

    -- Away and back before the hand has rested, while the pass is at work, and plants that come in between: the number the slider stands on is everywhere (audit77, round eight).
    calls = 0 Plants.set(2) while calls == 0 do wait(10) end assert(next(loops), "the pass is over too early for this case")
    Plants.set(1) wait(10) Plants.arrive(holder(DRESSING, few)) wait(20) Plants.set(2) wait(3000)
    clean("away and back") idle("away and back") right(2, "away and back")
    Plants.set(.8) wait(1500) right(.8, "behind away and back")

    -- Groups that refuse stay as they are, all others get their number, the log has one line, and the next number reaches them all.
    refuse = 3 Plants.set(1.2) wait(1500) idle("a refusal") right(1.2, "a refusal")
    assert(#errors == 1, "a refusal was told " .. #errors .. " times") errors = {}
    Plants.set(1.3) wait(1500) clean("after a refusal") for _, g in ipairs(all) do assert(not g.refused, "a refusal lasts") end right(1.3, "after a refusal")

    -- Another world with the distances of the game.
    for _, g in ipairs(all) do g.alive = false end
    world[DRESSING], world[FOLIAGE] = {}, {}
    for _ = 1, 30 do holder(DRESSING, few) holder(FOLIAGE, {20000, 7500}) end
    Plants.enter() wait(1500) clean("a new world") idle("a new world") right(1.3, "a new world")

    -- Back on 1 everything is as the game made it, to the number, and nothing works any more.
    Plants.set(1) wait(1500) clean("back") idle("back") right(1, "back")
    calls, looks = 0, 0 Plants.enter() Plants.coming() Plants.arrive(world[DRESSING][1]) wait(1500) idle("after 1") assert(calls == 0 and looks == 0, "after 1 the engine was asked")
end

run(source)
if broken then
    local function cut(old, new) local a, b = source:find(old, 1, true) assert(a, "not found: " .. old) return source:sub(1, a - 1) .. new .. source:sub(b + 1) end
    local copies = {
        ["no place in the number"] = cut("* 10 + place", "* 10"),
        ["1 keeps the place"] = cut("return x == 1 and distance or ", "return "),
        ["a pass at every step of the pull"] = cut("RetriggerableExecuteInGameThreadWithDelay(resting, Plants.rest, function() if factor ~= laid then everything() end end)", "everything()"),
        ["all in one frame"] = cut("left = left - 0.9\n", "\n"),
        ["dead groups cost nothing"] = cut("            left = left - 0.1           -- the look itself, a group that has been unloaded costs it too\n            if valid(group) then\n", "            if valid(group) then left = left - 0.1\n"),
        ["the shrubs are forgotten"] = cut("    look(FOLIAGE)\n    run(Plants.hand)", "    run(Plants.hand)"),
        ["the ferns are forgotten"] = cut("    look(DRESSING)\n", ""),
        ["a silent holder is missed"] = cut("        look(FOLIAGE)\n        run(Plants.world)", "        run(Plants.world)"),
        ["a journey at the pace of the hand"] = cut("    run(Plants.world)\n    Plants.coming()", "    run(Plants.hand)\n    Plants.coming()"),
        ["the second look of a cell is left out"] = cut("    run(Plants.world)\n    Plants.coming()\n", "    run(Plants.world)\n"),
        ["shrubs work on 1"] = cut("function Plants.coming()\n    if laid == 1 then return end\n", "function Plants.coming()\n"),
        ["dead groups are touched"] = cut("if valid(group) then", "if group then"),
        ["dead holders are opened"] = cut("if valid(holder) then", "if holder then"),
        ["every refusal has a line"] = cut("if ok or told then return end", "if ok then return end"),
        ["a refusal ends the pass"] = cut("        told = true\n", "        told, holders, groups = true, {}, {}\n"),
        ["works on 1"] = cut("    if laid == 1 then return end\n    holders", "    holders"),
        ["a new world is missed"] = cut("if factor ~= 1 then everything() end end", "end"),
        ["the same number once more"] = cut("    if factor == laid then return end\n", "    laid = nil\n"),
        ["the levels Low and Medium are unknown"] = cut(", 6000, 8000, 12000, 16000}", "}"),
        ["a pass follows the moving hand"] = cut("Plants.goal(now, laid)", "Plants.goal(now, factor)"),
        ["what comes under the moving hand is missed"] = cut("    if laid == 1 then return end\n    holders", "    if factor == 1 then return end\n    holders"),
        ["the pass never ends"] = cut("                CancelDelayedAction(loop)\n                loop = nil\n", ""),
    }
    for name, code in pairs(copies) do
        local ok, err = pcall(run, code)
        assert(not ok, "broken copy passed: " .. name)
        print("caught: " .. name .. " · " .. tostring(err):gsub("^.-:%d+: ", ""))
    end
end
print("PASS: every distance at every place and back, a pull, a journey, plants that go, a refusal, a new world, back on 1")
