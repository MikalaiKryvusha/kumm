-- The separate menu «Графика» without the game: lua komp_menu166.lua <KrinikOblivionGraphics/Scripts/menu.lua> [broken]
-- A page with a stand-in for widgets, slots, frames, timers and the world, cases M2 to M13 and M17 of TC_komp_menu166.md. What the game cannot show in a minute is
-- walked here: Escape, another page and the end of the window at every moment of the way in and out. Afterwards the page has to be the one of before, word for word.
-- With "broken" one part of the script is removed each time, every copy has to fail. GAP: the widgets of the game are modelled, the run in the game proves them.
local path, broken = arg[1], arg[2] == "broken"
local source = assert(io.open(path, "rb")):read("a"):gsub("\r\n", "\n")
local CLOSED, SEEN = 1, 4

local function run(code)
    local now, frame, last, passed, touched = 0, 1 / 60, 0, 0, 0
    local timers, engine = {}, {}
    local function handle() last = last + 1 return last end
    local function later(frames, f) engine[#engine + 1] = {at = now + frames * frame - 1e-9, f = f} end
    local function pass(seconds)
        for _ = 1, math.floor(seconds / frame + 0.5) do
            now = now + frame
            local ready, rest, due = {}, {}, {}
            for _, e in ipairs(engine) do table.insert(now >= e.at and ready or rest, e) end
            engine = rest
            for _, e in ipairs(ready) do e.f() end
            for h, t in pairs(timers) do if t.loop or now >= t.at - 1e-9 then due[#due + 1] = h end end
            table.sort(due)
            for _, h in ipairs(due) do
                local t = timers[h]
                if t then
                    if t.every then t.at = now + t.every elseif not t.loop then timers[h] = nil end
                    t.f()
                end
            end
        end
    end
    local function timersOf() local looks, others = 0, 0 for _, t in pairs(timers) do if t.every then looks = looks + 1 else others = others + 1 end end return looks, others end

    -- widgets
    local all = {}
    local function named(name) return {ToString = function() return name end} end
    local function slot()
        local s = {o = {Left = 1, Top = 2, Right = 3, Bottom = 4}, a = {Minimum = {X = 0, Y = 0}, Maximum = {X = 0.5, Y = 1}}, l = {X = 0.5, Y = 0.5}}
        function s:IsValid() return true end
        for name, field in pairs({Offsets = "o", Anchors = "a", Alignment = "l"}) do
            s["Get" .. name] = function(self) return self[field] end
            s["Set" .. name] = function(self, v) self[field] = v end
        end
        return s
    end
    local function widget(name, class, ...)
        local w = {name = name, id = #all + 1, alive = true, see = SEEN, op = 1, kids = {}, Slot = slot(), RenderTransformPivot = {X = 0.5, Y = 0.5},
            RenderTransform = {Translation = {X = 0, Y = 0}, Scale = {X = 1, Y = 1}, Shear = {X = 0, Y = 0}, Angle = 0}}
        all[w.id] = w
        local function live(self) assert(self.alive, "a dead widget was touched: " .. name) end
        function w:IsValid() return self.alive end
        function w:GetAddress() return self.id end
        function w:GetFName() return named(name) end
        function w:GetClass() return {GetFName = function() return named(class or "Widget") end} end
        function w:GetVisibility() return self.see end
        function w:SetVisibility(v) live(self) self.see = v end
        function w:GetRenderOpacity() return self.op end
        function w:SetRenderOpacity(v) live(self) self.op = v touched = touched + 1 end
        function w:SetRenderTransform(t) live(self) self.RenderTransform = t end
        function w:SetRenderTransformPivot(p) live(self) self.RenderTransformPivot = p end
        function w:SetRenderTransformAngle(a) self.RenderTransform.Angle = a end
        function w:GetParent() return self.up end
        function w:GetChildAt(i) return self.kids[i + 1] end
        function w:GetChildrenCount() return #self.kids end
        function w:RemoveFromParent() for i, k in ipairs(self.up.kids) do if k == self then table.remove(self.up.kids, i) end end self.up, self.gone = nil, true end
        function w:add(k) self.kids[#self.kids + 1] = k k.up = self return self end
        function w:AddChildToCanvas(k) self:add(k) return k.Slot end
        for _, k in ipairs({...}) do w:add(k) end
        return w
    end
    local function number(x) return type(x) == "table" and (function() local t = {} for k, v in pairs(x) do t[#t + 1] = k .. number(v) end table.sort(t) return "{" .. table.concat(t, ",") .. "}" end)() or ("%.3f"):format(x) end

    -- the page of graphics in the window of the player
    local menu, page, list, rows, grass, steps, pale, button, layer, box, keys
    local LAYER = "MenuStateHandler::UpdateMenuState"
    local world = {}
    local function row(class, name, cvar)
        local plate = widget("Background")
        local w = widget(name, "WBP_Modern_Settings_" .. class)
        w.WidgetTree = {RootWidget = widget("root", nil, widget("size", nil, plate))}
        w.plate, w.FocusBackground = plate, widget("light of " .. name)
        w.FocusBackground.see = CLOSED
        if cvar then w.Slider = widget("slider of " .. name) w.Slider.SettingData = {CVAR = named(cvar)} end
        function w:GetSettingRow() return {Name = named(name), ButtonProperties = {Commands = {}}} end
        function w:SetFocus() end
        return w
    end
    local function build()
        button = row("ButtonWidget_C", "Настроить в игре")
        grass, steps, pale = row("SliderWidget_C", "Плотность травы", "grass.DensityScale"), row("StepsWidget_C", "Качество теней"), row("SliderWidget_C", "Тени", "r.Shadow.DistanceScale")
        pale.op = 0.5
        local hidden = row("StepsWidget_C", "V-Sync")
        rows = {widget("Общие", "WBP_Modern_Settings_CategoryLabelWidget_C"), button, row("SliderWidget_C", "Лимит", "Altar.GraphicsOptions.FrameRateLimit"), hidden,
            widget("Качество", "WBP_Modern_Settings_CategoryLabelWidget_C"), grass, steps, pale}
        list = widget("list", nil, table.unpack(rows))
        list.ScrollBarVisibility = 0
        function list:SetScrollBarVisibility(v) self.ScrollBarVisibility = v end
        function list:ScrollWidgetIntoView() end
        local panel = widget("panel")
        function panel:GetScrollBox() return list end
        function panel:OnChildHovered(w) for _, r in ipairs(rows) do if r.FocusBackground then r.FocusBackground.see = r == w and SEEN or CLOSED end end end
        menu = widget("menu", "WBP_Modern_SettingsMenu_C")
        for _, n in ipairs({"Header", "DetailsSwitcher", "version", "SSDWarning", "PageIcon", "PageTitle", "Footer"}) do menu[n] = widget(n) end
        menu.Footer.see = CLOSED
        menu.right = widget("Right", nil, widget("box of the panel", nil, menu.DetailsSwitcher))
        local width = widget("box", nil, widget("overlay", nil, widget("line", nil, menu.PageTitle)))
        width.WidthOverride = 935
        function width:SetWidthOverride(v) self.WidthOverride = v end
        menu.half, menu.width = widget("half", nil, width), width
        menu.MainMenuBackground = widget("ground", nil, widget("picture"))
        menu.MainMenuBackground.see = CLOSED
        local hints = widget("hints")
        keys = widget("keys", nil, widget("the line above the keys"), hints)
        widget("bands", nil, widget("the dark band"), widget("overlay", nil, keys))
        menu.Footer.BA_Box = hints
        function menu.Footer:AddInputHint(action) hints:add(widget("hint")) assert(action) end
        function menu:ClearFooter() for _, k in ipairs(hints.kids) do k.up = nil end hints.kids = {} end
        menu.WidgetTree, menu.IsInPlayerMenu, menu.on, menu.bIsSettingsLocked = widget("tree"), true, true, false
        menu.PageSwitcher = {GetSwitcher = function() return {GetActiveWidget = function() return panel end} end, GetCurrentWidget = function() return panel end}
        function menu:IsActivated() return self.on end
        page = widget("window", "WBP_ModernMenu_Player_C")
        page.modern_header, page.modern_footer, page.SettingsMenu, page.on = widget("top"), widget("bottom"), menu, true
        function page:IsActivated() return self.on end
        box = widget("the box")
        box.bIsInventoryCameraActive = true
        function box:EnableInventoryCamera(on)
            if on == self.bIsInventoryCameraActive then return end
            self.bIsInventoryCameraActive = on
            if on then world.blur = 10 later(3, function() if box.bIsInventoryCameraActive then world.inside, world.water = true, false end end) else world.inside, world.water, world.blur = false, true, 10 end
        end
        page.player_render = widget("render")
        page.player_render.BoxBP = box
        world.stack, world.inside, world.water, world.blur = {LAYER, LAYER}, true, false, 10
    end
    local function snap()
        local out = {}
        for _, w in ipairs(all) do
            if w.name ~= "hands" and w.name ~= "object" and w ~= layer.top and not w.gone and w.alive and w.name ~= "hint" and not w.name:find("^light of") then
                out[#out + 1] = w.name .. w.id .. " " .. w.see .. " " .. number(w.op) .. number(w.RenderTransform) .. number(w.RenderTransformPivot) .. number(w.Slot.o) .. number(w.Slot.a) .. number(w.Slot.l)
            end
        end
        return table.concat(out, "\n") .. "\nwidth " .. menu.width.WidthOverride .. " lock " .. tostring(menu.bIsSettingsLocked) .. " bar " .. list.ScrollBarVisibility .. " hints " .. #keys.kids[2].kids .. " band " .. layer.top.op
            .. " ground " .. #menu.MainMenuBackground.kids
    end
    local function stands() return #world.stack == 2 and world.inside and not world.water and world.blur == 10 end
    local function lives() return #world.stack == 0 and not world.inside and world.water and world.blur == 0 end

    layer = widget("layer")
    layer.top = widget("the dark band of the top")
    layer.Blur = widget("blur", nil, widget("canvas", nil, layer.top))
    function layer.Blur:SetBlurStrength(v) world.blur = v end
    local ui, freeze, hands = widget("ui"), widget("freeze"), widget("hands")
    function ui:GetPrimaryGameLayout() if world.away then world.away = nil error("the common layer refuses") end return layer end
    freeze.FreezeStack = {ForEach = function(_, f) for i, n in ipairs(world.stack) do f(i, {get = function() return {Name = named(n)} end}) end end}
    function freeze:UnFreeze(n, core) assert(core == false, "bug 289, the old core") for i = #world.stack, 1, -1 do if world.stack[i] == n then table.remove(world.stack, i) return end end error("no layer " .. n) end
    function freeze:Freeze(n, core)
        assert(core == false, "bug 289, the old core")
        if (world.refuse or 0) > 0 then world.refuse = world.refuse - 1 error("the engine refuses") end
        world.stack[#world.stack + 1] = n
    end
    setmetatable(hands, {__index = function(_, k) if k == "PlayerCameraManager" then return {ViewTarget = {Target = world.inside and box or layer}} end error("the menu asks the player for " .. tostring(k)) end}) -- no question about enemies or health, his word of 24 December 12:19
    local text = widget("text")
    function text:TextFromStringTable(_, key) return named(key:match("[^_]+$")) end

    local said = {}
    local env = setmetatable({
        os = {clock = function() return now end}, print = function(s) said[#said + 1] = s end, FName = function(s) return s end, FText = function(s) return s end,
        MakeActionHandle = handle, CancelDelayedAction = function(h) timers[h] = nil end,
        LoopInGameThreadAfterFrames = function(_, f) local h = handle() timers[h] = {f = f, loop = true} return h end,
        LoopInGameThreadWithDelay = function(ms, f) local h = handle() timers[h] = {f = f, at = now + ms / 1000, every = ms / 1000} return h end,
        RetriggerableExecuteInGameThreadWithDelay = function(h, ms, f) timers[h] = {f = f, at = now + ms / 1000} return h end,
        ExecuteInGameThreadWithDelay = function(ms, f) timers[handle()] = {f = f, at = now + ms / 1000} end,
        ExecuteInGameThreadAfterFrames = function(n, f) later(n, f) end,
        FindFirstOf = function(c) return ({VAltarUISubsystem = ui, VFreezeInMenuSubsystem = freeze, VAltarPlayerController = hands})[c] or error("asked for " .. c) end,
        FindAllOf = function(c) return ({WBP_ModernMenu_Player_C = {page}, WBP_Modern_SettingsMenu_C = {menu}})[c] or error("asked for all " .. c) end,
        StaticFindObject = function(n) return n:find("KismetTextLibrary") and text or widget("object") end,
        StaticConstructObject = function() local p = widget("veil") function p:SetBrushFromTexture() end function p:SetColorAndOpacity() end return p end,
    }, {__index = _G})
    local Menu = assert(load(code, "menu.lua", "t", env))()
    Menu.inputs = {Generic_Back = "back", SettingMenu_Reset = "reset"}
    local function check(case, ok) assert(ok, case .. (said[1] and " · said: " .. said[1] or "")) passed = passed + 1 end
    local function alone(w)
        for _, r in ipairs(rows) do if r ~= w and r.see ~= CLOSED and r.op ~= 0 then return false end end
        return menu.right.op == 0 and menu.PageTitle.op == 0 and menu.Footer.op == 0 and list.ScrollBarVisibility == 2 and w.op == (w == pale and 0.5 or 1)
    end
    local function whole()
        for _, r in ipairs(rows) do if r.see ~= CLOSED and r.op ~= (r == pale and 0.5 or 1) then return false end end
        return menu.op == 1 and menu.right.op == 1 and menu.right.see == SEEN and menu.DetailsSwitcher.see == SEEN and menu.PageTitle.op == 1 and menu.Footer.op == 1 and list.ScrollBarVisibility == 0 and menu.width.WidthOverride == 850
    end
    local function light(w) menu.PageSwitcher.GetCurrentWidget():OnChildHovered(w) Menu.focus(w) end
    local function step(w) light(w) Menu.step(w) end

    build()
    local before = snap()
    check("nothing works before the button", timersOf() == 0 and not Menu.active())
    Menu.grab(grass.Slider) Menu.step(grass) Menu.escape() Menu.release() pass(1) check("the events of the page change nothing", snap() == before and stands())
    Menu.open(button) pass(1) check("M2 the menu is there and the world lives", whole() and lives() and menu.bIsSettingsLocked)
    check("M2 the rows the world does not answer to are gone", rows[1].see == CLOSED and button.see == CLOSED and rows[3].see == CLOSED and rows[5].see == SEEN and grass.plate.op == 0)
    local looks, others = timersOf() check("M2 at rest ten looks a second and nothing else", looks == 1 and others == 0)
    touched = 0 pass(20) check("M2 at rest no widget is touched", touched == 0)
    Menu.grab(grass.Slider) pass(0.3) check("M3 half way", steps.op > 0.4 and steps.op < 0.6) pass(0.4) check("M3 its row is alone", alone(grass) and steps.see == 2) pass(9) check("M3 held for long", alone(grass))
    light(steps) pass(0.5) check("M3 the light elsewhere changes nothing while it is held", alone(grass)) 
    Menu.release() pass(0.7) check("M4 let go", whole())
    step(grass) pass(0.7) check("M5 a step", alone(grass) and steps.see == 3) pass(3.3) step(grass) pass(4.9) check("M5 the second step starts the time anew", alone(grass)) pass(0.8) check("M5 and back", whole())
    step(grass) pass(1) step(pale) pass(0.7) check("M5 a step on another row", alone(pale)) pass(6) check("M5 the pale row is pale again", whole())
    step(grass) pass(1) light(steps) pass(0.7) check("another row gets the light", whole())
    step(grass) pass(1) Menu.escape() pass(0.7) check("M17 Escape while the row is alone", whole() and Menu.active()) pass(6) check("M17 and nothing comes later", whole())
    Menu.escape() pass(1) check("M7 Escape leads to the page", not Menu.active() and stands()) check("M8 the page is the one of before", snap() == before)
    looks, others = timersOf() check("closed, nothing works", looks == 0 and others == 0)

    -- The end of a pull is never reported, finding 7 of the review of 0.4.6. Escape is the way out: the menu first, then the page. A late report changes nothing.
    Menu.open(button) pass(1) Menu.grab(grass.Slider) pass(20) check("M25 no word of the end", alone(grass))
    Menu.escape() pass(0.7) check("M25 Escape brings the menu back", whole() and Menu.active() and lives())
    Menu.grab(grass.Slider) pass(0.7) check("M25 the next pull hides the rest again", alone(grass)) Menu.release() pass(0.7) check("M25 and gives it back", whole())
    Menu.grab(grass.Slider) pass(0.7) Menu.escape() pass(0.7) Menu.release() pass(0.7) check("M25 a late end changes nothing", whole() and Menu.active())
    Menu.escape() pass(1) check("M25 the page", not Menu.active() and snap() == before and stands())
    -- A call of the engine refuses while the menu goes, finding 6. The settings may not stay locked, the page is whole, what refuses is told, and the next time all is as ever.
    for _, way in ipairs({"escape", "drop"}) do
        for name, refuse in pairs({["one layer"] = function() world.refuse = 1 end, ["both layers"] = function() world.refuse = 2 end, ["the common layer"] = function() world.away = true end}) do
            local what = "M26 " .. way .. ", " .. name .. ": "
            Menu.open(button) pass(1) said = {} refuse()
            local ok, err = pcall(Menu[way]) check(what .. "no error goes out, " .. tostring(err), ok)
            pass(1.2) check(what .. "the settings are free", not Menu.active() and not menu.bIsSettingsLocked)
            check(what .. "told " .. #said .. " times", #said == (name == "both layers" and 2 or 1))
            check(what .. "the camera is in its box again", world.inside and world.blur == 10)
            world.stack, world.refuse, world.away, layer.top.op, said = {LAYER, LAYER}, nil, nil, 1, {}
            check(what .. "the page", snap() == before)
            Menu.open(button) pass(1) check("M26 the next time", whole() and lives()) Menu.escape() pass(1) check("M26 the next page", snap() == before and stands())
        end
    end

    -- Escape at every moment, twice in one frame, the button once more at every moment.
    for t = 0, 90 do
        Menu.open(button) pass(t * frame) Menu.escape() Menu.escape() Menu.open(button) pass(1.2)
        if Menu.active() then check("M17 Escape after " .. t .. " frames was too early, the menu is whole", whole() and lives()) Menu.escape() pass(1.2) end
        check("M17 Escape after " .. t .. " frames, the page", not Menu.active() and snap() == before and stands())
        Menu.open(button) pass(1) Menu.escape() pass(t * frame) Menu.open(button) Menu.escape() pass(1.2)
        if Menu.active() then Menu.escape() pass(1.2) end
        check("M17 the button " .. t .. " frames after Escape, the page", not Menu.active() and snap() == before and stands())
    end
    -- Another page of the settings at every moment: the page is whole in the same frame, the world stands.
    for t = 0, 90 do
        Menu.open(button) pass(t * frame) Menu.drop() check("M15 another page after " .. t .. " frames", snap() == before and #world.stack == 2 and not Menu.active()) pass(0.5) check("M15 the world stands", stands())
        Menu.open(button) pass(1) step(grass) pass(t * frame) Menu.drop() check("M15 another page " .. t .. " frames after a step", snap() == before) pass(7) check("M15 and nothing comes later", snap() == before and stands())
        Menu.open(button) pass(1) Menu.escape() pass(t * frame) Menu.drop() pass(0.5) check("M15 another page " .. t .. " frames after Escape", snap() == before and stands())
    end
    -- The window closes, by the player or by the death of the hero: the game has taken its layers and its camera away itself.
    for t = 0, 90 do
        Menu.open(button) pass(t * frame) menu.on, page.on, world.stack, world.inside, world.water = false, false, {}, false, true
        box.bIsInventoryCameraActive = false
        Menu.drop() check("M10 the window closes after " .. t .. " frames", snap():gsub(" band [%d.]+", "") == before:gsub(" band [%d.]+", "") and #world.stack == 0)
        pass(1.5) check("M10 the world runs, the blur is the one of the game", #world.stack == 0 and world.blur == 10 and layer.top.op == 1 and select(1, timersOf()) == 0)
        menu.on, page.on, world.stack, world.inside, world.water, box.bIsInventoryCameraActive = true, true, {LAYER, LAYER}, true, false, true
        check("M11 the next window", snap() == before)
    end
    -- The widgets are gone in the middle, as at the load of a save after a death.
    for _, t in ipairs({0, 5, 20, 40, 70, 100}) do
        Menu.open(button) pass(1) step(grass) pass(t * frame)
        for _, w in ipairs(all) do if w ~= layer and w ~= layer.top and w ~= layer.Blur and w ~= ui and w ~= freeze and w ~= hands and w ~= text and w.name ~= "canvas" then w.alive = false end end
        pass(7) check("M13b the window is gone " .. t .. " frames after a step", not Menu.active() and select(2, timersOf()) == 0)
        all = {layer, layer.top, layer.Blur} said = {}
        layer.top.op = 1
        build() before = snap()
        Menu.open(button) pass(1) check("M13b the next window opens the menu", whole() and lives()) Menu.escape() pass(1) check("M13b and its page is whole", snap() == before and stands())
    end
    check("nothing was said", #said == 0)
    return passed
end

if not broken then
    print("PASS " .. run(source) .. " checks")
    return
end
local function without(a, b)
    local i, j = source:find(a, 1, true)
    assert(i and not source:find(a, j + 1, true), "anchor: " .. a)
    return source:sub(1, i - 1) .. b .. source:sub(j + 1)
end
for _, m in ipairs({
    {"the page is not put back", "        undo(s)\n        for _, p in ipairs(s.parts or {}) do if valid(p.w) and p.k ~= 1 then p.w:SetRenderOpacity(1) end end\n", ""},
    {"another page leaves the look of the menu", "        undo(s)\n        whole(s, 1)\n", "        whole(s, 1)\n"},
    {"the lock stays", "                session = nil\n                unlock(s)\n", "                session = nil\n"},
    {"the button takes the lock of the menu for the one of the page", "            ExecuteInGameThreadAfterFrames(3, function()\n                if session ~= s then return end\n                session = nil\n",
        "            session = nil\n            ExecuteInGameThreadAfterFrames(3, function()\n"},
    {"the world is not stopped again", "    stopHolding()\n    stand(s)\n", "    stopHolding()\n"},
    {"the old core takes part", "s.freeze.Freeze, s.freeze, FName(name), false", "s.freeze.Freeze, s.freeze, FName(name), true"},
    {"the 3 s do not start anew", "    RetriggerableExecuteInGameThreadWithDelay(holding, Menu.hold, back)", "    if not s.once then s.once = true RetriggerableExecuteInGameThreadWithDelay(holding, Menu.hold, back) end"},
    {"Escape closes at once", "    if s.row then back() else Menu.close() end", "    Menu.close()"},
    {"Escape is deaf while the handle is held", "    if not s then return end\n    if s.row then back()", "    if not s or s.held then return end\n    if s.row then back()"},
    {"a layer that refuses locks the settings", "try(s.freeze.Freeze, s.freeze, FName(name), false)", "s.freeze:Freeze(FName(name), false)"},
    {"the common layer locks the settings", "try(band, s)", "band(s)"},
    {"a question about enemies", "            live(s)\n", "            if #s.hands.HostileAIs > 0 then return Menu.close() end\n            live(s)\n"},
    {"the picture of the dark edge stays", "function() if valid(picture) then picture:RemoveFromParent() end end", "function() end"},
    {"the loop of the fade never ends", "        CancelDelayedAction(s.loop)\n        s.loop = nil\n        -- As long", "        -- As long"},
    {"the blur of the game is lost", "if not session then blur(10)", "if not session then"},
}) do
    local ok, err = pcall(run, without(m[2], m[3]))
    assert(not ok, "not caught: " .. m[1])
    print("caught: " .. m[1] .. " · " .. tostring(err):gsub("^.-:%d+: ", ""):sub(1, 120))
end
