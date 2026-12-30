-- Test-only setup inside the confirmed cell. Never activate or change the actor.
local mode, wanted = arg:match("^(%a+) (%x+)$")
assert(mode == "place" or mode == "aim", "mode")
local pc = controller()
local hero = pc:K2_GetPawn()
assert(pc:IsLocalPlayerController() and not pc:IsMoveInputIgnored() and not pc:IsLookInputIgnored()
    and not hero:IsDead() and #pc.HostileAIs == 0 and not FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()
    and hero.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance == 20, "controls")
-- Reman lies dead in the cave, Agni stands in the inn. Local number, appearance, life.
local known = ({[0x4775]={0x3B302,true}, [0x20DC]={0x234B7,false}})[tonumber(wanted,16) & 0xFFFFFF]
assert(known, "unknown target")
local actor
for _, obj in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
    if valid(obj) and obj.FormIDInstance == tonumber(wanted,16) then
        assert(not actor and obj.TESForm.m_formID == known[1], "wrong or duplicate actor")
        actor = obj:GetOwner()
    end
end
assert(valid(actor) and actor:IsDead() == known[2] and actor.bHidden == false and valid(actor.Mesh)
    and actor:GetWorld():GetAddress() == hero:GetWorld():GetAddress(), "actor not available")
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
if range >= 70 and range <= (known[2] and 220 or 280) then return "near "..key end
local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local colour = {R=0,G=0,B=0,A=0}
local function trace(from, to)
    local hit = {}
    local ok = sys:LineTraceSingle(hero, from, to, 0, false, {}, 0, hit, true, colour, colour, 0.0)
    return ok == true and hit or nil
end
local function floor(x,y)
    local hit = trace({X=x,Y=y,Z=centre.Z+130}, {X=x,Y=y,Z=centre.Z-150})
    if hit and hit.ImpactNormal.Z >= 0.8 then return hit.ImpactPoint.Z end
end
local heading = math.atan(-dy,-dx)
local radius = hero.CapsuleComponent:GetScaledCapsuleRadius()
local height = hero.CapsuleComponent:GetScaledCapsuleHalfHeight()
assert(radius > 0 and radius <= 70 and height > radius and height <= 140, "capsule")
-- Nearest first. In the inn furniture takes the ground at 135 cm, d20ru60a op028.
local refused = false
for _, away in ipairs({135,180,240}) do
    for _, turn in ipairs({0,45,-45,90,-90,135,-135,180}) do
        local yaw = heading + math.rad(turn)
        local x, y = centre.X+away*math.cos(yaw), centre.Y+away*math.sin(yaw)
        local ground = floor(x,y)
        if ground then
            for _, delta in ipairs({{radius,0},{-radius,0},{0,radius},{0,-radius}}) do
                local z = floor(x+delta[1],y+delta[2])
                if not z or math.abs(z-ground) > 15 then ground=nil break end
            end
        end
        if ground then
            -- From the eyes of a standing hero nothing may lie before the target.
            local wall = trace({X=x,Y=y,Z=ground+2*height-15}, centre)
            local sight = math.sqrt(away^2+(ground+2*height-15-centre.Z)^2)
            if wall and wall.Distance < sight-60 then ground = nil end
        end
        if ground then
            local dest = {X=x,Y=y,Z=ground+height+3}
            if hero:K2_TeleportTo(dest,hero:K2_GetActorRotation()) == true then
                local pos = hero:K2_GetActorLocation()
                if (pos.X-x)^2+(pos.Y-y)^2+(pos.Z-dest.Z)^2 > 25^2 then return "drift "..key end
                return "placed "..key
            end
            refused = true
        end
    end
end
return (refused and "refused " or "no floor ")..key
