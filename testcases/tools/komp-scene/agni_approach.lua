-- Test-only setup inside the confirmed cell. Never activate or change the actor.
local mode, wanted = arg:match("^(%a+) (%x+)$")
assert(mode == "place" or mode == "aim", "mode")
local pc = controller()
local hero = pc:K2_GetPawn()
assert(pc:IsLocalPlayerController() and not pc:IsMoveInputIgnored() and not pc:IsLookInputIgnored()
    and not hero:IsDead() and #pc.HostileAIs == 0 and not FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()
    and hero.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance == 20, "controls")
local actor
for _, obj in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
    if valid(obj) and obj.FormIDInstance == tonumber(wanted,16) then
        assert(not actor and obj.TESForm.m_formID == 0x3B302, "wrong or duplicate actor")
        actor = obj:GetOwner()
    end
end
assert(valid(actor) and actor:IsDead() and actor.bHidden == false and valid(actor.Mesh)
    and actor:GetWorld():GetAddress() == hero:GetWorld():GetAddress(), "body not available")
local centre, extent = {}, {}
actor:GetActorBounds(true, centre, extent, false)
assert(extent.X > 0 and extent.Y > 0 and extent.Z > 0 and extent.Z < 300, "bad bounds")
local eye = pc.PlayerCameraManager:GetCameraLocation()
local dx, dy, dz = centre.X-eye.X, centre.Y-eye.Y, centre.Z-eye.Z
local range = math.sqrt(dx*dx+dy*dy+dz*dz)
local key = ("%s %d"):format(wanted, actor:GetAddress())
if mode == "aim" then
    if range < 1 or range > 300 then return "far "..key end
    pc:SetControlRotation({Pitch=math.deg(math.atan(dz,math.sqrt(dx*dx+dy*dy))),
                           Yaw=math.deg(math.atan(dy,dx)),Roll=0})
    return "aim "..key
end
if range >= 70 and range <= 220 then return "near "..key end
local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local colour = {R=0,G=0,B=0,A=0}
local function floor(x,y)
    local upper = {X=x,Y=y,Z=centre.Z+130}
    local lower = {X=x,Y=y,Z=centre.Z-150}
    local hit = {}
    local ok = sys:LineTraceSingle(hero, upper, lower, 0, false, {}, 0, hit, true, colour, colour, 0.0)
    if ok == true and hit.ImpactNormal.Z >= 0.8 then return hit.ImpactPoint.Z end
end
local heading = math.atan(-dy,-dx)
local radius = hero.CapsuleComponent:GetScaledCapsuleRadius()
local height = hero.CapsuleComponent:GetScaledCapsuleHalfHeight()
assert(radius > 0 and radius <= 70 and height > radius and height <= 140, "capsule")
for _, turn in ipairs({0,90,-90,180}) do
    local yaw = heading + math.rad(turn)
    local x, y = centre.X+135*math.cos(yaw), centre.Y+135*math.sin(yaw)
    local ground = floor(x,y)
    if ground then
        for _, delta in ipairs({{radius,0},{-radius,0},{0,radius},{0,-radius}}) do
            local z = floor(x+delta[1],y+delta[2])
            if not z or math.abs(z-ground) > 15 then ground=nil break end
        end
    end
    if ground then
        local dest = {X=x,Y=y,Z=ground+height+3}
        local ok = hero:K2_TeleportTo(dest,hero:K2_GetActorRotation())
        if ok ~= true then return "refused "..key end
        local pos = hero:K2_GetActorLocation()
        if (pos.X-x)^2+(pos.Y-y)^2+(pos.Z-dest.Z)^2 > 25^2 then return "drift "..key end
        return "placed "..key
    end
end
return "no floor "..key
