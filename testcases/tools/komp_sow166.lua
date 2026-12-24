-- The grass that waits for the hand, without the game: komp_sow166.lua <KrinikOblivionGraphics/Scripts/main.lua> [broken]
-- Case V18 of TC_komp_transparent166.md, for the separate menu since build 23, M6 of TC_komp_menu166.md. A row of grass and a row beside it, the chain of the game as its blueprints have it: the slider reports a
-- number, the row hands it to ApplyNewValue, the engine sows. Every change of the engine is counted, that is the price the player feels.
-- With "broken" one part of the script is removed each time, every copy has to fail.
-- GAP: that the native ApplyNewValue leaves the engine alone when it gets the number the row has, is modelled after the runs of 22 December. The game proves it.
local path, broken = arg[1], arg[2] == "broken"
local source = assert(io.open(path, "rb")):read("a"):gsub("\r\n", "\n")
local function near(a, b) return math.abs(a - b) < 0.001 end
local function yes() return true end

local function run(code)
    local now, timers, hooks, posts, errors, view, frames = 0, {}, {}, {}, {}, {}, {}
    local engine, sowings = {["grass.DensityScale"] = 0.8, ["r.Color.Mid"] = 0.5}, 0
    local rows, count = {}, 0
    local function named(name) return function() return {GetFName = function() return {ToString = function() return name end} end} end end
    local function object(address) return {IsValid = yes, GetAddress = function() return address end} end
    local env = setmetatable({
        require = function() return setmetatable({active = function() return not view.closed end}, {__index = function(_, k) return function() view[#view + 1] = k end end}) end,
        RegisterHook = function(p, pre, post) hooks[p:match("[^:]+$")], posts[p:match("[^:]+$")] = pre, post end,
        StaticFindObject = function(name)
            local o = object(name)
            function o:GetConsoleVariableFloatValue(n) return engine[n] end
            function o:ExecuteConsoleCommand(_, line)
                local n, x = line:match("^(%S+) (%S+)$")
                engine[n] = tonumber(x)
                if n == "grass.DensityScale" then sowings = sowings + 1 end
            end
            return o
        end,
        FindFirstOf = function() end, FText = function(s) return s end, NotifyOnNewObject = function() end,
        FindAllOf = function(c) return c == "WBP_Modern_Settings_SliderWidget_C" and rows or {} end,
        ExecuteInGameThread = function(f) f() end, ExecuteInGameThreadAfterFrames = function(_, f) frames[#frames + 1] = f end,
        MakeActionHandle = function() count = count + 1 return count end,
        RetriggerableExecuteInGameThreadWithDelay = function(h, ms, f) timers[h] = {at = now + ms, f = f} end,
        print = function(s) errors[#errors + 1] = s end,
    }, {__index = _G})
    assert(load(code, "main.lua", "t", env))()
    local function pass(ms)
        now = now + ms
        local list = frames
        frames = {}
        for _, f in ipairs(list) do f() end
        for h, t in pairs(timers) do if now >= t.at then timers[h] = nil t.f() end end
    end
    local function param(v) return {get = function() return v.x end, set = function(_, n) v.x = n end} end
    local function call(name, self, v)
        hooks[name]({get = function() return self end}, v and param(v))
    end
    local function after(name, self) if posts[name] then posts[name]({get = function() return self end}) end end
    local function row(address, name, lo, hi, step)
        local s = object(address .. " slider")
        s.GetClass = named("WBP_Modern_Settings_Slider_C")
        s.SettingData = {Value = engine[name], CVAR = {ToString = function() return name end}, ScrollbarValueProperties = {MinValue = lo, MaxValue = hi, StepSize = step}}
        s.EditableText = {IsValid = yes, UpdateTextNumber = function(_, n) s.text = math.floor(n * 100 + 0.01) / 100 end,
            GetEditableText = function() return {IsValid = function() return false end} end}
        function s:SetValue(x) self.at = x self.SettingData.Value = x end
        local w = object(address)
        w.Slider, w.GetClass, w.holds, w.here = s, named("WBP_Modern_Settings_SliderWidget_C"), engine[name], true
        function w:GetParent() return {IsValid = function() return w.here end} end
        function w:GetCurrentWidgetValue() return self.holds end
        function w:ApplyNewValue(x, popup, other)
            assert(popup == false and other == false)
            local v = {x = x}
            call("ApplyNewValue", self, v)
            if not near(v.x, self.holds) then self.holds, engine[name] = v.x, v.x if name == "grass.DensityScale" then sowings = sowings + 1 end end
            s:SetValue(v.x) -- the row draws the number it has got
            after("ApplyNewValue", self)
        end
        function w:hand(x) -- mouse, arrow, key: the slider first, then the row
            local v = {x = x}
            call("HandleOnValueChanged", s, v)
            self:ApplyNewValue(v.x, false, false)
            after("HandleOnValueChanged", s)
        end
        function w:arrow(x) -- the slider changes itself in native code, no script hears it, and draws its own number
            s:SetValue(x)
            s.EditableText:UpdateTextNumber(x)
            self:ApplyNewValue(x, false, false)
        end
        rows[#rows + 1] = w
        return w
    end
    local grass, colour = row("grass", "grass.DensityScale", 0.2, 2, 0.05), row("colour", "r.Color.Mid", 0.4, 0.6, 0.01)
    -- `bind` has asked for every event of the page by name, the stand calls them the same way.
    local function event(part)
        for name, f in pairs(hooks) do
            if name:find(part, 1, true) then return f({get = function() return grass end}, param({x = 2})) end
        end
        error("no event " .. part)
    end
    local function is(what, engineAt, shown, sown)
        assert(near(engine["grass.DensityScale"], engineAt), what .. ": the world has " .. engine["grass.DensityScale"])
        assert(near(grass.Slider.at, shown), what .. ": the handle stands at " .. grass.Slider.at)
        assert(near(grass.Slider.text, shown), what .. ": the number reads " .. grass.Slider.text)
        assert(sowings == sown, what .. ": sown " .. sowings .. " times")
    end

    for i = 1, 24 do grass:hand(0.8 + i * 0.05) pass(80) is("the hand moves", 0.8, 0.8 + i * 0.05, 0) end
    event("OnMouseCaptureEndEvent") is("let go", 2, 2, 1)
    assert(view[#view] == "release", "the menu was not told")
    pass(1000) is("nothing comes later", 2, 2, 1)
    grass:hand(1.5) pass(150) is("the hand slows down", 2, 1.5, 1) pass(60) is("and rests, the button still down", 1.5, 1.5, 2)
    grass:hand(1.45) pass(100) grass:hand(1.45) pass(110) is("the same number again does not wait anew", 1.45, 1.45, 3)
    grass:hand(1.5) grass:hand(1.45) pass(500) is("there and back sows nothing", 1.45, 1.45, 3)
    for i = 1, 10 do grass:hand(1.45 - i * 0.05) pass(35) end pass(500) is("a key held down is one sowing", 0.95, 0.95, 4)
    grass:arrow(0.9) is("an arrow, past the event our sync hangs on", 0.95, 0.9, 4)
    grass:arrow(0.95) pass(500) is("and back", 0.95, 0.95, 4)
    colour:hand(0.55) assert(near(engine["r.Color.Mid"], 0.55), "a row beside it gets its number at once")
    grass:hand(1.0) colour:hand(0.5) assert(near(engine["r.Color.Mid"], 0.5)) pass(500) is("the other row does not lose the grass", 1.0, 1.0, 5)
    grass:hand(1.2) event("ProcessBackAction") is("Escape takes the number the hand has chosen", 1.2, 1.2, 6)
    assert(view[#view] == "escape", "the menu was not told of Escape")
    -- The game puts the row and the engine back first, then the event of the key is over.
    local function back(x) if not near(grass.holds, x) then grass.holds, engine["grass.DensityScale"] = x, x sowings = sowings + 1 end grass.Slider:SetValue(x) grass.Slider.EditableText:UpdateTextNumber(x) event("TryResetCurrent") end
    grass:hand(1.3) event("TryResetCurrent") is("a reset right after a step shows the number of the row", 1.2, 1.2, 6) pass(500) is("and it stays", 1.2, 1.2, 6)
    grass:hand(1.3) pass(500) is("a step that has reached the world", 1.3, 1.3, 7) back(1.2) pass(50) is("a reset takes the world back as well", 1.2, 1.2, 8)
    back(1.2) pass(500) is("a reset without a change sows nothing", 1.2, 1.2, 8)
    grass:hand(1.3) pass(500) is("a step before R", 1.3, 1.3, 9)
    -- What the game does at R, run m166a: the engine has the default, a row of an earlier visit answers with the zero of its lost record, then the row itself.
    engine["grass.DensityScale"] = 1.2 grass.here = false grass:ApplyNewValue(0.2, false, false) grass.here = true
    assert(near(engine["grass.DensityScale"], 1.2), "R leaves the zero of an earlier visit, M6")
    grass.holds = 1.2 grass.Slider:SetValue(1.2) grass.Slider.EditableText:UpdateTextNumber(1.2) event("TryResetCurrent") sowings = 10
    is("R in the menu", 1.2, 1.2, 10)
    grass.here = false grass:ApplyNewValue(0.2, false, false) grass.here = true assert(near(engine["grass.DensityScale"], 1.2) and sowings == 10, "a row of an earlier visit has sown its zero")
    grass:hand(1.4) event("NavigateToPage") is("another page", 1.4, 1.4, 11)
    grass:hand(1.5) grass.here = false pass(500) assert(sowings == 11, "a row of an earlier visit was touched") grass.here = true
    grass:hand(1.6) event("BP_OnDeactivated") pass(500) assert(sowings == 11, "the page is gone, nothing may come later")
    grass.bNeedReset = true event("ResetAll_K2Node") assert(grass.bNeedReset == false, "T held in the menu resets what it does not show")
    -- The page of graphics without the menu is the one of 0.4.5: every step reaches the world at once.
    view.closed = true
    for i = 1, 3 do grass:hand(1.6 - i * 0.05) is("the page itself, step " .. i, 1.6 - i * 0.05, 1.6 - i * 0.05, 11 + i) end
    grass.bNeedReset = true event("ResetAll_K2Node") assert(grass.bNeedReset, "T held on the page itself does its work")
    assert(#errors == 0, errors[1])
end

if not broken then
    run(source)
    print("PASS: a pull, a rest, a key held down, the row beside it, Escape, reset, another page, a page that is gone, the page without the menu")
    return
end
local function without(a, b)
    local i, j = source:find(a, 1, true)
    assert(i and not source:find(a, j + 1, true), "anchor: " .. a)
    return source:sub(1, i - 1) .. b .. source:sub(j + 1)
end
for _, m in ipairs({
    {"sown at every step", "    keep(w,v)\n", ""},
    {"nothing when the hand rests", "    RetriggerableExecuteInGameThreadWithDelay(resting,REST,rested)\n", ""},
    {"nothing when it lets go", "=function() sow() menu.release() end", "=function() menu.release() end"},
    {"the handle jumps back", "end),guarded(show))", "end))"},
    {"the same number waits anew", "    if waiting and math.abs(waiting.value-n)<0.001 then v:set(now) return end\n", ""},
    {"our own call waits too", "    if passing then return end\n    if opens", "    if opens"},
    {"a reset is undone", "    [page..\":TryResetCurrent\"]=reset,\n", "    [page..\":TryResetCurrent\"]=function() end,\n"},
    {"a reset leaves the row at the number of the hand", "        w.slider:SetValue(x)\n        label(w.slider,x,w.name)\n", ""},
    {"Escape loses the step", "=function() sow() menu.escape() end", "=function() menu.escape() end"},
    {"T resets the hidden rows", "=keepOthers,", "=function() end,"},
    {"T is dead on the page itself", "(m) if menu.active() then m.bNeedReset=false end end", "(m) m.bNeedReset=false end"},
    {"the page itself waits too", "    if not menu.active() or w:GetClass()", "    if w:GetClass()"},
    {"the zero of an earlier visit", "        if name~=limit then v:set(", "        if false then v:set("},
    {"a page that is gone", "=function() waiting=nil menu.drop() end", "=function() menu.drop() end"},
    {"a row of an earlier visit", "    if parent and parent:IsValid() then hand(", "    if parent then hand("},
}) do
    local ok, err = pcall(run, without(m[2], m[3]))
    assert(not ok, "not caught: " .. m[1])
    print("caught: " .. m[1] .. " · " .. tostring(err):sub(1, 110))
end
