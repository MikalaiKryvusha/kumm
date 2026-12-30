-- Inject a Camera body at the real actions.lua insertion point. No transport or game.
local remote, selector, fault = ...
local function obj(n, name)
    local o = {id=n, name=name}
    function o:IsValid() return true end
    function o:GetAddress() return self.id end
    function o:GetFullName() return self.name end
    return o
end

local world, pc, hero, camera = obj(1), obj(2), obj(3), obj(4)
local clock, play, sys, model = obj(5), obj(6), obj(7), obj(8)
local other = obj(9, "Neighbor /Game/Other")
local function no() return false end
function pc:IsLocalPlayerController() return true end
function pc:IsMoveInputIgnored() return fault == "ignored" end
pc.IsLookInputIgnored = no
function pc:K2_GetPawn() return hero end
pc.PlayerCameraManager = camera
function hero:GetWorld() return world end
hero.IsDead = no
hero.ActorValuesPairingComponent = {ObjectRefComponent={FormIDInstance=fault == "pawn" and 15 or 20}}
function clock:IsFreezing() return fault == "frozen" end
play.IsGamePaused = no
local classes = {PlayerController={pc}, VHUDInfoViewModel={model}, TextBlock={}, RichTextBlock={}}
local objects = {
    ["/Script/Engine.Default__GameplayStatics"]=play,
    ["/Script/Engine.Default__KismetSystemLibrary"]=sys,
    ["/Script/UMG.Widget"]="Widget", ["/Script/UMG.UserWidget"]="UserWidget"
}
function FindFirstOf(k) assert(k == "VFreezeInMenuSubsystem") return clock end
function FindAllOf(k) return assert(classes[k], k) end
function StaticFindObject(k) return assert(objects[k], k) end

local function widget(id, name, text, parent)
    local o = obj(id, name)
    function o:IsVisible() return not self.hidden end
    function o:GetRenderOpacity() return self.opacity or 1 end
    function o:GetIsEnabled() return not self.disabled end
    function o:GetParent() return parent end
    function o:IsA(k) return k == "Widget" or k == "UserWidget" end
    function o:IsInViewport() return parent == nil end
    function o:GetText() return {ToString=function() return text end} end
    return o
end

