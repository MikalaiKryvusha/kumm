-- Offline UI bindings. Only visit tests expose action stubs and log each invocation.
local selector, fault = ...
local ref, mounted, title, action = io.read("l", "l", "l", "l")
local keyName, speaker, question, waiting, honest, reassuring = io.read("l","l","l","l","l","l")
local archiveName, archiveVerb, depth, wall = io.read("l","l","l","l")
local function object(n, name)
    local o = {id=n, name=name}
    function o:GetAddress() return self.id end
    function o:GetFullName() return self.name end
    function o:IsActivated() return true end
    function o:IsVisible() return not self.hidden end
    function o:IsInViewport() return true end
    function o:GetRenderOpacity() return 1 end
    return o
end
local function value(s) return {ToString=function() return s end} end
local function no() return false end
local world, pc, hero, actor = object(1), object(2), object(3), object(4)
local r, mesh, other = object(5), object(6), object(7)
local body = tonumber(ref,16) & 0xFFFFFF == 0x4775
local classes = {}
function valid(o) return o and o.id ~= nil end
function displayed(o) return not o.hidden end
function controller() return pc end
function pc:IsLocalPlayerController() return true end
pc.HostileAIs = {}
pc.IsMoveInputIgnored, pc.IsLookInputIgnored = no, no
function pc:K2_GetPawn() return hero end
pc.PlayerCameraManager = {
    GetCameraLocation=function() return {X=176,Y=-219,Z=-0.1} end,
    GetCameraRotation=function() return {Pitch=-5,Yaw=-13} end
}
hero.ActorValuesPairingComponent = {ObjectRefComponent={FormIDInstance=20}}
hero.IsDead = no
function hero:GetWorld() return world end
function hero:GetLastHitObjectRefComponent() return fault == "neighbor" and other or r end
function actor:GetWorld() return world end
function actor:IsDead() return body and fault ~= "alive" end
actor.bHidden, actor.Mesh = false, mesh
r.FormIDInstance = tonumber(ref, 16)
r.TESForm = {m_formID=tonumber(mounted, 16) + (fault == "mapped" and 1 or 0)}
function r:GetOwner() return actor end
function mesh:GetOwner() return actor end
classes.VTESObjectRefComponent = {r}
if fault == "duplicate" then classes.VTESObjectRefComponent[2] = r end
local sys = {}
local start, finish
local prep = selector:match("^(%a+) %x+$")
if prep then
    local pos = {X=0,Y=0,Z=0}
    function actor:GetActorBounds(_, centre, extent)
        centre.X, centre.Y, centre.Z = fault == "near" and 280 or 820, -219, -130
        extent.X, extent.Y, extent.Z = 30, 70, 32
    end
    function pc:SetControlRotation(rot)
        assert(rot.Pitch < 0 and rot.Yaw == 0)
        io.stderr:write("aim\n")
    end
    hero.CapsuleComponent = {GetScaledCapsuleRadius=function() return 30 end,
                             GetScaledCapsuleHalfHeight=function() return 88 end}
    function hero:K2_TeleportTo(dest)
        io.stderr:write("place\n")
        pos = dest
        return fault ~= "collision"
    end
    function hero:K2_GetActorRotation() return {} end
    function hero:K2_GetActorLocation() return pos end
end
function sys:LineTraceSingle(_, eye, dest, _, _, _, _, hit)
    if prep then
        hit.ImpactNormal, hit.ImpactPoint = {Z=1},{Z=-154}
        hit.Distance = fault == "hidden" and 20 or 500
        return fault ~= "void"
    end
    start, finish = eye, dest
    hit.Distance = fault == "equal" and tonumber(depth) or fault == "closer" and 50 or tonumber(wall)
    hit.HitObjectHandle = {ReferenceObject={Get=function() return other end}}
    return true
end
function mesh:K2_LineTraceComponent(eye, dest, _, _, _, _, _, _, hit)
    assert(eye == start and dest == finish)
    hit.Distance = tonumber(depth)
    return fault ~= "miss"
end
UnrealVersion = {IsBelow=no}
function FindAllOf(name) return classes[name] end
function FindFirstOf(name) assert(name == "VFreezeInMenuSubsystem") return {IsFreezing=no} end
function StaticFindObject(name)
    if name:find("Kismet") then return sys end
    if name:find("Gameplay") then return {IsGamePaused=no} end
    return name
end
local labels = {}
local function window(class)
    local root = object(10, class.." /Game/Root."..class.."_23")
    classes[class] = {root}
    return root
end
local function row(item) return {get=function() return item end} end
local mode = selector:match("^%x+ (%a+)")
local command = selector:match("^%x+ agni47 (%a+)")
local transferred = command == "finish"
if command then
    mode = (command == "open" or command == "control") and "body" or command == "talk" and "speaker" or "inventory"
