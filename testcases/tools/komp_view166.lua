-- The transparent settings of graphics without the game: lua komp_view166.lua <mods/KrinikOblivionGraphics/Scripts/view.lua>
-- A page of four rows with a stand-in for widgets, frames and timers. Cases V1 to V8 of TC_komp_transparent166.md. The game itself is another proof.
local now, frame, calls = 0, 1 / 60, 0
os.clock = function() return now end
local timers, last = {}, 0
function MakeActionHandle() last = last + 1 return last end
function CancelDelayedAction(h) local had = timers[h] ~= nil timers[h] = nil return had end
function LoopInGameThreadAfterFrames(_, f) local h = MakeActionHandle() timers[h] = {f = f, loop = true} return h end
function LoopInGameThreadWithDelay(ms, f) local h = MakeActionHandle() timers[h] = {f = f, at = now + ms / 1000, every = ms / 1000} return h end
function RetriggerableExecuteInGameThreadWithDelay(h, ms, f) timers[h] = {f = f, at = now + ms / 1000} return h end
local function pass(seconds)
    for _ = 1, math.floor(seconds / frame + 0.5) do
        now = now + frame
        local due = {}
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
local function idle() return next(timers) == nil end

local count = 0
local function widget(name, opacity)
    count = count + 1
    local w = {name = name, opacity = opacity or 1, id = count, alive = true}
    function w:IsValid() return self.alive end
    function w:GetAddress() return self.id end
    function w:GetRenderOpacity() return self.opacity end
    w.see = 4
    function w:GetVisibility() return self.see end
    function w:SetVisibility(v) assert(self.alive, "a dead widget was touched: " .. name) self.see = v end
    function w:SetRenderOpacity(o) assert(self.alive, "a dead widget was touched: " .. name) self.opacity = o calls = calls + 1 end
    return w
end
local rows, menu, player, world, layout
local function page()
    rows = {}
    for i = 1, 4 do
        rows[i] = widget("row" .. i, i == 4 and 0.5 or 1) -- the fourth is locked, the game shows it paler
        rows[i].Slider = widget("slider" .. i)
        rows[i].FocusBackground = widget("light" .. i)
        rows[i].lit = false
        local plate = widget("plate" .. i)
        rows[i].plate = plate
        function plate:GetFName() return {ToString = function() return "Background" end} end
        rows[i].WidgetTree = {RootWidget = {GetChildAt = function() return {GetChildAt = function() return plate end} end}}
        local row = rows[i]
        function row.FocusBackground:GetVisibility() return row.lit and 4 or 1 end
    end
    local list = widget("list")
    list.ScrollBarVisibility = 0
    function list:SetScrollBarVisibility(v) assert(self.alive) self.ScrollBarVisibility = v end
    rows.list = list
    function list:GetChildrenCount() return #rows end
    function list:GetChildAt(i) return rows[i + 1] end
    local panel = widget("panel")
    function panel:GetScrollBox() return list end
    local switch = widget("switch")
    function switch:GetActiveWidget() return panel end
    switch.index = 0
    function switch:GetActiveWidgetIndex() return self.index end
    menu = widget("menu")
    menu.IsInPlayerMenu = true
    menu.on, menu.switch = true, switch
    function menu:IsActivated() return self.on end
    menu.bIsSettingsLocked = false
    menu.PageSwitcher = {GetSwitcher = function() return switch end}
    for _, n in ipairs({"Header", "PageIcon", "PageTitle", "DetailsSwitcher", "Footer", "Version"}) do menu[n] = widget(n) end
    player = widget("player")
    player.SettingsMenu = menu
    player.IsPlayerMenuClosing, player.active = false, true
    function player:IsActivated() return self.active end
    player.player_render = widget("render")
    player.player_render.BoxBP = widget("box") player.player_render.BoxBP.bIsInventoryCameraActive = true
    function player.player_render.BoxBP:EnableInventoryCamera(on) self.bIsInventoryCameraActive = on if on ~= world.box then world.box = on world.blur = on and 0 or 10 end end
    player.modern_header, player.modern_footer = widget("top"), widget("bottom")
