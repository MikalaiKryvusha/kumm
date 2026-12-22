local function valid(object)
    return object and object:IsValid()
end

local function controller()
    -- Fixed Vanilla has no shared UEHelpers module. Resolve the current controller on demand.
    for _, pc in ipairs(FindAllOf("PlayerController") or {}) do
        if valid(pc) and pc:IsLocalPlayerController() then return pc end
    end
    error("No local player controller")
end

-- 2026-12-11 23:53 the game crashed (write of 0x0 in the game exe) when «player.additem» arrived 10-15 s after «coc BrumaExterior», while
-- the new area was still loading; the same command in a loaded world (23:58, the prison) passed. A travel command therefore marks the moment
-- in a global (actions.lua is reloaded per request, main.lua's globals persist), and every other command is refused until the world has
-- settled for TRAVEL_SETTLE_S seconds; the reply says so, and the caller retries. Six answers: trigger - a request; inputs - the last travel
-- moment; N - one comparison; nothing static; budget - microseconds; measurement - the reply text. [NOT-TESTED]
local TRAVEL_SETTLE_S = 45
local function consoleContext(travel)
    if not travel and KompLastTravel then
        local remaining = TRAVEL_SETTLE_S - (os.time() - KompLastTravel)
        if remaining > 0 then return nil, ("World is still loading after travel: retry in %d s"):format(remaining) end
    end
    local ok, pc = pcall(controller)
    if not ok or not valid(pc.Player) then return nil, "No local player context" end
    local system = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
    if not valid(system) then return nil, "Console unavailable" end
    return {pc = pc, system = system}
end

local function engineCommand(line, travel, context)
    local ctx = context or assert(consoleContext(travel))
    if travel then KompLastTravel = os.time() end
    ctx.system:ExecuteConsoleCommand(ctx.pc.Player, line, ctx.pc, true)
end

local actions = {}

-- A missing optional overlay says nothing about the native menu. Keep the two
-- observations independent even while a widget is being destroyed.
local function visibility(class, read)
    local ok, value = pcall(function()
        local object = FindFirstOf(class)
        if valid(object) then return read(object) end
    end)
    if ok and type(value) == "boolean" then return tostring(value) end
    return "unknown"
end

actions.menustate = function()
    local visible = visibility("WBP_MQK_C", function(w) return w:IsVisible() end)
    local ui = visibility("VAltarUISubsystem", function(s) return s:IsMenuVisible() end)
    return "visible=" .. visible .. " ui=" .. ui
end

-- Older developer installs include additional quick-key inspection actions.
local needsSlots = {slots=true, mqkstate=true, mqkprops=true, mqkicons=true, mqkimg=true, ibrush=true}
-- The chunk is evaluated once per request. Never retain a controller across requests.
local preparedConsole
actions._check = function(action, line)
    if needsSlots[action] and not valid(FindFirstOf("WBP_MQK_C")) then
        return "Quick keys widget unavailable"
    end
    if action ~= "kcscmd" then return end
    if not line:find("%S") or line:find("[%c|;]") then return "Expected one console command" end
    local reason
    preparedConsole, reason = consoleContext(false)
    return reason
end

actions.kcscmd = function(line)
    assert(preparedConsole, "Console preflight required")
    local verb = line:match("^%s*(%S+)"):lower()
    local travel = verb == "coc" or verb == "cow" or verb == "player.moveto"
        or verb == "player.positionworld" or verb == "player.positioncell"
    engineCommand(line, travel, preparedConsole)
    return "submitted"
end

actions.paths = function()
    local system = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
    local paths = StaticFindObject("/Script/Engine.Default__BlueprintPathsLibrary")
    local result = {}
    for _, query in ipairs({ {system, "GetCommandLine"}, {system, "GetProjectSavedDirectory"},
                              {paths, "ProjectSavedDir"}, {paths, "ProjectUserDir"} }) do
        local ok, value = pcall(function() return query[1][query[2]](query[1]):ToString() end)
        if ok then result[#result + 1] = query[2] .. "=" .. value end
    end
    return table.concat(result, "\n")
end

actions.continue = function()
    -- 2026-12-20 12:52:20: Nikolai had already loaded his save and was playing; this action pressed «Продолжить» of the main-menu view model, which
    -- still exists in the world, and the game crashed (null read; KUMM EXP-0707). Refuse while the hero is in the world. If the main menu itself
    -- turns out to carry the hero pawn, the refusal only blocks the call — the safe side. [NOT-TESTED]
    local pawn = controller():K2_GetPawn()
    assert(not (valid(pawn) and pawn:GetClass():GetFName():ToString():find("OblivionPlayerCharacter", 1, true)),
        "The hero is already in the world: «Продолжить» is a main-menu action")
    local menu = FindFirstOf("VMainMenuViewModel")
    assert(valid(menu), "Main menu unavailable")
    menu:RegisterSendClickedContinue()
    return menu:GetFullName()
end

actions.status = function()
    local pc = controller()
    local pawn = pc:K2_GetPawn()
    if not valid(pawn) then return "No player pawn" end
    local pos = pawn:K2_GetActorLocation()
    return ("%s (%.0f, %.0f, %.0f)"):format(pawn:GetFullName(), pos.X, pos.Y, pos.Z)
end

actions.bruma = function() engineCommand("coc BrumaExterior", true) end
actions.bow = function() engineCommand("player.additem 00025231 1") end
actions.arrows = function() engineCommand("player.additem 00017829 20") end
actions.equipbow = function() engineCommand("player.equipitem 00025231") end
actions.equiparrows = function() engineCommand("player.equipitem 00017829") end
actions.quicksave = function()
    local pc = controller()
    pc:QuickSaveInput_Pressed()
    pc:QuickSaveInput_Released()
end

actions.lighting = function()
    local system = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
    local keys = {"r.SkylightIntensityMultiplier", "r.LightMaxDrawDistanceScale", "r.Shadow.MaxResolution"}
    local lines = {}
    for _, key in ipairs(keys) do
        lines[#lines + 1] = key .. "=" .. system:GetConsoleVariableFloatValue(key)
    end
    return table.concat(lines, " ")
end

local function weaponComponent(pc)
    local pawn = pc:K2_GetPawn()
    assert(valid(pawn), "No player pawn")
    local component = pawn:GetComponentByClass(StaticFindObject("/Script/Altar.VWeaponsPairingComponent"))
    assert(valid(component), "Player has no weapons component")
    return component
end

-- A write to the pairing flag alone leaves the hands empty (bug 178).
-- ReadyItem is a toggle. Request a transition once, then observe it separately.
-- [TESTED: 2026-12-15 · Full RU, lake, two held items, repeated inputs and stow · testcases/reports/komp040_chameleon79.md]
local function requestPose(want)
    local component = weaponComponent(controller())
    local actor = component:GetEquippedWeaponActor()
    if not valid(actor) and not want then return "request=skipped noActor=true frame=unchecked" end
    assert(valid(actor), "No equipped actor")
    local before = actor:GetAttachParentSocketName():ToString()
    local flag = component:IsWeaponDrawn()
    -- Known transitions observed on the two lake fixtures. A toggle during
    -- an inconsistent or intermediate state could reverse the desired pose.
    local form = component:GetEquippedWeaponForm()
    if type(form) ~= "number" and valid(form) then
        local name = form:GetFName():ToString()
        if name == "WeapIronBow" or name == "WeapIronLongsword" then
            local bow = name == "WeapIronBow"
            local held = bow and "Torch_Socket" or "Weapon_Socket"
            local stored = bow and "Bow_Socket" or "SideWeapon_Socket"
            assert(before == (flag and held or stored),
                "Unsettled pose: flag=" .. tostring(flag) .. " socket=" .. before .. " frame=unchecked")
        end
    end
    if flag == want then
        return "request=skipped flagAlreadyMatched=true socket=" .. before .. " frame=unchecked"
    end
    local input = FindFirstOf("EnhancedInputLocalPlayerSubsystem")
    local action = StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_ReadyItem.IA_Game_Combat_ReadyItem")
    assert(valid(input) and valid(action), "Missing ReadyItem input")
    input:InjectInputVectorForAction(action, {X=1,Y=0,Z=0}, {}, {})
    return "request=ReadyItem priorSocket=" .. before .. " frame=unchecked"
end

actions.draw = function() return requestPose(true) end
actions.stow = function() return requestPose(false) end

actions.gear = function()
    local pc = controller()
    local component = weaponComponent(pc)
    local weapon = component:GetEquippedWeaponForm()
    local quiver = component:GetEquippedQuiverForm()
    local function describe(value)
        if type(value) == "number" then return ("%08X"):format(value) end
        if valid(value) then return value:GetFullName() end
        return "none"
    end
    local actor = component:GetEquippedWeaponActor()
    local socket = valid(actor) and actor:GetAttachParentSocketName():ToString() or "none"
    -- Idle camera can move away even with POV=0. Keep the measurements
    -- separate, since a socket and a recent render do not prove visibility.
    local camera = pc.PlayerCameraManager
    local view = " camera=unknown"
    if valid(camera) then
        local pos = camera:GetCameraLocation()
        local rot = camera:GetCameraRotation()
        view = (" camera=%.2f,%.2f,%.2f yaw=%.2f pitch=%.2f fov=%.2f"):format(
            pos.X, pos.Y, pos.Z, rot.Yaw, rot.Pitch, camera:GetFOVAngle())
    end
    return "weapon=" .. describe(weapon) .. " quiver=" .. describe(quiver)
        .. " drawnFlag=" .. tostring(component:IsWeaponDrawn()) .. " socket=" .. socket
        .. " pov=" .. tostring(pc.POV) .. view .. " frame=unchecked"
end

local function displayed(widget, widgetClass, userWidgetClass)
    local node = widget
    for _ = 1, 80 do
        if not valid(node) or not node:IsA(widgetClass) or not node:IsVisible() then return false end
        local parent = node:GetParent()
        if not valid(parent) then
            if node:IsA(userWidgetClass) and node:IsInViewport() then return true end
            local tree = node:GetOuter()
            parent = valid(tree) and tree:GetOuter()
        end
        node = parent
    end
    return false
end

actions.widgets = function(selector)
    local rows = {}
    local widgetClass = StaticFindObject("/Script/UMG.Widget")
    local userClass = StaticFindObject("/Script/UMG.UserWidget")
    local textClass = StaticFindObject("/Script/UMG.TextBlock")
    local richClass = StaticFindObject("/Script/UMG.RichTextBlock")
    for _, widget in ipairs(FindAllOf("Widget") or {}) do
        if valid(widget) then
            local path = widget:GetFullName()
            local label = ""
            if widget:IsA(textClass) or widget:IsA(richClass) then
                label = widget:GetText():ToString():gsub("[\r\n\t]", " ")
            end
            if (path:lower():find(selector:lower(), 1, true) or label:find(selector, 1, true))
                and displayed(widget, widgetClass, userClass) then
                rows[#rows + 1] = path .. "\t" .. label
            end
        end
    end
    table.sort(rows)
    return table.concat(rows, "\n")
end

actions.confirmload = function()
    local ru = actions.widgets("Продолжить с последнего сохранения")
    local en = actions.widgets("Continue from your last save")
    assert(ru ~= "" or en ~= "", "Continue-save confirmation is absent")
    local message = FindFirstOf("VMessageMenuViewModel")
    assert(valid(message), "Message model unavailable")
    message:RegisterSendClickedButton(0)
    return message:GetFullName()
end

actions.methods = function(selector)
    assert(#selector >= 3, "Specify a method name fragment")
    local result = {}
    for _, fn in ipairs(FindAllOf("Function") or {}) do
        if valid(fn) then
            local path = fn:GetFullName()
            if path:lower():find(selector:lower(), 1, true) then
                result[#result + 1] = path
            end
        end
    end
    table.sort(result)
    return table.concat(result, "\n")
end

-- Match the visible text to its own button before invoking the UMG click.
local function clickMenu(ru, en)
    local widget = StaticFindObject("/Script/UMG.Widget")
    local user = StaticFindObject("/Script/UMG.UserWidget")
    local click = "BndEvt__WBP_MainMenu_Button_Wrapper_WBP_MainMenu_Button_K2Node_ComponentBoundEvent_0_CommonButtonBaseClicked__DelegateSignature"
    local row = actions.widgets(ru)
    if row == "" then row = actions.widgets(en) end
    for _, button in ipairs(FindAllOf("WBP_MainMenu_Button_Wrapper_C") or {}) do
        if valid(button) and displayed(button, widget, user) and button:GetRenderOpacity() > 0 then
            local path = button:GetFullName():match("^[^ ]+ (.+)$")
            if path and row:find(path .. ".", 1, true) then
                button[click](button, button.WBP_MainMenu_Button)
                return path
            end
        end
    end
    error("No visible menu button for " .. en)
end
actions.feedback = function() return clickMenu("Отзыв", "Feedback") end
actions.newgame = function() return clickMenu("Новая игра", "New") end
actions.mainsettings = function() return clickMenu("Настройки", "Settings") end

actions.skipintro = function()
    local m = FindFirstOf("WBP_LegacyMenu_Main_C")
    assert(valid(m) and m:IsVisible() and m.IsNewGameLocked
        and m.BinkMainIntroVideo:IsVisible() and not m.ButtonPanel:IsVisible(), "No opening movie")
    m:SkipIntroCutscene()
    return "SkipIntroCutscene"
end

actions.message = function(expected)
    local vm = FindFirstOf("VMessageMenuViewModel")
    assert(valid(vm), "No message dialog")
    local text = vm:GetMessage():ToString()
    if expected and expected ~= "" then
        assert(text:find(expected, 1, true) and actions.widgets(expected) ~= "", "Unexpected dialog")
        vm:RegisterSendClickedButton(0)
    end
    return text
end

local function requireScreen(name)
    local widget = StaticFindObject("/Script/UMG.Widget")
    local user = StaticFindObject("/Script/UMG.UserWidget")
    for _, screen in ipairs(FindAllOf(name) or {}) do
        if displayed(screen, widget, user) then return screen end
    end
    error("Inactive screen " .. name)
end

-- Only read the inventory when both layers are attached to the viewport.
-- Do not dereference the nested tab or a cached inventory widget.
local function inventory()
    requireScreen("WBP_ModernMenu_Player_C")
    requireScreen("WBP_OriginalMenu_InventoryMainPart_C")
    local model = FindFirstOf("VInventoryMenuViewModel")
    assert(valid(model), "No inventory model")
    return model
end

actions.inventory = function()
    local result = {}
    for _, item in ipairs(inventory():GetInventory()) do
        local row = item:get()
        result[#result+1] = ("%d:%d:%s"):format(row.InventoryIndex, row.bIsEquiped and 1 or 0, row.Name:ToString())
    end
    return table.concat(result, "|")
end

actions.wearring = function(name)
    local model = inventory()
    local target
    for _, item in ipairs(model:GetInventory()) do
        local row = item:get()
        if row.Type == 1 and valid(row.Icon) and row.Icon:GetFName():ToString() == "T_ring"
            and row.Name:ToString() == name then
            assert(not target, "Ambiguous ring")
            target = row.InventoryIndex
        end
    end
    assert(target and target >= 0, "Ring not found")
    model:RegisterSendClickOnItemHandler(target)
    return tostring(target)
end

-- Read only while the character menu is open. The legacy advancement
-- counters can be identical for all skills even after a successful cast.
actions.magicskills = function()
    requireScreen("WBP_ModernMenu_Player_C")
    local stats = FindFirstOf("VStatsMenuViewModel")
    local pawn = controller():K2_GetPawn()
    assert(valid(stats) and valid(pawn), "Open the character menu first")
    local values = pawn.ActorValuesPairingComponent
    local schools = {}
    for _, item in ipairs(stats:GetSkillItemProperties()) do
        local row = item:get()
        local id = row.SkillIndex
        if id >= 20 and id <= 25 then
            schools[id-19] = string.format("%d:%.7f:%d", id,
                row.UpdateableProperties.CurrentProgression, values:GetIntModifiedActorValue(id))
        end
    end
    for i=1,6 do assert(schools[i], "Incomplete skill list") end
    return table.concat(schools, "|")
end

actions.altar = function()
    requireScreen("WBP_ModernMenu_EnchantmentMenu_C")
    local menu = FindFirstOf("VEnchantmentMenuViewModel")
    local model = FindFirstOf("VSpellMakingEnchantingViewModel")
    assert(valid(menu) and valid(model), "Missing altar models")
    return string.format("gold=%s price=%s", tostring(menu:GetPlayerGold()), tostring(model:GetGoldCost()))
end

actions.altarselect = function(selector)
    actions.altar()
    local menu = FindFirstOf("VEnchantmentMenuViewModel")
    if selector == "item" then
        menu:RegisterSendClickOnItemButton()
    elseif selector == "gem" then
        menu:RegisterSendClickOnSoulGemButton()
    else
        error("Use item or gem")
    end
    return selector
end

-- A raw Lua string sent to the creation handler can corrupt a name in
-- the saved item. Use the same text field, validation and input as a player.
local function altarNameBox()
    actions.altar()
    local screen = FindFirstOf("WBP_ModernMenu_EnchantmentMenu_C")
    assert(valid(screen) and screen:IsVisible(), "No live altar")
    local box = screen.EnchantedItem_NameBox
    assert(valid(box) and box:IsVisible(), "Name field unavailable")
    return screen, box
end

actions.altarname = function(text)
    assert(#text > 0 and utf8.len(text) and not text:find("[%c]"), "Invalid name")
    local screen, box = altarNameBox()
    local value = FText(text)
    box:SetUserInputText(value)
    screen:BndEvt__WBP_ModernMenu_EnchantmentMenu_EnchantedItem_NameBox_K2Node_ComponentBoundEvent_14_OnValueCommittedDelegate__DelegateSignature(value)
    assert(box:GetTextValue():ToString() == text, "Name changed by the editor")
    return text
end

actions.altarcreate = function(expected)
    local _, box = altarNameBox()
    assert(#expected > 0 and box:GetTextValue():ToString() == expected, "Unexpected item name")
    assert(box.VAltarEditableTextViewModel:GetUserInputTextValidityCode() == 0, "Invalid item name")
    local state = actions.altar()
    local gold, price = state:match("gold=(%d+) price=(%d+)")
    assert(price and tonumber(price) > 0 and tonumber(gold) >= tonumber(price), "Check the quote")
    local input = FindFirstOf("EnhancedInputLocalPlayerSubsystem")
    local action = StaticFindObject("/Game/Dev/Input/UserInterface/InputActions/Specific/Enchantment/IA_Specific_EnchantmentMenu_Create.IA_Specific_EnchantmentMenu_Create")
    assert(valid(action) and valid(input), "No creation action")
    input:InjectInputVectorForAction(action, {X=1,Y=0,Z=0}, {}, {})
    return state
end

actions.titleclick = function()
    local menu = FindFirstOf("WBP_Modern_OnboardingMenu_C")
    assert(valid(menu) and not menu:IsOnboardingFinished(), "No onboarding page")
    local page = menu:GetCurrentPage()
    assert(valid(page) and page:IsVisible()
        and page:GetClass():GetFName():ToString() == "WBP_Modern_Onboarding_TitleScreen_C", "Not on title screen")
    local click = "BndEvt__WBP_Modern_Onboarding_TitleScreen_MouseClickCatcher_K2Node_ComponentBoundEvent_0_OnButtonClickedEvent__DelegateSignature"
    page[click](page)
    return "Title screen clicked"
end

-- Development only. Start with normal AI on a test save. Pair both toggles,
-- then check living targets for motion and damage on either side of a capture.
actions.freeze = function(mode)
    if mode == "on" or mode == "off" then
        local want = mode == "on"
        if want ~= (KompNoAI == true) then
            engineCommand("tcai")
            engineCommand("tai")
            KompNoAI = want
        end
        return want and "AI stop requested" or "AI restore requested"
    end
    assert(mode == "positions" and KompNoAI, "Expected on, off or positions while frozen")
    local rows = {}
    for _, actor in ipairs(FindAllOf("Character") or {}) do
        if valid(actor) and not actor.bHidden and not actor:IsPlayerControlled() then
            local p = actor:K2_GetActorLocation()
            rows[#rows+1] = ("%s %.3f %.3f %.3f"):format(actor:GetFName():ToString(),p.X,p.Y,p.Z)
        end
    end
    table.sort(rows)
    return table.concat(rows,"\n")
end

actions.quit = function()
    if KompNoAI then actions.freeze("off") end
    engineCommand("quit")
end

return actions
