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
        require = function() return setmetatable({key = "KrinikOblivionGraphics.WaterRays", active = function() return not view.closed end}, {__index = function(_, k) return function() view[#view + 1] = k end end}) end,
        RegisterHook = function(p, pre, post) -- two hooks on one function both speak, the reset has the one of the grass and the one of the water
            local n = (p:find("EditableText:", 1, true) and "field " or "") .. p:match("[^:]+$")
            local first, last = hooks[n], posts[n]
            hooks[n] = first and function(...) first(...) pre(...) end or pre
            posts[n] = last and post and function(...) last(...) post(...) end or post or last
        end,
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
            GetEditableText = function() return {IsValid = function() return false end} end, StopEditText = function() s.stopped = true end}
        function s:SetValue(x) self.at = x self.SettingData.Value = x end
        local w = object(address)
        w.IsInPlayerMenu = true -- the events of the page are called with a row here
        s.GetOuter = function() return {GetOuter = function() return w end} end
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
        function w:type(x) -- the field: the number goes into the record, the handle moves only when its whole part changes, WBP_Modern_Settings_Slider, SyncSlider
            local old = s.at or s.SettingData.Value
            s.SettingData.Value, s.stopped = x, false
            if math.floor(old + 0.5) ~= math.floor(x) then self:hand(math.floor(x)) end
            for name, f in pairs(hooks) do if name:find("OnNumberChanged", 1, true) then f({get = function() return s end}, param({x = x})) end end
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
    -- What the game does at R, read line by line in run g1: the record and the engine are empty, the slider hands on the lower end of its track, then the default comes.
    -- As long as the record is empty the slider goes on handing on the lower end. All of it is one frame, the engine sows once.
    local function reset(x)
        call("RevertSettingToDefault", grass)
        local before = sowings
        grass.holds, engine["grass.DensityScale"] = 0, 0
        for _, n in ipairs({0.2, 0.2, x, x}) do grass:ApplyNewValue(n, false, false) end
        if grass.holds < 0.2 then grass:ApplyNewValue(0.2, false, false) end
        grass.Slider.EditableText:UpdateTextNumber(grass.Slider.at) -- the game draws the number itself
        sowings = before + 1
        after("RevertSettingToDefault", grass)
    end
    grass:hand(1.3) reset(1.2) is("R right after a step, the step has not reached the world", 1.2, 1.2, 7) pass(500) is("and it stays", 1.2, 1.2, 7)
    grass:hand(1.3) pass(500) is("a step that has reached the world", 1.3, 1.3, 8) reset(1.2) is("R takes the world back as well", 1.2, 1.2, 9) pass(500) is("M6 and it stays", 1.2, 1.2, 9)
    grass:hand(1.3) is("after R the hand is waited for again", 1.2, 1.3, 9) pass(500) is("and has its number", 1.3, 1.3, 10)
    grass:hand(1.4) event("NavigateToPage") is("another page", 1.4, 1.4, 11)
    -- Bug 295, a typed number. The same whole part, another one, beside the steps, beyond the track.
    for i, t in ipairs({{1.3, 1.3}, {0.45, 0.45}, {1.02, 1}, {9, 2}, {0, 0.2}, {1.4, 1.4}}) do
        local before = sowings
        grass:type(t[1]) assert(grass.Slider.stopped, "the field keeps the keys") pass(500) is("295 typed " .. t[1], t[2], t[2], before + 1)
        grass:type(t[1]) pass(500) is("295 and again, when the field loses the focus", t[2], t[2], before + 1)
    end
    -- The field of the game takes 1.4 and throws 1,4 away: then the event brings the number the row had.
    local function letters(said, owner)
        local field = {GetOuter = function() return {GetOuter = function() return owner end} end, GetEditableText = function() return {GetText = function() return {ToString = function() return said end} end} end}
        hooks["field HandleOnValueChanged"]({get = function() return field end}, {get = function() error("the text is read from the field itself") end})
    end
    for _, t in ipairs({{"1,3", 1.3}, {",5", 0.5}, {" 0,85 ", 0.85}, {"1,4,5", 1}, {"1,", 1}, {"abc", 1}, {"", 1}}) do
        grass:hand(1) pass(500) letters(t[1], grass.Slider) grass:type(1) pass(500) assert(near(engine["grass.DensityScale"], t[2]) and near(grass.Slider.text, t[2]), "295 typed «" .. t[1] .. "»: " .. engine["grass.DensityScale"])
        grass:hand(1.6) pass(500) grass:type(1.6) pass(500) assert(near(engine["grass.DensityScale"], 1.6), "295 the comma of an earlier number comes back")
    end
    letters("1,3", grass.Slider) letters("", {IsValid = yes, GetClass = named("another widget")}) grass:type(1.6) pass(500) assert(near(engine["grass.DensityScale"], 1.6), "295 the field of another menu")
    grass:hand(1.4) pass(500)
    colour:type(0.55) assert(near(engine["r.Color.Mid"], 0.55), "295 a typed number of a row beside it") colour:hand(0.5)
    sowings = 11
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
    {"nothing when the hand rests", "    RetriggerableExecuteInGameThreadWithDelay(resting,REST," .. (source:find("REST,rested)", 1, true) and "rested" or "sow") .. ")\n", ""},
    {"nothing when it lets go", "=function() sow() menu.release() end", "=function() menu.release() end"},
    {"the handle jumps back", "end),guarded(show))", "end))"},
    {"the same number waits anew", "    if waiting and math.abs(waiting.value-n)<0.001 then v:set(now) return end\n", ""},
    {"our own call waits too", "    if passing then return end\n    if opens", "    if opens"},
    {"the reset is kept back, M6", "    if resetting or not menu.active()", "    if not menu.active()"},
    {"a number of the hand outlives the reset", "guarded(function() resetting,waiting=true,nil end)", "guarded(function() resetting=true end)"},
    {"after a reset nothing waits any more", ",guarded(function() resetting=false end))", ")"},
    {"Escape loses the step", "=function() sow() menu.escape() end", "=function() menu.escape() end"},
    {"T resets the hidden rows", "=keepOthers,", "=function() end,"},
    {"T is dead on the page itself", "(m) if menu.active() then m.bNeedReset=false end end", "(m) m.bNeedReset=false end"},
    {"the page itself waits too", "    if resetting or not menu.active() or w:GetClass()", "    if resetting or w:GetClass()"},
    {"a comma is thrown away, 295", "    local x=withComma or n:get()", "    local x=n:get()"},
    {"an earlier comma comes back, 295", "    withComma=nil\n    snap(", "    snap("},
    {"a typed number stays in the field, 295", "OnNumberChanged__DelegateSignature\"]=typed,", "OnNumberChanged__DelegateSignature\"]=function() end,"},
    {"a page that is gone", source:find("=function() waiting=nil left()", 1, true) and "=function() waiting=nil left()" or "=function() waiting=nil menu.drop() end",
        source:find("=function() waiting=nil left()", 1, true) and "=function() left()" or "=function() menu.drop() end"},
    {"a row of an earlier visit", "    if parent and parent:IsValid() then hand(", "    if parent then hand("},
}) do
    local ok, err = pcall(run, without(m[2], m[3]))
    assert(not ok, "not caught: " .. m[1])
    print("caught: " .. m[1] .. " · " .. tostring(err):sub(1, 110))
end