end
-- The world: two layers of one name, a camera in the box, a blur. As the probe has read them in the game.
local LAYER = "MenuStateHandler::UpdateMenuState"
world = {stack = {LAYER, LAYER}, box = true, blur = 0}
function FName(s) return s end
function ExecuteInGameThreadWithDelay(ms, f) timers[MakeActionHandle()] = {f = f, at = now + ms / 1000} end
local freeze = widget("freeze")
freeze.FreezeStack = {ForEach = function(_, f) for i, n in ipairs(world.stack) do f(i, {get = function() return {Name = {ToString = function() return n end}} end}) end end}
function freeze:UnFreeze(n) for i = #world.stack, 1, -1 do if world.stack[i] == n then table.remove(world.stack, i) return end end error("no such layer " .. n) end
function freeze:Freeze(n) world.stack[#world.stack + 1] = n end
layout = widget("layout")
local ui = widget("ui")
layout.Blur = widget("blur")
layout.WBP_BackgroundWidget = widget("background")
local dark = 0
layout.WBP_BackgroundWidget.WidgetTree = {RootWidget = {IsValid = function() return true end, SetColorAndOpacity = function(_, c) assert(c.R == 0) dark = c.A end}}
function layout.Blur:SetBlurStrength(v) world.blur = v end
function ui:GetPrimaryGameLayout() return layout end
local function stands() return #world.stack == 2 and world.box end
local function lives() return #world.stack == 0 and not world.box and world.blur == 0 end
function FindFirstOf(c)
    if c == "VFreezeInMenuSubsystem" then return freeze elseif c == "VAltarUISubsystem" then return ui end
    error(c)
end
function FindAllOf(c)
    assert(c == "WBP_ModernMenu_Player_C", c)
    local old = widget("the window of the last visit") -- still in memory, its box is gone
    old.SettingsMenu, old.player_render, old.modern_header, old.modern_footer = widget("old settings"), widget("old render"), widget("old top"), widget("old bottom")
    return {old, player}
end

local View = assert(loadfile(assert(arg[1])))()
View.log = function(s) error(s) end
-- The light goes to the row the player works in, as in the game: first OnFocus, then the change.
local step = View.step
local function light(row) for _, r in ipairs(rows) do r.lit = r == row end View.focus(row) end
View.step = function(row) light(row) step(row) end
local passed = 0
local function check(case, ok) assert(ok, case) passed = passed + 1 end
local function hidden(row)
    for i, r in ipairs(rows) do
        if i ~= row and r.opacity ~= 0 then return false end
    end
    if not menu.bIsSettingsLocked or rows.list.ScrollBarVisibility ~= 2 then return false end
    for i, r in ipairs(rows) do if r.see ~= (i == row and 4 or 3) then return false end end
    if layout.Blur.opacity ~= 0 or layout.WBP_BackgroundWidget.opacity ~= 0 then return false end
    return rows[row].opacity == (row == 4 and 0.5 or 1) and player.modern_header.opacity == 0 and player.modern_footer.opacity == 0 and menu.DetailsSwitcher.opacity == 0
end
local function shown()
    for i, r in ipairs(rows) do if r.opacity ~= (i == 4 and 0.5 or 1) then return false end end
    if menu.bIsSettingsLocked or rows.list.ScrollBarVisibility ~= 0 then return false end
    for _, r in ipairs(rows) do if r.see ~= 4 then return false end end
    return player.modern_header.opacity == 1 and player.modern_footer.opacity == 1 and menu.DetailsSwitcher.opacity == 1 and menu.Header.opacity == 1
end

page()
View.grab(rows[1].Slider) check("nothing happens before the page is open", idle() and shown())
View.page(menu, 0) check("another page opens no view", not View.active())
check("the world stands before", stands())
View.look(menu) check("the page of the last visit is not on the screen, no view", not View.active() and stands())
menu.switch.index, world.stack = 3, {} View.look(menu) check("the window comes up with graphics, the world is not frozen yet", View.active())
pass(0.2) world.stack, world.box = {LAYER}, true player.player_render.BoxBP.bIsInventoryCameraActive = true pass(0.15)
check("the first layer and the camera come later, the world lives", lives())
world.stack = {LAYER} pass(0.15) check("the second layer comes by itself, the world lives", lives())
pass(1.5) check("the window has settled, nothing runs", idle() and lives())
View.page(menu, 0) check("and stands again", stands()) menu.switch.index = 0
View.page(menu, 1) check("the page of the game opens none", not View.active() and stands())
View.page(menu, 3) check("the page of graphics opens it", View.active() and shown() and lives())
pass(1.7) check("and settles", idle() and lives())
check("the world is a little darker behind the menu", dark == 0.3)
check("the plates are thinner over the world", rows[1].plate.opacity == 0.72 and rows[4].plate.opacity == 0.72)

View.grab(rows[2].Slider) pass(0.15)
check("V1 half way", rows[1].opacity > 0.4 and rows[1].opacity < 0.6 and rows[2].opacity == 1)
pass(0.2) check("V1 only the row in use stays", hidden(2)) check("V1 at rest no loop", idle())
pass(10) check("V1 held for long", hidden(2))
View.release() pass(0.35) check("V2 back", shown() and idle())

View.step(rows[1]) pass(0.35) check("V3 away after a step", hidden(1))
pass(2.5) check("V3 still away before the three seconds", hidden(1))
pass(0.6) check("V3 back after them", shown() and idle())

View.step(rows[1]) pass(2) View.step(rows[1]) pass(2.9) check("V4 the second step starts the time anew", hidden(1))
pass(0.6) check("V4 back", shown() and idle())

View.step(rows[1]) pass(1) View.step(rows[4]) pass(0.35) check("V9 a step on another row changes the row that stays", hidden(4))
pass(4) check("V9 back, the pale row is pale again", shown() and idle())

View.step(rows[1]) pass(0.5) step(rows[2]) step(rows[3]) pass(0.1) check("V9 a preset changes other rows, they are not in use", hidden(1))
pass(4) step(rows[2]) pass(0.5) check("a change nobody made by hand", shown() and idle())
View.step(rows[1]) pass(0.5) light(rows[2]) pass(0.35) check("V6 another row gets the light", shown() and idle())
View.grab(rows[1].Slider) pass(0.5) light(rows[2]) pass(0.35) check("V1 the light elsewhere while held changes nothing", hidden(1))
View.release() pass(0.5)

View.step(rows[1]) pass(1) View.key() pass(0.35) check("V6 Escape, back at once", shown() and idle())
pass(4) check("V6 and nothing comes later", shown() and idle())

View.grab(rows[3].Slider) pass(0.1) View.step(rows[3]) pass(5) check("V1 a new number while held does not start the time", hidden(3) and idle())
View.key() check("V6 Escape while the button is down changes nothing", hidden(3))
View.release() pass(0.1) View.close() check("V8 closed in the middle of a fade", shown() and idle() and not View.active())

View.page(menu, 3) pass(1.7) View.key() check("a key at rest does nothing", shown() and idle())
menu.Header.see = 1 View.step(rows[2]) pass(0.5) check("a collapsed part stays collapsed", menu.Header.see == 1) pass(4) check("and is still collapsed", menu.Header.see == 1)
menu.Header.see = 4 rows[3].opacity = 0.5 View.step(rows[2]) pass(4) check("a row the game has made pale since stays pale", rows[3].opacity == 0.5)
rows[3].opacity = 1
do -- the game has built a row anew
    local fresh = widget("row3 anew") fresh.Slider, fresh.FocusBackground, fresh.lit = widget("s"), rows[3].FocusBackground, false
    rows[3].alive = false rows[3] = fresh
    function fresh.FocusBackground:GetVisibility() return fresh.lit and 4 or 1 end
    View.step(rows[3]) pass(0.5) check("a row built anew is known", hidden(3)) pass(4)
end
View.step(rows[2]) pass(0.1)
for _, w in ipairs(rows) do w.alive = false end menu.alive = false
pass(1.3) check("V12 the window is gone in the middle of a fade", idle() and not View.active())
world.stack, world.box, world.blur = {LAYER, LAYER}, true, 0 -- the game opens the window anew

page() View.page(menu, 3) View.step(rows[2]) pass(0.5) View.page(menu, 0) check("the shade is gone with the view", dark == 0 and layout.Blur.opacity == 1 and layout.WBP_BackgroundWidget.opacity == 1)
check("the plates are the ones of the game again", rows[1].plate.opacity == 1 and rows[4].plate.opacity == 1)
check("V6 another page of the settings", shown() and idle() and not View.active() and stands())
View.page(menu, 3) check("and back to graphics", lives())
player.IsPlayerMenuClosing = true View.close() check("the window closes, nothing is frozen", #world.stack == 0 and not world.box and world.blur == 0)
pass(1.1) check("afterwards the blur is the one of the game", world.blur == 10 and idle())
world.stack, world.box, world.blur, player.IsPlayerMenuClosing = {LAYER, LAYER}, true, 0, false -- the game opens the window anew
menu.IsInPlayerMenu = false View.page(menu, 3) check("the title screen has no view", not View.active() and stands())
menu.IsInPlayerMenu = true View.page(menu, 3) calls = 0 pass(60) check("cost at rest", calls == 0 and idle())
View.step(rows[1]) pass(4) print("opacity calls of one step, away and back: " .. calls)
print("ok " .. passed)