local traces, clicks = 0, 0
local mode = io.read("l")
if mode == "target" then
    local expected, current, hit = io.read("l", "l", "l")
    local function container(n, line)
        local id, mounted, name, label, rows = line:match("^focus (%x+) (%x+) (.-) TESObjectCONT .- label (.-) (E | .+)$")
        local r, actor = obj(n), obj(n+1, name)
        r.FormIDInstance = tonumber(id, 16)
        r.TESForm = {m_formID=tonumber(mounted, 16)}
        function r:GetOwner() return actor end
        function actor:GetWorld() return world end
        actor.bHidden = fault == "hidden"
        function actor:GetActorEnableCollision() return fault ~= "collision" end
        return r, label, rows
    end
    local target = container(10, expected)
    local focus, label, rows = container(20, current)
    if expected == current then focus = target end
    classes.VTESObjectRefComponent = {target}
    if fault == "duplicate" then classes.VTESObjectRefComponent[2] = container(30, expected) end
    if fault == "unloaded" then classes.VTESObjectRefComponent = {} end
    if fault == "models" then classes.VHUDInfoViewModel[2] = obj(30) end
    local reticle, checks = obj(37), 0
    classes.VHUDReticleViewModel = fault == "unknown" and {} or {reticle}
    if fault == "noClass" then classes.VHUDReticleViewModel = nil end
    if fault == "reticles" then classes.VHUDReticleViewModel[2] = obj(38) end
    function reticle:GetIsStealing()
        checks = checks + 1
        if fault == "noGetter" then error("unavailable") end
        return fault ~= "neutral" and not (fault == "warningDrift" and checks > 1)
    end
    local reads = 0
    function hero:GetLastHitObjectRefComponent()
        reads = reads + 1
        if fault == "absent" or (fault == "drift" and reads > 1) then return nil end
        return focus
    end
    function hero:K2_GetActorLocation() return {X=3030.2,Y=-3782.5,Z=8356.9} end
    function camera:GetCameraLocation() return {X=3029.97,Y=-3777.00,Z=8432.51} end
    function camera:GetCameraRotation() return {Pitch=-27.05,Yaw=175.54} end
    function model:GetTargetedItemName()
        return {ToString=function() return label .. (fault == "stale" and "!" or "") end}
    end
    if selector:find(" chapel47 ", 1, true) then
        model.GetTargetedDoorDestinationName = model.GetTargetedItemName
        pc.HostileAIs, pc.bShowMouseCursor = {}, false
        pc.MyHUD = obj(100)
        local sub = obj(101)
        local layout = widget(102, "Layout /Example")
        local hud = widget(103, "WBP_ModernHud_PrimaryLayout_C /Example.HUD", nil, layout)
        function sub:GetPrimaryGameLayout() return layout end
        pc.MyHUD.GetPrimaryGameLayout = sub.GetPrimaryGameLayout
        sub.IsMenuVisible = no
        for i,k in ipairs({"GameStack","MenuStack","GameMenuStack","ModalStack","FadeWidgetStack","LoadingScreenStack"}) do
            local stack = obj(i+110)
            layout[k] = stack
            function stack:GetActiveWidget() if k == "GameStack" then return hud end end
        end
        function FindFirstOf(k)
            if k == "VFreezeInMenuSubsystem" then return clock end
            if k == "VAltarUISubsystem" then return sub end
            if k == "EnhancedInputLocalPlayerSubsystem" then return pc end
            error(k)
        end
        for _, name in ipairs({"WBP_ModernMenu_Player_C","WBP_OriginalMenu_Inventory_C",
                    "WBP_ModernMenu_Message_C","WBP_ModernMenu_Quantity_C","WBP_Modern_SettingsMenu_C",
                    "WBP_ModernMenu_Container_C","WBP_ModernMenu_SaveLoad_C"}) do classes[name] = {} end
        local input = obj(99)
        objects["/Game/Dev/Input/GamePlay/InputActions/Actions/IA_Game_Actions_Activate.IA_Game_Actions_Activate"] = input
        function pc:InjectInputVectorForAction(ia,v)
            assert(ia == input and v.X == 1)
            clicks = clicks + 1
        end
        function pc:SetControlRotation(rot) assert(rot.Pitch and rot.Yaw) end
        function hero:GetVelocity() return {X=0,Y=0,Z=fault == "fall" and 10 or 0} end
        hero.BasedMovement = {MovementBase=hud}
        hero.OblivionActorStatePairingComponent = {bIsSwimming=false}
        hero.CharacterMovement = {MovementMode=1, CurrentFloor={bWalkableFloor=true,
            HitResult={Component={Get=function() return hud end}}}}
        local door = target:GetOwner()
        function door:GetActorBounds(_, p)
            p.X,p.Y,p.Z = 2990,-3790,8410
        end
    end
    local function add(word, tree)
        local i = #classes.TextBlock+1
        local path = ("VAltarTextBlock /Game/Layout.WBP_ModernHud_Info.WidgetTree_%d.Field%d"):format(tree or 7, i)
        local w = widget(40+i, path, word)
        w.hidden = fault == "empty"
        classes.TextBlock[i] = w
        return w
    end
    for word in (rows.." | "):gmatch("(.-) | ") do add(word) end
    add("Invisible").opacity = 0
    if fault == "labels" then add(label) end
    if fault == "roots" then add(label, 8) end
    if fault == "extra" then add("Unrecognized") end
    UnrealVersion = {IsBelow=function() return fault == "old" end}
    function sys:LineTraceSingle(h, eye, finish, ch, complex, ignore, debug, out, skip)
        traces = traces+1
        assert(h == hero and ch == 0 and not complex and #ignore == 0 and debug == 0 and skip)
        assert(math.abs((eye.X-finish.X)^2+(eye.Y-finish.Y)^2+(eye.Z-finish.Z)^2-360000) < 0.001)
        if fault == "miss" then return false end
        local x,y,z,class = hit:match("^first (%S+) (%S+) (%S+) (%S+)$")
        assert(class == focus:GetOwner():GetFullName():match("^%S+"))
        out.ImpactPoint = {X=tonumber(x),Y=tonumber(y),Z=tonumber(z)}
        local handle = {Get=function() return fault == "neighbor" and other or focus:GetOwner() end}
        out.HitObjectHandle = fault == "old" and {Actor=handle} or {ReferenceObject=handle}
        return true
    end
elseif mode == "quest" or mode == "questlist" then
    local original, event, title, body = io.read("l", "l", "l", "l")
    local anchor = assert(original:match("^(.-%.WBP_PrimaryGameLayout_C_%d+)%."))
    local root = assert(original:match("^(.-%.WBP_ModernMenu_QuestAdded_C_%d+)%."))
    local quit = assert(original:match("^(.-%.qadd_button_quit)%."))
    local layout = widget(fault == "otherLayout" and 51 or 50, "WBP_PrimaryGameLayout_C "..anchor)
    pc.MyHUD = {GetPrimaryGameLayout=function() return layout end}
    local popup = widget(fault == "otherPopup" and 61 or 60, "WBP_ModernMenu_QuestAdded_C "..root, nil, layout)
    local button = widget(fault == "otherButton" and 71 or 70, "Button "..quit, nil, popup)
    if fault == "foreignButton" then button.name = "Button /Game/Other.qadd_button_quit" end
    button.disabled = fault == "disabled"
    button.hidden = fault == "hidden"
    popup.qadd_button_quit = button
    local visible = fault ~= "absent" and fault ~= "otherLayout" and fault ~= "noHUD"
    classes.WBP_ModernMenu_QuestAdded_C = visible and {popup} or {}
    if fault == "duplicate" then classes.WBP_ModernMenu_QuestAdded_C[2] = widget(99) end
    local hud = widget(81, "WBP_ModernHud_PrimaryLayout_C /Game/HUD", nil, layout)
    hud.hidden = fault == "noHUD"
    local wrapper = widget(82, "WBP_ModernMenu_QuestSkillPopup_C "..root:match("^(.-%.WBP_ModernMenu_QuestSkillPopup_C_%d+)%."))
    local active = {GameStack=hud, ModalStack=visible and wrapper or nil}
    if fault == "overlay" then active.MenuStack = other end
    if mode == "questlist" and fault ~= "listGone" then
        local list = widget(fault == "listOther" and 91 or 90,
            "WBP_ModernMenu_Container_C "..anchor..".WidgetTree_1.WBP_ModernMenu_Container_C_7", nil, layout)
        function list:IsActivated() return fault ~= "listAsleep" end
        active.GameMenuStack = list
    end
    for _, key in ipairs({"GameStack","MenuStack","GameMenuStack","ModalStack","FadeWidgetStack","LoadingScreenStack"}) do
        layout[key] = {GetActiveWidget=function() return active[key] end}
    end
    local function add(text, owner)
        local n = #classes.TextBlock + 1
        local name = "TextBlock "..(owner == button and quit or root)..".WidgetTree_2147474639.text_"..n
        classes.TextBlock[n] = widget(100+n, name, text, owner)
    end
    local en = fault == "en" or fault == "updatedEn"
    add(fault == "updated" and "Задание обновлено" or fault == "updatedEn" and "Quest Updated" or en and "Quest Added" or "Задание добавлено", popup)
    add(title, popup)
    add(body..(fault == "newText" and "!" or ""), popup)
    add("Морндас, 04:20 до полудня, 27й день, Последнее зерно, 3Э 433", popup)
    add("Сделать это моим активным заданием", popup)
    if fault == "duplicateTitle" then add(title, popup) end
    if fault ~= "noText" then
        add(fault == "wrongText" and "Отмена" or en and "Continue" or "Продолжить", button)
    end
    if fault == "twoButtons" then add("Продолжить", button) end
    popup[event] = function(self, clicked)
        assert(self == popup and clicked == button and visible and not button.hidden and not button.disabled)
        clicks = clicks + 1
    end
else
    error(mode)
end

local source = assert(io.open(remote, "rb")):read("a")
local body = io.read("a")
local chunk = assert(source:match("^(.*)return actions")) .. "actions.tempmenu = function(arg)\n" ..
              body .. "\nend\nreturn actions"
local result = assert(load(chunk))().tempmenu(selector)
assert(traces <= 1 and clicks <= 1)
io.write(result)
io.stderr:write(traces, " ", clicks)
