-- Offline check of KrinikCameraDistance.lua: lua komp_camera_distance.lua <module> [mutants]
-- With the word mutants it breaks the module on purpose and every broken variant has to fail.
--
-- @guard komp_camera_distance
-- THREAT:         the wheel leaves a state with its own length, jumps, keeps the view locked, or loses the distance
-- PROVED-AGAINST: the variants in the table `broken` below
-- GAP:            the game's own transition, the walls, real Unreal objects. The model follows run cam1 of 22 December.
-- ON-REAL-PATH:   NOT YET
local source = assert(io.open(arg[1], "rb")):read("a"):gsub("\r\n", "\n")

local function world(text, file)
    local w = {hooks = {}, frames = {}, delayed = {}, sent = {}, disk = file, writes = 0, log = {}, views = {}}
    local function object(name, props, methods)
        local o = {name = name, props = props, alive = true}
        return setmetatable({raw = o}, {__index = function(_, k)
            if k == "IsValid" then return function() return o.alive end end
            assert(o.alive, "dead object " .. name)
            if k == "GetAddress" then return function() return o end end
            if k == "GetFName" then return function() return {ToString = function() return name end} end end
            if methods and methods[k] then return methods[k] end
            assert(o.props[k] ~= nil, "unknown " .. k .. " of " .. name)
            return o.props[k]
        end, __newindex = function(_, k, v)
            assert(o.props[k] ~= nil, "write of unknown " .. k)
            if k == "DesiredArmLength" then w.writes = w.writes + 1 end
            o.props[k] = v
        end})
    end
    w.object = object
    local none = object("none", {}) none.raw.alive = false
    local function settings(close, far)
        return object("settings", {ThirdPersonCameraSettingDataClose = object("close", {DesiredArmLength = close}),
            ThirdPersonCameraSettingDataFar = object("far", {DesiredArmLength = far})})
    end
    local game = {AST_Standing = {170, 310}, AST_Sneaking = {140, 260}, AST_Standing_Aiming = {120, 240}, AST_OnHorseIdle = {320, 480},
        AST_OnHorseGallop = {340, 440}, AST_Dialogue = {0, 0}}
    function w.camera()
        w.states, w.parameters = {}, {}
        local map = {object("ASM_Camera_C_1", {CurrentState = none})}
        for name, l in pairs(game) do
            local p = object("ASP_CameraSettings_C_0", {CameraSettings = settings(l[1], l[2])})
            local other = object("ASP_CameraTransitionOverride_C_0", {})
            local s = object(name .. "_C_7", {StateParametersList = {other, p}, CameraSettings = settings(0, 0), CurrentState = none})
            w.states[name], w.parameters[name] = s, p
            map[#map + 1] = s
        end
        w.machine = map[1]
        local component = object("machine", {StateMachineInstance = w.machine, StateInstances = {ForEach = function(_, f)
            w.walks = (w.walks or 0) + 1
            for i, s in ipairs(map) do f(i, {get = function() return s end}) end end}})
        w.manager = object("manager", {StateMachineComponent = component}, {
            OverrideTransitionDuration = function(_, t) w.override = t end,
            SetCurrentCameraSetting = function(_, s)
                if w.refused then error("refused") end
                w.sent[#w.sent + 1] = {far = s.ThirdPersonCameraSettingDataFar.DesiredArmLength, time = w.override}
                w.override = nil
            end})
        if w.controller then w.controller.raw.props.PlayerCameraManager = w.manager end
    end
    -- The game copies the parameter object into the state and sends it.
    function w.enter(name)
        local from, to = w.parameters[name].CameraSettings, w.states[name].CameraSettings
        for _, side in ipairs({"ThirdPersonCameraSettingDataClose", "ThirdPersonCameraSettingDataFar"}) do
            to[side].raw.props.DesiredArmLength = from[side].DesiredArmLength
        end
        w.machine.raw.props.CurrentState = w.states[name]
        local notify = w.hooks["/Script/Altar.VAltarPlayerCameraManager:SetCurrentCameraSetting"]
        if notify then
            local sent = settings(to.ThirdPersonCameraSettingDataClose.DesiredArmLength, to.ThirdPersonCameraSettingDataFar.DesiredArmLength)
            notify[1]({get = function() return w.manager end}, {get = function() return sent end})
            assert(sent.ThirdPersonCameraSettingDataClose.DesiredArmLength == to.ThirdPersonCameraSettingDataClose.DesiredArmLength)
            assert(sent.ThirdPersonCameraSettingDataFar.DesiredArmLength == to.ThirdPersonCameraSettingDataFar.DesiredArmLength)
        end
        return to.ThirdPersonCameraSettingDataClose.DesiredArmLength, to.ThirdPersonCameraSettingDataFar.DesiredArmLength
    end
    w.camera()
    w.controller = object("controller", {POV = 2, bIsPOVChangeLocked = false, PlayerCameraManager = w.manager}, {
        IsLocalPlayerController = function() return true end,
        IsHorseRiding = function() return w.riding == true end,
        SwitchPOV = function(_, pov, default)
            assert(default ~= nil)
            -- Read in the game file, 0x488a9c0 and 0x489b4e0: on a horse neither the wheel nor the button of the game asks for the first person.
            if w.riding then assert(pov ~= 0, "first person on a horse") end
            w.controller.raw.props.POV = pov w.views[#w.views + 1] = pov
        end})
    function w.wheel(notches)
        local h = w.hooks["/Script/Altar.VEnhancedAltarPlayerController:MouseWheelUpInput"]
        local context = {get = function() return w.controller end}
        h[1](context, {get = function() return notches * 120 end})
        -- The native function switches between the three views unless they are locked.
        local p = w.controller.raw.props
        if not p.bIsPOVChangeLocked then p.POV = math.max(0, math.min(2, p.POV - notches)) end
        h[2](context)
    end
    -- First person, near, far, first person: the order read from the game file, 0x489b4e0.
    function w.button()
        local h = w.hooks["/Script/Altar.VEnhancedAltarPlayerController:TogglePOVInput_Released"]
        local context = {get = function() return w.controller end}
        h[1](context)
        local p = w.controller.raw.props
        if not p.bIsPOVChangeLocked then p.POV = (p.POV + 1) % 3 end
        h[2](context)
    end
    function w.run() local list = w.frames w.frames = {} for _, f in ipairs(list) do f() end end
    function w.rest() local list = w.delayed w.delayed = {} for _, f in pairs(list) do f() end end
    local env = setmetatable({
        print = function(s) w.log[#w.log + 1] = s end,
        StaticFindObject = function() return object("library", {}, {Conv_InputActionValueToAxis1D = function(_, v) return v end}) end,
        FindFirstOf = function() w.lookups = (w.lookups or 0) + 1 return w.controller end,
        RegisterHook = function(n, a, b) w.hooks[n] = {a, b} end,
        ExecuteInGameThreadAfterFrames = function(_, f) w.frames[#w.frames + 1] = f end,
        -- One timer for a handle, a new call sets it back. ExecuteWithDelay is not here on purpose, KUMM bug 281.
        MakeActionHandle = function() w.handles = (w.handles or 0) + 1 return w.handles end,
        RetriggerableExecuteInGameThreadWithDelay = function(handle, _, f) assert(handle, "no handle") w.delayed[handle] = f end,
        io = {open = function(_, mode)
            if mode == "rb" then
                if not w.disk then return end
                return {read = function() return w.disk end, close = function() end}
            end
            if w.full then return end
            return {write = function(_, s) w.disk, w.saves = s, (w.saves or 0) + 1 end, close = function() end}
        end}}, {__index = _G})
    assert(load(text, "module", "t", env))()
    w.enter("AST_Standing")
    w.run()
    return w
end

local function near(a, b) assert(math.abs(a - b) < 0.6, ("%s instead of %s"):format(a, b)) end
local cases = {
    {"a first start keeps the game's far distance in both views and every state", function(t)
        local w = world(t)
        near(w.sent[#w.sent].far, 310)
        for _, n in ipairs({"AST_Sneaking", "AST_Standing_Aiming", "AST_Standing"}) do local a, b = w.enter(n) near(a, 310) near(b, 310) end
    end},
    {"one notch back moves smoothly and every state follows", function(t)
        local w = world(t)
        w.wheel(-1)
        near(w.sent[#w.sent].far, 356.5)
        assert(w.sent[#w.sent].time == 0.3, "the move has no time of its own")
        for _, n in ipairs({"AST_Sneaking", "AST_Standing_Aiming", "AST_OnHorseIdle"}) do local a, b = w.enter(n) near(a, 356.5) near(b, 356.5) end
        assert(w.controller.POV == 2 and w.controller.bIsPOVChangeLocked == false)
    end},
    {"notches add up, a reversal returns, a double value counts twice", function(t)
        local w = world(t)
        for _ = 1, 3 do w.wheel(-1) end
        near(w.sent[#w.sent].far, 310 * 1.15 ^ 3)
        w.wheel(2) w.wheel(1)
        near(w.sent[#w.sent].far, 310)
    end},
    {"the far end holds and sends nothing more", function(t)
        local w = world(t)
        for _ = 1, 30 do w.wheel(-1) end
        near(w.sent[#w.sent].far, 1000)
        local n = #w.sent
        w.wheel(-1)
        assert(#w.sent == n, "sends at the end of the range")
    end},
    {"closer than the minimum is first person, a notch back returns to the minimum", function(t)
        local w = world(t)
        for _ = 1, 9 do w.wheel(1) end
        near(w.sent[#w.sent].far, 100)
        assert(w.controller.POV == 2, "first person before the minimum was reached")
        w.wheel(1)
        assert(w.controller.POV == 0, "no first person")
        w.wheel(1)
        assert(w.controller.POV == 0)
        w.wheel(-1)
        assert(w.controller.POV == 1, "the native return must choose Close")
        near(w.sent[#w.sent].far, 100)
    end},
    {"native transitions at the near end are not duplicated by the mod", function(t)
        local w = world(t, "100")
        w.controller.raw.props.POV = 0
        w.wheel(-1)
        assert(w.controller.POV == 1 and #w.views == 0)
        w.wheel(1)
        assert(w.controller.POV == 0 and #w.views == 0)
        w.wheel(-1)
        w.wheel(-1)
        near(w.sent[#w.sent].far, 115)
    end},
    {"every press of the button changes what the player sees", function(t)
        local w = world(t)
        w.wheel(-1)
        for i = 1, 4 do
            w.button()
            assert(w.controller.POV == (i % 2 == 1 and 0 or 1), "press " .. i .. " shows view " .. w.controller.POV)
            assert(w.controller.bIsPOVChangeLocked == false, "the view stays locked")
        end
        near(w.sent[#w.sent].far, 356.5)
        w.controller.raw.props.bIsPOVChangeLocked = true
        w.button()
        assert(w.controller.POV == 1 and w.controller.bIsPOVChangeLocked == true, "touched a locked view")
        w.controller.raw.props.bIsPOVChangeLocked, w.controller.raw.props.POV = false, 3
        local n = #w.views
        w.button()
        assert(#w.views == n, "left the character editor")
    end},
    {"a rider is never closer than the game shows him", function(t)
        local w = world(t)
        for _ = 1, 4 do w.wheel(1) end
        local a = w.enter("AST_OnHorseGallop") near(a, 320)
        w.wheel(1)
        near(w.sent[#w.sent].far, 320)
    end},
    {"on a horse the first notch back is seen at once, whatever the distance on foot was", function(t)
        local w = world(t)
        for _ = 1, 9 do w.wheel(1) end
        near(w.sent[#w.sent].far, 100)
        w.riding = true w.enter("AST_OnHorseIdle")
        w.wheel(-1)
        near(w.sent[#w.sent].far, 320 * 1.15)
        w.wheel(1)
        near(w.sent[#w.sent].far, 320)
    end},
    {"on a horse the nearest end holds, no first person by the wheel or the button", function(t)
        local w = world(t)
        w.riding = true w.enter("AST_OnHorseIdle")
        local n = #w.sent
        for _ = 1, 3 do w.wheel(1) end
        w.button()
        assert(w.controller.POV == 2 and w.controller.bIsPOVChangeLocked == false, "view " .. w.controller.POV)
        assert(#w.sent == n, "sends at the nearest end")
        near(w.enter("AST_OnHorseIdle"), 320)
        assert(not table.concat(w.log):find("error", 1, true), w.log[#w.log])
    end},
    {"a ride without a turn of the wheel leaves the distance on foot alone", function(t)
        local w = world(t)
        for _ = 1, 4 do w.wheel(1) end
        w.riding = true w.enter("AST_OnHorseIdle") w.wheel(1) w.button()
        w.riding = false
        local a = w.enter("AST_Standing")
        near(a, 310 / 1.15 ^ 4)
    end},
    {"a dialogue keeps no distance and a lock of the game is respected", function(t)
        local w = world(t)
        w.controller.raw.props.bIsPOVChangeLocked = true
        local n = #w.sent
        w.wheel(-1)
        assert(#w.sent == n and w.controller.bIsPOVChangeLocked == true, "touched a locked view")
        w.controller.raw.props.bIsPOVChangeLocked = false
        w.wheel(-1)
        local a, b = w.enter("AST_Dialogue") assert(a == 0 and b == 0, "gave the dialogue a distance")
    end},
    {"a new camera after a load gets the distance", function(t)
        local w = world(t)
        w.wheel(-1) w.wheel(-1)
        w.manager.raw.alive = false
        w.camera() w.enter("AST_Sneaking")
        local restart = w.hooks["/Script/Engine.PlayerController:ClientRestart"][1]
        restart() restart()
        assert(#w.frames == 1, "queued twice")
        w.run()
        near(w.sent[#w.sent].far, 310 * 1.15 ^ 2)
        local a = w.enter("AST_Standing_Aiming") near(a, 310 * 1.15 ^ 2)
    end},
    {"the distance is stored once after the wheel rests and read at the next start", function(t)
        local w = world(t)
        for _ = 1, 3 do w.wheel(-1) end
        assert(w.disk == nil, "wrote during the move")
        w.rest()
        assert(w.disk == "471", tostring(w.disk))
        assert(w.saves == 1, "stored " .. w.saves .. " times")
        near(world(t, w.disk).sent[1].far, 471)
    end},
    {"a damaged or foreign file is ignored, a full disk changes nothing else", function(t)
        for _, text in ipairs({"", "abc", "99999", "-5", "nan", "0"}) do near(world(t, text).sent[1].far, 310) end
        local w = world(t)
        w.full = true
        w.wheel(-1) w.rest()
        near(w.sent[#w.sent].far, 356.5)
        assert(w.log[#w.log]:find("not stored", 1, true))
    end},
    {"an unchanged state is not written again", function(t)
        local w = world(t)
        local n = w.writes
        w.hooks["/Script/Engine.PlayerController:ClientRestart"][1]() w.run()
        assert(w.writes == n, "wrote " .. w.writes - n .. " equal lengths")
    end},
    {"a burst uses no state scan and a replacement camera is found", function(t)
        local w = world(t)
        for i = 1, 3 do w.wheel(-1) end
        assert(not w.walks, "walked the map")
        assert(w.lookups == 1, "searched again for the local controller")
        w.camera() w.enter("AST_Standing") w.wheel(1)
        assert(not w.walks)
        near(w.enter("AST_Sneaking"), 310 * 1.15 ^ 2)
    end},
    {"a refused setting does not block the next native transition", function(t)
        local w = world(t)
        w.refused = true
        w.wheel(-1)
        w.refused = false
        near(w.enter("AST_Sneaking"), 310)
        w.wheel(-1)
        near(w.enter("AST_Standing"), 356.5)
    end},
    {"a rejected request can be retried at either end", function(t)
        for _, row in ipairs({{"940", -1, 1000}, {"105", 1, 100}}) do
            local w = world(t, row[1])
            w.refused = true
            w.wheel(row[2]) w.rest()
            near(w.enter("AST_Sneaking"), tonumber(row[1]))
            assert(w.disk == row[1])
            w.refused = false
            w.wheel(row[2]) w.rest()
            near(w.sent[#w.sent].far, row[3])
            assert(w.disk == tostring(row[3]) and w.saves == 1 and w.controller.POV ~= 0)
        end
    end},
    {"the first state after restart already has the selected distance", function(t)
        local w = world(t, "620")
        w.camera()
        w.hooks["/Script/Engine.PlayerController:ClientRestart"][1]({get = function() return w.controller end})
        local a, b = w.enter("AST_Sneaking")
        near(a, 620) near(b, 620)
        w.run()
        near(w.sent[#w.sent].far, 620)
    end},
    {"a late camera is retried and a permanent absence is bounded", function(t)
        local w = world(t, "620")
        local restart = w.hooks["/Script/Engine.PlayerController:ClientRestart"][1]
        w.manager.raw.alive = false
        restart() w.run()
        assert(#w.frames == 1)
        w.camera() w.enter("AST_Standing") w.run()
        near(w.sent[#w.sent].far, 620)
        assert(#w.frames == 0)
        w.manager.raw.alive = false
        restart() w.run() w.run() w.run()
        assert(#w.frames == 0)
    end},
    {"an error of one notch frees the view and is logged", function(t)
        local w = world(t)
        w.camera() w.enter("AST_Standing")
        w.manager.raw.props.StateMachineComponent.raw.props.StateMachineInstance = {IsValid = function() error("broken state") end}
        w.wheel(-1)
        assert(w.controller.bIsPOVChangeLocked == false)
        assert(w.log[#w.log]:find("broken state", 1, true), "silent error")
    end}}

local function run(text, loud)
    local failed = 0
    for _, case in ipairs(cases) do
        local ok, err = pcall(case[2], text)
        if not ok then failed = failed + 1 end
        if loud or not ok and loud ~= false then print((ok and "pass " or "FAIL ") .. case[1] .. (ok and "" or " | " .. tostring(err))) end
    end
    return failed
end

local failed = run(source, true)
-- While the module itself fails, a failing variant proves nothing.
if arg[2] == "mutants" and failed == 0 then
    local broken = {
        {"only the state in use changes", '    if not sending then timed("settings", incoming, context, row) end', ""},
        {"a failed send locks future transitions", "    sending = false", ""},
        {"the copy is missed", "    setLength(row:get(), length)", ""},
        {"the far view alone changes", "    write(settings.ThirdPersonCameraSettingDataClose, length)", ""},
        {"no time for the move", "    if seconds then manager:OverrideTransitionDuration(seconds) end\n", ""},
        {"the game reacts as well", "        controller.bIsPOVChangeLocked = true\n", ""},
        {"the view stays locked", "        controller.bIsPOVChangeLocked = false\n", ""},
        {"a lock of the game is ignored", " or controller.bIsPOVChangeLocked then return end", " then return end"},
        {"the direction is turned round", "now / FACTOR ^ notches", "now * FACTOR ^ notches"},
        {"no far end", "math.min(MAX, math.max(nearest, now / FACTOR ^ notches))", "math.max(nearest, now / FACTOR ^ notches)"},
        {"no first person", "        if nearest == MIN then controller:SwitchPOV(FIRST, true) end\n", ""},
        {"first person on a horse by the wheel", "        if nearest == MIN then controller:SwitchPOV(FIRST, true) end\n", "        controller:SwitchPOV(FIRST, true)\n"},
        {"first person on a horse by the button", "controller.POV > FAR or controller:IsHorseRiding() then", "controller.POV > FAR then"},
        {"dead notches on a horse", "local now = math.max(distance, nearest)", "local now = distance"},
        {"a rider comes closer than the game shows him", "controller:IsHorseRiding() and RIDING_MIN or MIN", "MIN"},
        {"no way back from first person", "if controller.POV == FIRST or", "if false or"},
        {"the button keeps the game's three steps", 'take("TogglePOVInput_Released", "button", toggle)', 'take("TogglePOVInput_Released", "button", function(c) c:SwitchPOV((c.POV + 1) % 3, true) end)'},
        {"the button leaves the character editor", "controller.POV > FAR or controller:IsHorseRiding()", "controller:IsHorseRiding()"},
        {"riders too close", "math.max(value, RIDING_MIN)", "distance"},
        {"the dialogue gets a length", "if now > 0 and now ~= length", "if now ~= length"},
        {"a new camera is forgotten", 'RegisterHook("/Script/Engine.PlayerController:ClientRestart", adopt)', 'RegisterHook("/Script/Engine.PlayerController:ClientRestart", function() end)'},
        {"stored at every notch", "resting = resting or MakeActionHandle()", "resting = MakeActionHandle()"},
        {"the second thread of UE4SS", "RetriggerableExecuteInGameThreadWithDelay(resting, REST_MS, store)", "ExecuteWithDelay(REST_MS, store)"},
        {"stored at once", "RetriggerableExecuteInGameThreadWithDelay(resting, REST_MS, store)", "store()"},
        {"a wild number is taken from the file", "if n and n >= MIN and n <= MAX then", "if n then"}}
    for _, m in ipairs(broken) do
        local a, b = source:find(m[2], 1, true)
        assert(a and not source:find(m[2], b + 1, true), "anchor of: " .. m[1])
        local n = run(source:sub(1, a - 1) .. m[3] .. source:sub(b + 1), false)
        if n == 0 then failed = failed + 1 end
        print((n > 0 and "caught   " or "SURVIVED ") .. m[1])
    end
end
print(failed == 0 and "OK" or failed .. " FAILED")
os.exit(failed == 0 and 0 or 1)