end
if mode == "inventory" then
    local box = window("WBP_ModernMenu_Container_C")
    if fault == "otherBox" then box.id = 15 end
    local panel, list = object(11), object(12)
    box.cont_take_maincontent, panel.inv_cont_listview = panel, list
    local vm = object(13)
    classes.VContainerMenuViewModel = {vm}
    function vm:IsContainerTab() return fault ~= "heroSide" end
    function vm:GetContainerItems()
        if transferred then return {row({Name=value("Other"), Count=2, InventoryIndex=8})} end
        return {row({Name=value(keyName), Count=fault == "wrongCount" and 2 or 1, InventoryIndex=17}),
                row({Name=value("Other"), Count=2, InventoryIndex=8})}
    end
    if command then
        function vm:GetInventory()
            return (transferred or fault == "already") and
                   {row({Name=value(keyName), Count=1, InventoryIndex=6})} or {}
        end
        function vm:RegisterSendClickOnItemHandler(index)
            assert(index == 17 and command == "take")
            io.stderr:write("take\n")
        end
        function vm:RegisterSendButtonExitHandler() io.stderr:write("close\n") end
    end
    function list:GetSize() return transferred and 1 or 2 end
    function list:GetItemAt(i)
        return {GetInventoryIndex=function() return (i == 0 or fault == "badIndex") and 8 or 17 end}
    end
    labels = {title, (transferred or fault == "invisible") and "Other" or keyName}
elseif mode == "dialogue" then
    window("WBP_ModernMenu_Dialog_C")
    local vm = object(14)
    classes.VDialogueMenuViewModel = {vm}
    vm.SpeakerName = value(fault == "wrongSpeaker" and "Other" or speaker)
    vm.Subtitle = value(fault == "earlier" and "Earlier" or question)
    local answers = {waiting}
    if fault == "endings" then answers = {honest, reassuring} end
    if fault == "oneEnding" then answers = {waiting, honest} end
    vm.Responses = {ForEach=function(_, fn)
        for i,s in ipairs(answers) do fn(i,row({ResponseID=100+i,ResponseText=value(s)})) end
    end}
    labels = {speaker}
    if fault ~= "invisible" then for _, s in ipairs(answers) do labels[#labels+1] = s end end
    if fault == "ghost" then labels[#labels+1] = honest end
end
if fault == "popup" then window("WBP_ModernMenu_Message_C") end
if command then
    local layout, hud = object(50), object(51, "WBP_ModernHud_PrimaryLayout_C /Game/HUD")
    local sub, clock, game = object(52), object(53), object(54)
    for i,k in ipairs({"GameStack","MenuStack","GameMenuStack","ModalStack","FadeWidgetStack","LoadingScreenStack"}) do
        layout[k] = object(60+i)
        local function layoutGetActiveWidget()
            if k == "GameStack" then return hud end
            if k == "ModalStack" and fault == "modal" then return other end
        end
        layout[k].GetActiveWidget = layoutGetActiveWidget
    end
    pc.MyHUD = object(55)
    function pc.MyHUD:GetPrimaryGameLayout() return layout end
    pc.bShowMouseCursor = false
    sub.GetPrimaryGameLayout = pc.MyHUD.GetPrimaryGameLayout
    sub.IsMenuVisible, clock.IsFreezing, game.IsGamePaused = no, no, no
    local reticle, input, ia = object(70), object(71), object(72)
    function reticle:GetIsStealing() return fault == "red" end
    classes.VHUDReticleViewModel = fault == "unknown" and {} or {reticle}
    classes.EnhancedInputLocalPlayerSubsystem = {input}
    function input:InjectInputVectorForAction(key, vector)
        assert((command == "open" or command == "talk") and key == ia and vector.X == 1)
        io.stderr:write(command, "\n")
    end
    function FindFirstOf(k) return ({VAltarUISubsystem=sub,VFreezeInMenuSubsystem=clock})[k] end
    function StaticFindObject(k)
        if k:find("Kismet") then return sys end
        if k:find("GameplayStatics") then return game end
        if k:find("IA_Game_Actions_Activate") then return ia end
        if k:find("RegisterSend") then
            local f = object(81)
            function f:ForEachProperty(cb)
                if k:find("ClickOnItem") or fault == "signature" then
                    cb({GetFName=function() return value("ItemIndex") end,
                        GetClass=function() return {GetFName=function() return value("IntProperty") end} end})
                end
            end
            return f
        end
        return k
    end
end
actions = {}
function actions.widgets(path)
    if path == "WBP_ModernHud_Info" then
        return archiveName.."\t"..title.."\n"..archiveVerb.."\t"..action
    end
    local rows = {}
    for i, label in ipairs(labels) do rows[i]="TextBlock "..path.."word"..i.."\t"..label end
    return table.concat(rows, "\n")
end
arg = selector
local ok, reply = pcall(assert(load(io.read("a"))))
io.write(ok and reply or "ERROR "..reply)
