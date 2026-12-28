-- The numbers no engine knows, without the game: komp_hands182.lua <KrinikOblivionGraphics/Scripts/main.lua> [broken]
-- Shrubs and textures of pack 0.4.7, cases F3, F4 and F9 of TC_komp_sliders8.md, and the second half of finding 7 of the review of 0.4.6.
-- The engine here has the two numbers of the texture bias and an FSR3 that does what 0x407F5DB of 1.512.105.0 does once a frame: it looks at its switch, keeps the numbers and
-- writes its own when it goes on, and puts the kept ones back when it goes off. OblivionRemastered researches/132_instances.md. plants.lua is a recorder, it has a model of its own.
-- With "broken" one part of the script is changed each time, every copy has to fail.
-- GAP: that the picture gets sharper, that the rows of the scaling go through ApplyNewValue and that a command finds the player, is proven in the game only.
local path, broken = arg[1], arg[2] == "broken"
local source = assert(io.open(path, "rb")):read("a"):gsub("\r\n", "\n")
local SHRUBS, TEXTURES = "KrinikOblivionGraphics.ShrubDistance", "KrinikOblivionGraphics.TextureSharpness"
local OFFSET, FLOOR, FSR, ADJUST = "r.ViewTextureMipBias.Offset", "r.ViewTextureMipBias.Min", "r.FidelityFX.FSR3.Enabled", "r.FidelityFX.FSR3.AdjustMipBias"
local function yes() return true end
local function near(a, b) return math.abs(a - b) < 0.003 end

