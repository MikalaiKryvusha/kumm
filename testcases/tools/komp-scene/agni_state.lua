-- One passive sample per call. Actor contact follows d19ru46b op024.
local ticket, mode, wanted, mounted = arg:match("^(%x+) (%a+) (%x+) (%x+)$")
assert(ticket and #ticket == 32 and #wanted == 8 and #mounted == 8, "selector")
local function reply(...)
    return "agni\t" .. ticket .. "\t" .. table.concat({...}, "\t") .. "\tend"
end
local function addr(o)
    assert(valid(o), "invalid object")
    local n = o:GetAddress()
    assert(math.type(n) == "integer" and n > 0, "invalid address")
    return tostring(n)
end
local function text(t)
    local s = t:ToString()
    assert(s ~= "" and not s:find("[\t\r\n]"), "invalid text")
    return s
end

local pc = controller()
local hero = pc:K2_GetPawn()
assert(pc:IsLocalPlayerController() and not hero:IsDead() and #pc.HostileAIs == 0
    and hero.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance == 0x14, "player")
local actor, component
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
    if valid(r) and r.FormIDInstance == tonumber(wanted,16) then
        if component then return reply("ambiguous", "duplicate actor") end
        component, actor = r, r:GetOwner()
    end
end
if not component then return reply("absent", "missing actor") end
local function stable()
    return valid(component) and valid(actor) and actor.bHidden == false
        and addr(component:GetOwner()) == addr(actor) and addr(hero:GetWorld()) == addr(actor:GetWorld())
        and component.FormIDInstance == tonumber(wanted,16) and component.TESForm.m_formID == tonumber(mounted,16)
        and addr(pc:K2_GetPawn()) == addr(hero)
end
if not stable() then return reply("changed", "wrong actor or mapped appearance") end
local dead = mode == "body" or mode == "inventory"
if actor:IsDead() ~= dead then return reply("changed", "life state") end

local widget = StaticFindObject("/Script/UMG.Widget")
local user = StaticFindObject("/Script/UMG.UserWidget")
local function shown(o)
    return valid(o) and displayed(o, widget, user) and o:GetRenderOpacity() > 0
end
local function unique(class, visible)
    local found
    for _, o in ipairs(FindAllOf(class) or {}) do
        if valid(o) and (not visible or shown(o)) then
            assert(not found, "multiple " .. class)
            found = o
        end
    end
    return found
end
local function contact()
    if pc:IsMoveInputIgnored() or pc:IsLookInputIgnored()
        or FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()
        or StaticFindObject("/Script/Engine.Default__GameplayStatics"):IsGamePaused(hero) then
        return nil, "controls"
    end
    local aim = hero:GetLastHitObjectRefComponent()
    if not valid(aim) or addr(aim) ~= addr(component) then return nil, "different focus" end
    local cam = pc.PlayerCameraManager
    local eye, rot = cam:GetCameraLocation(), cam:GetCameraRotation()
    local yaw, pitch = math.rad(rot.Yaw), math.rad(rot.Pitch)
    local reach = 600 * math.cos(pitch)
    local finish = {X=eye.X+reach*math.cos(yaw), Y=eye.Y+reach*math.sin(yaw), Z=eye.Z+600*math.sin(pitch)}
    local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
    local colour = {R=0,G=0,B=0,A=0}
    local hit, point, normal, bone, body = {}, {}, {}, {}, {}
    local address, distance = "0", 600
    local blocking = sys:LineTraceSingle(hero, eye, finish, 0, false, {}, 0, hit, true, colour, colour, 0.0)
    assert(type(blocking) == "boolean", "missing ray")
    if blocking then
        local handle, weak = hit.HitObjectHandle
        if UnrealVersion:IsBelow(5,4) then weak=handle.Actor else weak=handle.ReferenceObject end
        address, distance = addr(weak:Get()), hit.Distance
        assert(distance > 0 and distance <= 600, "bad blocking distance")
    end
    local mesh = actor.Mesh
    assert(addr(mesh:GetOwner()) == addr(actor), "different mesh")
    local crossed = mesh:K2_LineTraceComponent(eye,finish,false,false,false,point,normal,bone,body)
    if not crossed or not (body.Distance > 0 and body.Distance < 600)
        or (address ~= addr(actor) and body.Distance >= distance) then return nil, "obstacle" end
    local title, action = nil, nil
    for line in actions.widgets("WBP_ModernHud_Info"):gmatch("[^\n]+") do
        local label = line:match("%.InfoText%.WidgetTree_%d+%.text_block\t(.+)$")
        local verb = line:match("%.BoundAction%.WidgetTree_%d+%.Text_ActionName\t(.+)$")
        if label then assert(not title, "duplicate caption") title = label end
        if verb then assert(not action, "duplicate action") action = verb end
    end
    assert(title and action and addr(hero:GetLastHitObjectRefComponent()) == addr(component), "unstable HUD")
    return {title, action, body.Distance, distance, address}
end
local function page(root)
    local rows = {}
    local path = assert(root:GetFullName():match("^%S+ (.+)$")) .. "."
    for line in actions.widgets(path):gmatch("[^\n]+") do
        local name, label = line:match("^%S+ (.-)\t(.+)$")
        if name and name:sub(1, #path) == path then rows[#rows+1] = label end
    end
    return rows
end

local result, container, inventory
if mode == "body" or mode == "speaker" then
    local fields, why = contact()
    if not fields then return reply("blocked", why) end
    result = fields
else
    for _, name in ipairs({"WBP_ModernMenu_Quantity_C","WBP_ModernMenu_Message_C","WBP_ModernMenu_Player_C"}) do
        if unique(name, true) then return reply("ambiguous", "another menu") end
    end
    local box = unique("WBP_ModernMenu_Container_C", true)
    local dialogue = unique("WBP_ModernMenu_Dialog_C", true)
    if box and dialogue then return reply("ambiguous", "two menus") end
    local root = mode == "inventory" and box or dialogue
    if not root or not root:IsActivated() then return reply("absent", "inactive menu") end
    if mode == "inventory" then
        assert(box, "wrong window")
        local model = assert(unique("VContainerMenuViewModel"), "container model")
        container, inventory = box, model
        local panel = box.cont_take_maincontent
        local list = panel.inv_cont_listview
        assert(shown(panel) and shown(list) and model:IsContainerTab(), "wrong container side")
        local items = model:GetContainerItems()
        assert(#items > 0 and #items < 200 and #items == list:GetSize(), "filtered inventory")
        local indices = {}
        result = {#items}
        for _, row in ipairs(items) do
            local item = row:get()
            local ix = item.InventoryIndex
            assert(math.type(ix) == "integer" and ix >= 0 and not indices[ix], "inventory index")
            indices[ix] = true
            result[#result+1] = ix
            result[#result+1] = item.Count
            result[#result+1] = text(item.Name)
        end
        for i=0,#items-1 do
            local ix = list:GetItemAt(i):GetInventoryIndex()
            assert(indices[ix], "unknown inventory index")
            indices[ix] = nil
        end
    else
        assert(mode == "dialogue" and dialogue, "wrong dialog")
        local vm = assert(unique("VDialogueMenuViewModel"), "speaker model")
        local options = {}
        vm.Responses:ForEach(function(_, e)
            local row = e:get()
            options[#options+1] = row.ResponseID
            options[#options+1] = text(row.ResponseText)
        end)
        result = {text(vm.SpeakerName), text(vm.Subtitle), #options//2}
        for _, value in ipairs(options) do result[#result+1] = value end
    end
    local words = page(root)
    result[#result+1] = #words
    for _, word in ipairs(words) do result[#result+1] = word end
    assert(shown(root) and root:IsActivated(), "menu changed")
end
if not stable() or actor:IsDead() ~= dead then return reply("changed", "actor changed") end
-- The normal remote takes only the first result. The guarded visit also checks
-- these local objects in the same game-thread call, never across callbacks.
return reply(mode, wanted, mounted, addr(actor), table.concat(result, "\t")),
    {pc=pc, hero=hero, actor=actor, ref=component, box=container, model=inventory, fields=result}
