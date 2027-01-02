-- The whole screen of the game as one JSON object, and one action on it. No knowledge of a quest or a person here.
-- arg: <ticket> <verb> <hex argument or -> <hex second argument or ->
-- read           nothing is touched
-- near <ref>     stand beside any actor of the loaded cell and look at it, aim <ref> only looks
-- use            press Activate on what the hero looks at, <ref> has to be it
-- say <text>     the reply with exactly this text
-- take <name>    one row of the opened container, put <name> one row of the hero in it, tab hero|container
-- press <text>   the button of a message, continue the quest popup, close the loot or the dialogue
-- Every action first reads the screen, refuses with a reason when it does not fit, and is sent once.
local ticket, verb, one, two = arg:match("^(%x+) (%a+) (%S+) (%S+)$")
assert(ticket and #ticket == 32, "selector")
local function text_of(s) return s == "-" and "" or (s:gsub("..", function(c) return string.char(tonumber(c, 16)) end)) end
one, two = text_of(one), text_of(two)

local function quote(s)
    return '"' .. s:gsub('[%c"\\]', function(c) return ("\\u%04x"):format(c:byte()) end) .. '"'
end
local function json(v)
    if type(v) == "string" then return quote(v) end
    if type(v) ~= "table" then return tostring(v) end
    local out = {}
    if v[1] ~= nil or next(v) == nil then
        for _, x in ipairs(v) do out[#out+1] = json(x) end
        return "[" .. table.concat(out, ",") .. "]"
    end
    for k, x in pairs(v) do out[#out+1] = quote(k) .. ":" .. json(x) end
    table.sort(out)
    return "{" .. table.concat(out, ",") .. "}"
end
local function reply(state, data)
    data.state = state
    return "screen\t" .. ticket .. "\t" .. json(data) .. "\tend"
end

local widget, user = StaticFindObject("/Script/UMG.Widget"), StaticFindObject("/Script/UMG.UserWidget")
local function shown(o) return valid(o) and displayed(o, widget, user) and o:GetRenderOpacity() > 0 end
local function each(class) return ipairs(FindAllOf(class) or {}) end
local function open(class)
    local found
    for _, w in each(class) do
        if valid(w) and w:IsVisible() and shown(w) then assert(not found, "two windows " .. class) found = w end
    end
    return found
end
local function single(class)
    local found
    for _, o in each(class) do if valid(o) then assert(not found, "two models " .. class) found = o end end
    return found
end
local function id(n) return ("%08X"):format(n & 0xFFFFFFFF) end

local pc = controller()
-- In the saddle the pawn of the player is the horse: it has no eyes, and its health is not his. The rider is asked then, one search of the scene for a question.
local hero, riding = pc:K2_GetPawn(), pc.IsHorseRiding and pc:IsHorseRiding() == true
if riding then hero = assert(single("BP_OblivionPlayerCharacter_C"), "a horse without its rider") end
local layout = pc.MyHUD:GetPrimaryGameLayout()
local values = hero.ActorValuesPairingComponent
local s = {hp=values:GetIntModifiedActorValue(8), enemies=#pc.HostileAIs, dead=hero:IsDead(), world=hero:GetWorld():GetFName():ToString()}
if riding then s.riding = true end
local at = hero:K2_GetActorLocation()
s.at = {math.floor(at.X), math.floor(at.Y), math.floor(at.Z)}

-- Which window is in front. The popup of a quest lies above the loot, so it is asked first.
local KIND = {{"quest","WBP_ModernMenu_QuestAdded_C"}, {"message","WBP_ModernMenu_Message_C"}, {"quantity","WBP_ModernMenu_Quantity_C"},
              {"loot","WBP_ModernMenu_Container_C"}, {"dialogue","WBP_ModernMenu_Dialog_C"}}
local root
for _, row in ipairs(KIND) do
    root = open(row[2])
    if root then s.window = row[1] break end
end
if not root then
    s.window = "world"
    for _, key in ipairs({"ModalStack","GameMenuStack","MenuStack","FadeWidgetStack","LoadingScreenStack"}) do
        local w = layout[key]:GetActiveWidget()
        if valid(w) then s.window = "other " .. w:GetClass():GetFName():ToString() break end
    end
end
s.free = s.window == "world" and not FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing() and not pc.bShowMouseCursor
    and not pc:IsMoveInputIgnored() and not pc:IsLookInputIgnored() and not s.dead

local player = open("WBP_ModernMenu_Player_C")
local pages = {"Inventory","Magic","Map","Journal"}
if player and not root and player:IsActivated() and not valid(layout.ModalStack:GetActiveWidget())
    and not valid(layout.LoadingScreenStack:GetActiveWidget()) and not valid(layout.FadeWidgetStack:GetActiveWidget()) then
    local active = layout.GameMenuStack:GetActiveWidget()
    if valid(active) and active:GetAddress() == player:GetAddress() then
        s.window, s.free = "hero", false
        s.page = pages[player:GetViewModelRef():GetCurrentPage()] or "other"
        s.menu = tostring(player:GetAddress())
    end
end

-- Limit traversal to a visible subtree. Nested user widgets own separate widget trees.
local panel = StaticFindObject("/Script/UMG.PanelWidget")
local textClass = StaticFindObject("/Script/UMG.TextBlock")
local richClass = StaticFindObject("/Script/UMG.RichTextBlock")
local function walk(w, visit, depth)
    if not valid(w) or not w:IsVisible() or w:GetRenderOpacity() <= 0 then return end
    assert(depth < 64, "widget depth")
    visit(w)
    if w:IsA(user) then
        local tree = w.WidgetTree
        if valid(tree) then walk(tree.RootWidget, visit, depth+1) end
    elseif w:IsA(panel) then
        for i=0,w:GetChildrenCount()-1 do walk(w:GetChildAt(i), visit, depth+1) end
    end
end
local function labels(w)
    local rows = {}
    walk(w, function(v)
        if v:IsA(textClass) or v:IsA(richClass) then
            local value = v:GetText():ToString():gsub("[\r\n\t]", " ")
            if value ~= "" then rows[#rows+1] = value end
        end
    end, 0)
    return rows
end
local function goods(list)
    local rows = {}
    assert(#list < 400, "too many rows")
    for _, e in ipairs(list) do
        local x = e:get()
        rows[#rows+1] = {i=x.InventoryIndex, name=x.Name:ToString(), n=x.Count, worn=x.bIsEquiped == true}
    end
    return rows
end

local model
if s.window == "dialogue" then
    model = assert(single("VDialogueMenuViewModel"), "no dialogue model")
    s.conversation = tostring(root:GetAddress()).."."..tostring(model:GetAddress())
    s.speaker, s.speaking = model.SpeakerName:ToString(), model.bSubtitleVisibility == true
    s.line, s.options = model.Subtitle:ToString():gsub("[\r\n\t]+", " "), {}
    s.line = tostring(s.line)
    model.Responses:ForEach(function(_, e) s.options[#s.options+1] = e:get().ResponseText:ToString() end)
elseif s.window == "loot" then
    model = assert(single("VContainerMenuViewModel"), "no container model")
    s.active, s.tab = root:IsActivated(), model:IsContainerTab() and "container" or "hero"
    s.box = tostring(root:GetAddress()).."."..tostring(model:GetAddress())
    s.expanded = shown(root.cont_give_maincontent) and shown(root.cont_take_maincontent)
    s.menu, s.inside, s.mine, s.labels = model:GetMenuType(), goods(model:GetContainerItems()), goods(model:GetInventory()), labels(root)
elseif root then
    s.labels = labels(root)
    if s.window == "quest" then s.overLoot = valid(open("WBP_ModernMenu_Container_C")) end
end

-- What the hero looks at, with the words of the game about it.
local seen
if s.window == "world" then
    seen = hero:GetLastHitObjectRefComponent()
    if valid(seen) and valid(seen.TESForm) then
        local activeInfo = open("WBP_ModernHud_Info_C")
        local rows = labels(activeInfo)
        table.sort(rows)
        local reticle = single("VHUDReticleViewModel")
        local red
        if valid(reticle) then red = reticle:GetIsStealing() end
        local vm = single("VHUDInfoViewModel")
        local door = vm and vm:GetTargetedDoorDestinationName():ToString() or ""
        local label = vm and vm:GetTargetedItemName():ToString() or ""
        local fresh = false
        for _, word in ipairs(rows) do
            if (label ~= "" and word == label) or (door ~= "" and word:sub(-#door) == door) then fresh = true end
        end
        s.focus = {ref=id(seen.FormIDInstance), base=id(seen.TESForm.m_formID), words=rows, steal=red == true,
                   known=type(red) == "boolean", door=door, label=label, fresh=fresh}
    end
end
if verb == "rays" then
    local lib = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
    s.rays = {lib:GetConsoleVariableFloatValue("r.Lumen.Reflections.Allow"),
              lib:GetConsoleVariableFloatValue("r.Lumen.HardwareRayTracing")}
    return reply("ok", s)
end
if verb == "read" then return reply("ok", s) end
local function no(why) s.why = why return reply("refused", s) end

-- Observe HUD and world map separately. Open and close are single, identity-bound actions.
if verb == "markers" then
    local owner = table.concat({pc:GetAddress(), hero:GetAddress(), hero:GetWorld():GetAddress()}, ".")
    s.owner = owner
    local menu = open("WBP_ModernMenu_Player_C")
    if one == "hud" or one == "open" then
        if not s.free or menu or s.world ~= "L_Tamriel" then return no("not in Tamriel") end
        if one == "open" then
            if two ~= owner then return no("changed hero") end
            local path = "/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_OpenMapMenu.IA_Game_Default_OpenMapMenu"
            local action = StaticFindObject(path)
            assert(valid(action), "map input")
            single("EnhancedInputLocalPlayerSubsystem"):InjectInputVectorForAction(action,{X=1,Y=0,Z=0},{},{})
            return reply("sent", s)
        end
        local vm = assert(single("VHUDMainViewModel"), "missing HUD model")
        s.compass = {}
        vm.CompassIconMarkers:ForEach(function(_, e)
            local r = e:get()
            if not r.bIsThePlayerMarker and not r.bIsAQuestTarget then
                s.compass[#s.compass+1] = {r.Type, r.LocalisedName:ToString(), r.Distance}
            end
        end)
        return reply("ok", s)
    end
    if root or valid(layout.ModalStack:GetActiveWidget()) then return no("intervening menu") end
    if one == "map" and two == owner and (not menu or not menu:IsActivated())
        and (s.window == "world" or s.window == "other WBP_ModernMenu_Player_C") then return reply("ok", s) end
    if not menu or not menu:IsActivated() or menu:GetViewModelRef():GetCurrentPage() ~= 3 then return no("wrong tab") end
    local vm = assert(single("VMapMenuViewModel"), "map model")
    if vm:GetCurrentPage() ~= 1 then return no("not world map") end
    local page = vm:GetWorldMapMenuViewModel()
    s.menu = owner .. "." .. menu:GetAddress() .. "." .. page:GetAddress()
    if one == "close" and two == s.menu then
        menu:GetViewModelRef():RegisterCloseMenuHandler()
        return reply("sent", s)
    end
    if one ~= "map" or two ~= owner then return no("map changed") end
    local map = menu.MapQuestMenu.WorldMapPage.MapWidget
    if not shown(map) then return reply("ok", s) end
    s.zoom = map:GetCurrentZoomValue()
    s.map = {}
    page.MapIcons:ForEach(function(_, e)
        local r = e:get()
        s.map[#s.map+1] = {r.Type, r.Name:ToString(), r.position.X, r.position.Y}
    end)
    return reply("ok", s)
end
if verb == "menu" then
    if not s.free or player then return no("hero menu already open or controls unavailable") end
    local actionsByPage = {Inventory="Inventory", Magic="Magic", Map="Map", Journal="Journal"}
    local page = assert(actionsByPage[one], "unknown page")
    local function input(name)
        local token = "IA_Game_Default_Open"..name.."Menu"
        return StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/"..token.."."..token)
    end
    local action = input(page)
    if page == "Journal" and not valid(action) then action = input("Quest") end
    if not valid(action) then return no("missing input for "..page) end
    single("EnhancedInputLocalPlayerSubsystem"):InjectInputVectorForAction(action,{X=1,Y=0,Z=0},{},{})
    return reply("sent", s)
end
if verb == "back" or verb == "delete" or verb == "pick" or verb == "picked" or verb == "filter" then
    if s.window ~= "hero" or s.menu ~= two then return no("changed hero menu") end
    if verb == "back" then
        if one ~= s.page then return no("changed page") end
        player:GetViewModelRef():RegisterCloseMenuHandler()
        return reply("sent", s)
    end
    local list
    if s.page == "Inventory" then
        local pane = open("WBP_ModernMenu_ContainerInventory_MainContent_C")
        if valid(pane) then list = pane.inv_cont_listview end
    elseif s.page == "Magic" then
        local pane = open("WBP_ModernMenu_MagicMenu_C")
        if valid(pane) then list = pane.Magic_Spell_List end
    end
    if not shown(list) or not shown(list.ListView) then return no("no active item list") end
    if verb == "filter" then
        if s.page == "Magic" then
            local magic = open("WBP_ModernMenu_MagicMenu_C")
            magic["BndEvt__WBP_ModernMenu_MagicMenu_MagicTabs_K2Node_ComponentBoundEvent_13_OnAllTabClicked__DelegateSignature"](magic)
        else
            open("WBP_OriginalMenu_Inventory_C"):ChangeTab(true)
        end
        return reply("sent", s)
    end
    local count = list:GetSize()
    assert(count >= 0 and count < 400, "incomplete list")
    local pos, item
    for i=0,count-1 do
        local obj = list:GetItemAt(i)
        if obj:GetProperties().Name:ToString() == one then
            if pos then return no("ambiguous row") end
            pos, item = i, obj
        end
    end
    if pos == nil then return reply("ok", s) end
    s.index, s.item, s.row = pos, tostring(item:GetAddress()), one
    if verb == "pick" then
        list:NavigateToIndex(pos)
        return reply("sent", s)
    end
    local selected = list.ListView:BP_GetSelectedItem()
    s.selected = list:GetCurrentElementIndex() == pos and valid(selected) and selected:GetAddress() == item:GetAddress()
    if verb == "delete" then
        local m = open("WBP_ModernMenu_MagicMenu_C")
        if s.page ~= "Magic" or not s.selected or not valid(m) or not valid(m.CurrentHoveredItem)
            or m.CurrentHoveredItem:GetAddress() ~= item:GetAddress() or m.IsQuickWheelOpen ~= false then
            return no("not the selected spell")
        end
        local footer = open("WBP_Modern_Menu_Player_Footer_C")
        local box = footer and footer.BA_Box
        if not shown(box) then return no("no footer") end
        local button
        for i=0,box:GetChildrenCount()-1 do
            local w=box:GetChildAt(i)
            local key = shown(w) and shown(w.Text_ActionName) and ({Delete="Shift + LMB", ["Удалить"]="Shift + ЛКМ"})[w.Text_ActionName:GetText():ToString()]
            if key
                and shown(w.KeyboardOverlay) and shown(w.InputKey) and shown(w.InputKey.text_block)
                and w.InputKey.text_block:GetText():ToString()==key and valid(w.InputActionWidget) then
                local action=w.InputActionWidget.EnhancedInputAction
                if valid(action) and not action:GetFName():ToString():lower():find("saveload",1,true) then
                    if button then return no("duplicate Delete") end
                    button=w
                end
            end
        end
        if not button then return no("missing Delete shortcut") end
        button:BP_OnClicked()
        return reply("sent", s)
    end
    return reply("ok", s)
end

if verb == "who" then
    s.people = {}
    for _, a in each("VPairedPawn") do
        local v = valid(a) and a.ActorValuesPairingComponent
        local ref = valid(v) and v.ObjectRefComponent
        if valid(ref) and valid(ref.TESForm) and a:GetAddress() ~= hero:GetAddress() then
            local p = a:K2_GetActorLocation()
            s.people[#s.people+1] = {ref=id(ref.FormIDInstance), base=id(ref.TESForm.m_formID), class=a:GetClass():GetFName():ToString(),
                hp=v:GetIntModifiedActorValue(8), dead=a:IsDead(), hidden=a.bHidden == true,
                away=math.floor(math.sqrt((p.X-at.X)^2+(p.Y-at.Y)^2+(p.Z-at.Z)^2))}
        end
    end
    return reply("ok", s)
end

if verb == "near" or verb == "aim" then
    if not s.free then return no("the hero is not free") end
    local target
    for _, o in each("VTESObjectRefComponent") do
        -- A load into the same world leaves hidden twins of a thing behind, bug 335. The player sees one, so that one is meant, and two visible ones are a fault.
        local a = valid(o) and id(o.FormIDInstance) == one and o:GetOwner()
        if valid(a) and not a.bHidden then if target then return no("two such objects") end target = a end
    end
    if not valid(target) then return no("no such object here") end
    local c, e = {}, {}
    target:GetActorBounds(true, c, e, false)
    if e.X + e.Y + e.Z <= 0 then target:GetActorBounds(false, c, e, false) end
    local half = math.min(math.max(e.X, e.Y), 200)
    local sys, colour = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"), {R=0,G=0,B=0,A=0}
    local function trace(from, to)
        local hit = {}
        return sys:LineTraceSingle(hero, from, to, 0, false, {}, 0, hit, true, colour, colour, 0.0) == true and hit or nil
    end
    local function look()
        local eye = pc.PlayerCameraManager:GetCameraLocation()
        local x, y, z = c.X-eye.X, c.Y-eye.Y, c.Z-eye.Z
        pc:SetControlRotation({Pitch=math.deg(math.atan(z, math.sqrt(x*x+y*y))), Yaw=math.deg(math.atan(y, x)), Roll=0})
        return math.sqrt(x*x+y*y+z*z)
    end
    if verb == "aim" then s.range = math.floor(look()) return reply("ok", s) end
    local r, h = hero.CapsuleComponent:GetScaledCapsuleRadius(), hero.CapsuleComponent:GetScaledCapsuleHalfHeight()
    local function floor(x, y)
        -- From 150 cm above the foot of the thing. From higher up the roof over a door was taken for its floor, d20ru61a op144.
        local hit = trace({X=x,Y=y,Z=c.Z-e.Z+150}, {X=x,Y=y,Z=c.Z-e.Z-150})
        return hit and hit.ImpactNormal.Z >= 0.8 and hit.ImpactPoint.Z
    end
    local heading, tried = math.atan(at.Y-c.Y, at.X-c.X), 0
    for _, away in ipairs({half+100, half+145, half+200}) do
        for _, turn in ipairs({0,45,-45,90,-90,135,-135,180}) do
            local yaw = heading + math.rad(turn)
            local x, y = c.X+away*math.cos(yaw), c.Y+away*math.sin(yaw)
            local z = floor(x, y)
            for _, d in ipairs(z and {{r,0},{-r,0},{0,r},{0,-r}} or {}) do
                local side = floor(x+d[1], y+d[2])
                if not side or math.abs(side-z) > 15 then z = nil break end
            end
            if z then
                local eye = {X=x,Y=y,Z=z+2*h-15}
                local wall = trace(eye, c)
                if not wall or wall.Distance >= math.sqrt(away^2+(eye.Z-c.Z)^2)-half-60 then
                    tried = tried + 1
                    if hero:K2_TeleportTo({X=x,Y=y,Z=z+h+3}, hero:K2_GetActorRotation()) == true then
                        s.away, s.turn = math.floor(away), turn
                        look()
                        return reply("ok", s)
                    end
                end
            end
        end
    end
    return no("no place to stand, tried " .. tried)
end

if verb == "use" then
    if not s.free then return no("the hero is not free") end
    if not s.focus or s.focus.ref ~= one then return no("the hero looks at something else") end
    if not s.focus.fresh then return no("stale HUD") end
    if not s.focus.known then return no("the colour of the caption is unknown") end
    if s.focus.steal then return no("steal") end
    if two == "" or table.concat(s.focus.words, "\t") ~= two then return no("prompt changed") end
    local ia = StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Actions/IA_Game_Actions_Activate.IA_Game_Actions_Activate")
    assert(valid(ia), "no action")
    single("EnhancedInputLocalPlayerSubsystem"):InjectInputVectorForAction(ia, {X=1,Y=0,Z=0}, {}, {})
    return reply("sent", s)
end
if verb == "say" then
    if s.speaker ~= two or s.window ~= "dialogue" or s.speaking then return no("no reply is asked for") end
    local index
    for i, words in ipairs(s.options) do
        if words == one then if index then return no("two such replies") end index = i-1 end
    end
    if not index then return no("no such reply") end
    model:RegisterSendClickedResponse(index)
    return reply("sent", s)
end
if verb == "expand" or verb == "tab" then
    -- d1234desk2 op040/046. Search exposes both lists, only then can one take focus.
    if s.window ~= "loot" or not s.active or s.box ~= two then return no("changed container") end
    if one ~= "hero" and one ~= "container" then return no("unknown side") end
    if s.tab == one then return reply("ok", s) end
    if verb == "expand" and s.expanded then return reply("ok", s) end
    if verb == "tab" and not s.expanded then return no("missing transfer panel") end
    local suffix = verb == "expand" and "Search" or one == "hero" and "FocusInventory" or "FocusContainer"
    local name = "IA_UI_Specific_ContainerMenu_"..suffix
    local ia = StaticFindObject("/Game/Dev/Input/UserInterface/InputActions/Specific/ContainerMenu/"..name.."."..name)
    if not valid(ia) then return no("no "..suffix) end
    single("EnhancedInputLocalPlayerSubsystem"):InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
    return reply("sent", s)
end
if verb == "take" or verb == "put" then
    if s.window ~= "loot" or not s.active or s.box ~= two then return no("no open container") end
    if s.tab ~= (verb == "take" and "container" or "hero") then return no("the other side is open") end
    local row
    for _, x in ipairs(verb == "take" and s.inside or s.mine) do
        if x.name == one and not x.worn then if row then return no("two such rows") end row = x end
    end
    if not row then return no("no such thing") end
    model:RegisterSendClickOnItemHandler(row.i)
    s.moved = row.n
    return reply("sent", s)
end
if verb == "cancel" then
    -- The mod replaces the visible message but leaves a ticket in GetMessage.
    if s.window ~= "message" or two ~= "No" or not one:match("^Delete the spell “.+”%?$") then
        return no("not a cancel request")
    end
    local vm = single("VMessageMenuViewModel")
    local count, cancel, options = 0, 0, {}
    for _, label in ipairs(s.labels) do
        local words = label:match("^%s*(.-)%s*$")
        if words == one then count=count+1 end
        if words == two then cancel=cancel+1 end
    end
    vm.ButtonsText:ForEach(function(_, e)
        local x=e:get()
        options[#options+1] = type(x)=="string" and x or x:ToString()
    end)
    if count ~= 1 or cancel ~= 1 or #options ~= 2 or options[1] ~= "No" or options[2] ~= "Yes" then
        return no("cancel not bound")
    end
    vm:RegisterSendClickedButton(0)
    return reply("sent", s)
end
if verb == "press" then
    if s.window ~= "message" then return no("no message") end
    local vm = single("VMessageMenuViewModel")
    if not valid(vm) then return no("no message model") end
    local function trim(x) return (type(x) == "string" and x or x:ToString()):match("^%s*(.-)%s*$") end
    if two ~= "" and trim(vm:GetMessage()) ~= two then return no("message changed") end
    local options = {}
    vm.ButtonsText:ForEach(function(_, e) options[#options+1] = trim(e:get()) end)
    if one == "" and #options ~= 1 then return no("name a unique button") end
    local index
    for i,name in ipairs(options) do
        if name == one or one == "" then
            if index then return no("duplicate button") end
            local visible = 0
            for _, word in ipairs(s.labels) do if trim(word) == name then visible = visible+1 end end
            if visible ~= 1 then return no("button not unique on screen") end
            index = i-1
        end
    end
    if not index then return no("no such button") end
    vm:RegisterSendClickedButton(index)
    return reply("sent", s)
end
if verb == "continue" then
    if s.window ~= "quest" then return no("no quest popup") end
    local fits = false
    for _, words in ipairs(s.labels) do fits = fits or words == one end
    if not fits then return no("another quest") end
    root["BndEvt__WBP_ModernMenu_QuestAdded_qadd_button_quit_K2Node_ComponentBoundEvent_2_CommonButtonBaseClicked__DelegateSignature"](root, root.qadd_button_quit)
    return reply("sent", s)
end
if verb == "close" then
    if s.window == "loot" then model:RegisterSendButtonExitHandler()
    elseif s.window == "dialogue" then model:RegisterSendClickedCloseIcon()
    else return no("nothing to close") end
    return reply("sent", s)
end
return no("unknown verb")