local function run(code)
    local cvars = {[OFFSET] = -0.3, [FLOOR] = -2, [FSR] = 0, [ADJUST] = 1}
    local hooks, posts, news, waiting, told, said, commands, told_menu = {}, {}, {}, {}, {}, {}, 0, {}
    local player, menuFails, loaded = false, false, false
    local saved = {["grass.DensityScale"] = "0.80", [SHRUBS] = "1.00", [TEXTURES] = "1.00"}
    local on, kept = false, nil
    local function frame() -- the end of a frame: what waits for it, then the renderer with FSR3 in it
        local list = waiting
        waiting = {}
        for _, w in ipairs(list) do if w.n <= 1 then w.f() else waiting[#waiting + 1] = {n = w.n - 1, f = w.f} end end
        if (cvars[FSR] > 0) ~= on then
            on = not on
            if cvars[ADJUST] > 0 then
                if on then kept = {cvars[OFFSET], cvars[FLOOR]} cvars[OFFSET], cvars[FLOOR] = -1, -2.585
                elseif kept then cvars[OFFSET], cvars[FLOOR] = kept[1], kept[2] end
            end
        end
    end
    local function frames() for _ = 1, 4 do frame() end end
    local function named(name) return function() return {GetFName = function() return {ToString = function() return name end} end} end end
    local function map() return {Contains = function(_, k) return saved[k] ~= nil end, Find = function(_, k) return {get = function() return {ToString = function() return saved[k] end} end} end} end
    local settings = {IsValid = yes, SavedSettings = map(), DefaultSavedSettings = map(), AddOrUpdateSettingsToSave = function() end, ApplyAltarCVARSettings = function() end}
    local env = setmetatable({
        io = {open = function() end},
        require = function(name)
            return setmetatable({active = yes, key = name == "WaterRays" and "KrinikOblivionGraphics.WaterRays" or nil}, {__index = function(_, k) return function(...) if name == "menu" then told_menu[#told_menu + 1] = k if menuFails then error("the menu has failed") end else told[#told + 1] = {k, ...} end end end})
        end,
        ModRef = {SetSharedVariable = function() end}, FName = function(s) return s end, FText = function(s) return s end,
        FindFirstOf = function(c)
            if c == "PlayerController" then return player and {IsValid = yes} or nil end
            return c == "AltarGameUserSetting" and settings or nil
        end,
        FindAllOf = function() end, MakeActionHandle = yes, RetriggerableExecuteInGameThreadWithDelay = function() end,
        RegisterHook = function(p, pre, post) hooks[p:match("[^:]+$")], posts[p:match("[^:]+$")] = pre, post end,
        NotifyOnNewObject = function(p, f) news[p] = f end,
        ExecuteInGameThread = function(f) f() end, ExecuteInGameThreadAfterFrames = function(n, f) waiting[#waiting + 1] = {n = n, f = f} end,
        StaticFindObject = function(name) -- the blueprint of the plants comes with the first world
            return {IsValid = function() return loaded or not name:find("BP_DressingSwitcher", 1, true) end, GetAddress = function() return 1 end, GetConsoleVariableFloatValue = function(_, k) return cvars[k] or 0 end,
                ExecuteConsoleCommand = function(_, who, line)
                    assert(who and who.IsValid, "a command without a player")
                    local k, v = line:match("^(%S+) (%S+)$")
                    cvars[k], commands = tonumber(v), commands + 1
                end}
        end,
        print = function(s) said[#said + 1] = s end,
    }, {__index = _G})
    assert(load(code, "main.lua", "t", env))()
    local function param(v) return {get = function() return v end, set = function(_, n) v = n end} end
    local function row(class, name, number)
        local s = {IsValid = yes, GetAddress = function() return name end, GetClass = named("WBP_Modern_Settings_Slider_C"),
            SettingData = {CVAR = {ToString = function() return name end}, Value = number, ScrollbarValueProperties = {MinValue = 0, MaxValue = 4, StepSize = 0.05}}}
        return {IsValid = yes, GetAddress = function() return class .. name end, GetClass = named(class), Slider = s, GetCurrentWidgetValue = function() return number end,
            -- What a row with fixed choices is asked: is it the switch of the water? The scaling is none.
            GetSettingRow = function() return {StepProperties = {Steps = {{get = function() return {Command = {ConsoleCommand = {ToString = function() return name .. " 0" end}}} end}}}} end}
    end
    local function slide(name, x) hooks.ApplyNewValue(param(row("WBP_Modern_Settings_SliderWidget_C", name, 1)), param(x)) end
    local function scaling(x) hooks.ApplyNewValue(param(row("WBP_Modern_Settings_StepsWidget_C", "FSR3Mode", 1 - x)), param(x)) cvars[FSR] = x frames() end
    local function world() loaded = true hooks.OnFadeToGameBeginEventReceived(param(nil)) frames() end
    local function is(what, offset, floor)
        assert(near(cvars[OFFSET], offset), what .. ": the bias is " .. cvars[OFFSET] .. ", not " .. offset)
        assert(near(cvars[FLOOR], floor), what .. ": the floor is " .. cvars[FLOOR] .. ", not " .. floor)
    end
    local function calls(name) local n, last = 0, nil for _, t in ipairs(told) do if t[1] == name then n, last = n + 1, t[2] end end return n, last end
    local function clean(what) assert(#said == 0 or said[1]:find("sliders set", 1, true) and not said[2], what .. ": " .. tostring(said[#said])) end

    -- On 1 nothing is written, whatever the scaling does, and a number of the player in Engine.ini stays.
    assert(not hooks.ReceiveBeginPlay, "the stand has the blueprint too early")
    world() scaling(1) is("on 1 with FSR3", -1, -2.585) scaling(0) is("on 1 and FSR3 off again", -0.3, -2)
    cvars[OFFSET] = -0.6 player = true world() scaling(1) scaling(0) is("a number of the player", -0.6, -2) assert(commands == 0, "on 1 something was written") cvars[OFFSET] = -0.3

    -- Without a player there is nobody to give a command to, as at the start of the game. The first world asks again.
    player = false slide(TEXTURES, 2) world() is("no player yet", -0.3, -2) clean("no player yet") player = true world() is("the first world", -1.6, -3.3)

    -- The whole track, both ends and the middle, without FSR3 and with it.
    for _, t in ipairs({{0, 1, -2}, {0.5, 0.35, -2}, {1, -0.3, -2}, {1.5, -0.95, -2.65}, {2, -1.6, -3.3}}) do slide(TEXTURES, t[1]) is("the slider on " .. t[1], t[2], t[3]) end
    scaling(1) is("FSR3 goes on, the slider stands on 2", -2.3, -3.885)
    slide(TEXTURES, 0) is("0 with FSR3", 0.3, -2.585)
    -- The case of graphics047: FSR3 has kept the numbers of 2, the slider goes back to 1, FSR3 goes off and gives the kept ones back.
    slide(TEXTURES, 1) is("1 with FSR3", -1, -2.585) scaling(0) is("the kept numbers do not outlive the slider", -0.3, -2)
    -- The same number once more costs nothing, a level that is chosen neither.
    commands = 0 slide(TEXTURES, 1) scaling(0) world() assert(commands == 0, "a number that stands is written once more")
    -- The game puts FSR3 on without a word of a row: on the page that is left, and before a world.
    slide(TEXTURES, 1.5) cvars[FSR] = 1 hooks.BP_OnDeactivated(param(nil)) frames() is("the page is left", -1.65, -3.235)
    cvars[FSR] = 0 frames() cvars[FSR] = 1 frames() world() is("a world", -1.65, -3.235) cvars[FSR] = 0 frames() world()
    -- FSR3 with its own bias switched off writes nothing, then the numbers are those of the engine.
    cvars[ADJUST] = 0 slide(TEXTURES, 1) scaling(1) slide(TEXTURES, 2) is("FSR3 without a bias of its own", -1.6, -3.3) scaling(0) cvars[ADJUST] = 1
    -- Leaving without «Применить»: the game puts the number back.
    slide(TEXTURES, 2) posts.RevertSettingToSavedState(param(row("WBP_Modern_Settings_SliderWidget_C", TEXTURES, 1))) is("taken back", -0.3, -2)
    clean("the textures")

    -- The shrubs: the number of the last game at the start, every step of the slider, a world, both kinds of holders.
    local _, first = calls("set") assert(first == 1, "the shrubs have not heard the saved number")
    slide(SHRUBS, 1.5) local n, last = calls("set") assert(last == 1.5, "the shrubs have not heard the slider")
    local worlds = calls("enter") world() assert(calls("enter") == worlds + 1, "the shrubs have not heard of the new world")
    local holder = {} hooks.ReceiveBeginPlay(param(holder)) local came, who = calls("arrive") assert(came == 1 and who == holder, "a holder of the game came and nobody heard it")
    assert(news["/Script/Foliage.InstancedFoliageActor"], "a holder of the engine comes and nobody hears it") news["/Script/Foliage.InstancedFoliageActor"]({}) assert(calls("coming") == 1)
    slide(TEXTURES, 1.2) assert(calls("set") == n, "the textures speak to the shrubs") slide("r.Color.Mid", 0.5) assert(calls("set") == n, "every row speaks to the shrubs")
    clean("the shrubs")

    -- Finding 7: the grass that waits for the hand cannot be handed on. The menu hears of the hand, of Escape, of the other page and of the end all the same.
    local grass = row("WBP_Modern_Settings_SliderWidget_C", "grass.DensityScale", 0.8)
    grass.GetParent = function() return {IsValid = yes} end
    grass.ApplyNewValue = function() error("the engine refuses") end
    grass.Slider.SetValue = function() end
    for _, t in ipairs({{"3_OnMouseCaptureEndEvent", "release"}, {"1_OnMouseCaptureEndEvent", "release"}, {"ProcessBackAction", "escape"}, {"NavigateToPage", "drop"}}) do
        for name, f in pairs(hooks) do
            if name:find(t[1], 1, true) then
                hooks.ApplyNewValue(param(grass), param(1.2))
                told_menu, said = {}, {}
                local m = row("WBP_Modern_SettingsMenu_C", "page", 0) m.IsInPlayerMenu = true
                f(param(m), param(2))
                assert(told_menu[#told_menu] == t[2], t[2] .. " is skipped behind a refused number")
                assert(#said == 1 and said[1]:find("the engine refuses", 1, true), "the refusal is not told once")
            end
        end
    end
    -- And the other way round: the menu fails as the page goes, the numbers are written and the textures asked all the same.
    said = {} menuFails = true cvars[FSR] = 1 hooks.BP_OnDeactivated(param(nil)) frames() is("the menu has failed", -1 - 0.26, -2.585 - 0.26)
end

run(source)
if broken then
    local function without(a, b)
        local i, j = source:find(a, 1, true)
        assert(i and not source:find(a, j + 1, true), "anchor: " .. a)
        return source:sub(1, i - 1) .. b .. source:sub(j + 1)
    end
    for _, m in ipairs({
        {"1 is written at once", "    if n==1 and not sharpened then return end\n", ""},
        {"1 is never written", "    if n==1 and not sharpened then return end\n", "    if n==1 then return end\n"},
        {"FSR3 is not asked", "GetConsoleVariableFloatValue(\"r.FidelityFX.FSR3.Enabled\")>0", "GetConsoleVariableFloatValue(\"r.FidelityFX.FSR3.Enabled\")>9"},
        {"its own switch of the bias is not asked", " and k:GetConsoleVariableFloatValue(\"r.FidelityFX.FSR3.AdjustMipBias\")>0", ""},
        {"the floor stays", "+math.min(0,more)", ""},
        {"the soft half lifts the floor", "+math.min(0,more)", "+more"},
        {"the wrong way round", "local more=SHARPER*(1-n)", "local more=SHARPER*(n-1)"},
        {"written every time", "        if math.abs(k:GetConsoleVariableFloatValue(name)-x)>0.002 then k:", "        if true then k:"},
        {"a command without a player", "    if not player or not player:IsValid() then return end", "    if false then return end"},
        -- Remove the retry at the end of followSoon, independent of the next declaration.
        {"a change of the scaling is not heard", "        again()\n    end)\nend\n", "    end)\nend\n"},
        {"the page is left and nobody asks", "    ExecuteInGameThreadAfterFrames(2,again)\n", ""},
        {"asked before FSR3 has written", "    ExecuteInGameThreadAfterFrames(2,again)\n", "    again()\n"},
        {"a world and nobody asks the textures", "    plants.enter()\n    again()\n", "    plants.enter()\n"},
        {"a world and nobody asks the shrubs", "    plants.enter()\n", ""},
        {"the blueprint of the holder is not looked for again", "    adopt()\n    bind()\n", "    adopt()\n"},
        {"a holder of the game is not heard", "ReceiveBeginPlay\"]=plants.arrive", "ReceiveBeginPlay\"]=function() end"},
        {"a holder of the engine is not heard", "NotifyOnNewObject(\"/Script/Foliage.InstancedFoliageActor\",plants.coming)\n", ""},
        {"the shrubs have no hand", "    [shrubs]=plants.set,\n", ""},
        {"a refused number stops the event", "    local ok,err=pcall(function()\n        local parent=w.row:IsValid()", "    local ok,err=true\n    ;(function()\n        local parent=w.row:IsValid()"},
        {"the menu goes first and takes the rest with it", "waiting=nil left() menu.drop() end", "waiting=nil menu.drop() left() end"},
    }) do
        local ok, err = pcall(run, (function(code) if m[1] == "a refused number stops the event" then code = code:gsub("w%.name%) end\n    end%)\n", "w.name) end\n    end)()\n", 1) end return code end)(without(m[2], m[3])))
        assert(not ok, "not caught: " .. m[1])
        print("caught: " .. m[1] .. " · " .. tostring(err):gsub("^.-:%d+: ", ""):sub(1, 110))
    end
end
print("PASS: nothing on 1, the whole track with FSR3 and without, FSR3 on and off, taken back, a world, both holders of plants, a refused number")
