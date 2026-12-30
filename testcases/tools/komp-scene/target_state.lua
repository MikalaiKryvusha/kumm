-- One read-only Camera.lua body. The remote provides valid, controller and displayed.
local ticket, wanted = arg:match("^(%x+) (%x+)$")
assert(ticket and #ticket == 32 and #wanted == 8, "target selector")
local function reply(...)
    return "target\t" .. ticket .. "\t" .. table.concat({...}, "\t") .. "\tend"
end

local function address(o)
    assert(valid(o), "invalid object")
    local n = o:GetAddress()
    assert(math.type(n) == "integer" and n > 0, "invalid address")
    return tostring(n)
end

local function form(id)
    return ("%08X"):format(id & 0xFFFFFFFF)
end

local pc = controller()
local hero = pc:K2_GetPawn()
local clock = FindFirstOf("VFreezeInMenuSubsystem")
local play = StaticFindObject("/Script/Engine.Default__GameplayStatics")
local function player()
    local h = pc:K2_GetPawn()
    if not pc:IsLocalPlayerController() or pc:IsMoveInputIgnored() or pc:IsLookInputIgnored()
        or not valid(h) or h:IsDead() or clock:IsFreezing() or play:IsGamePaused(h)
        or h.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance ~= 0x14 then
        return nil
    end
    return table.concat({address(pc), address(h), address(h:GetWorld())}, ",")
end
local identity = player()
if not identity then return reply("changed", "player") end

local function pose()
    local camera = pc.PlayerCameraManager
    local pos = hero:K2_GetActorLocation()
    local eye, rot = camera:GetCameraLocation(), camera:GetCameraRotation()
    return ("%.1f,%.1f,%.1f,%.1f,%.1f,%.1f,%.2f,%.2f"):format(
        pos.X, pos.Y, pos.Z, eye.X, eye.Y, eye.Z, rot.Pitch, rot.Yaw), eye, rot
end

local function trace(eye, rot)
    local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
    local pitch, yaw = math.rad(rot.Pitch), math.rad(rot.Yaw)
    local d = 600 * math.cos(pitch)
    local finish = {X=eye.X+d*math.cos(yaw), Y=eye.Y+d*math.sin(yaw), Z=eye.Z+600*math.sin(pitch)}
    local colour = {R=0, G=0, B=0, A=0}
    local out = {}
    local hit = sys:LineTraceSingle(hero, eye, finish, 0, false, {}, 0, out, true, colour, colour, 0.0)
    if hit == false then return "0", "-", "-" end
    assert(hit == true, "trace unavailable")
    local handle = out.HitObjectHandle
    local ref
    if UnrealVersion:IsBelow(5, 4) then ref = handle.Actor else ref = handle.ReferenceObject end
    local actor, p = ref:Get(), out.ImpactPoint
    return address(actor), actor:GetFullName(), ("%.1f,%.1f,%.1f"):format(p.X, p.Y, p.Z)
end

local function describe(r)
    if not valid(r) then return "-", "-", "0", "0", "-" end
    local actor = r:GetOwner()
    return form(r.FormIDInstance), form(r.TESForm.m_formID), address(r), address(actor), actor:GetFullName()
end

local function focused()
    return table.concat({describe(hero:GetLastHitObjectRefComponent())}, "\t")
end

local camera, eye, rotation = pose()
local focus = focused()
local target
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
    if valid(r) and form(r.FormIDInstance) == wanted and valid(r:GetOwner())
        and address(r:GetOwner():GetWorld()) == address(hero:GetWorld()) then
        if target then return reply("ambiguous", "multiple targets") end
        target = r
    end
end
local placed = table.concat({describe(target)}, "\t")
if target and (target:GetOwner().bHidden ~= false or not target:GetOwner():GetActorEnableCollision()) then
    return reply("changed", "hidden or no collision")
end
local vm
for _, candidate in ipairs(FindAllOf("VHUDInfoViewModel") or {}) do
    if valid(candidate) then
        if vm then return reply("ambiguous", "multiple HUD models") end
        vm = candidate
    end
end
if not vm then return reply("absent", "HUD model") end
local label = vm:GetTargetedItemName():ToString()
-- A red (stealing) prompt can accompany an unlocked item. Never infer ownership from a lock.
local reticle
local available, candidates = pcall(FindAllOf, "VHUDReticleViewModel")
for _, candidate in ipairs(available and candidates or {}) do
    if valid(candidate) then
        if reticle then return reply("ambiguous", "multiple reticles") end
        reticle = candidate
    end
end
local function stealing()
    if not valid(reticle) then return "unknown" end
    local ok, value = pcall(function() return reticle:GetIsStealing() end)
    if ok and type(value) == "boolean" then return tostring(value) end
    return "unknown"
end
local warning = stealing()

-- Filter by the actual Info subtree before resolving text. No per-frame polling.
local widget = StaticFindObject("/Script/UMG.Widget")
local user = StaticFindObject("/Script/UMG.UserWidget")
local hud, root = {}, nil
for _, class in ipairs({"TextBlock", "RichTextBlock"}) do
    for _, w in ipairs(FindAllOf(class) or {}) do
        if valid(w) then
            local path = w:GetFullName()
            local owner = path:match("^%S+ (.-%.WBP_ModernHud_Info%.WidgetTree_%d+)%.")
            if owner and displayed(w, widget, user) and w:GetRenderOpacity() > 0 then
                if root and root ~= owner then return reply("ambiguous", "multiple HUDs") end
                root = owner
                local text = w:GetText():ToString()
                if text ~= "" then hud[#hud+1] = {path, text} end
            end
        end
    end
end
table.sort(hud, function(a,b) return a[1] < b[1] end)
local contact, actor, point = trace(eye, rotation)
if player() ~= identity or focused() ~= focus or pose() ~= camera or warning ~= stealing()
    or table.concat({describe(target)}, "\t") ~= placed or vm:GetTargetedItemName():ToString() ~= label then
    return reply("changed", "unstable sample")
end
local result = {"sample", identity, camera, placed, focus, contact, actor, point, warning, label, #hud}
for _, row in ipairs(hud) do result[#result+1] = row[2] end
return reply(table.concat(result, "\t"))
