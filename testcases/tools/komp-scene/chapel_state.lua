-- The caller supplies the tested HUD/ray reader and stack-aware world predicate.
local ticket, verb, reference, expected = arg:match("^(%x+) chapel47 (%a+) (%x+) (%S+)$")
assert(ticket and #ticket == 32 and #reference == 8, "selector")
local function reply(...)
    return "chapel\t"..ticket.."\t"..table.concat({...},"\t").."\tend"
end
local entered = false
local function run()
    local identity = check_world("world")
    local pc = controller()
    local hero = pc:K2_GetPawn()
    local movement = hero.CharacterMovement
    local velocity = hero:GetVelocity()
    assert(movement.MovementMode == 1 and movement.CurrentFloor.bWalkableFloor == true
        and not hero.OblivionActorStatePairingComponent.bIsSwimming
        and velocity.X^2+velocity.Y^2+velocity.Z^2 < 1, "unsettled floor or motion")
    local support = movement.CurrentFloor.HitResult.Component:Get()
    assert(valid(support) and support:GetAddress() == hero.BasedMovement.MovementBase:GetAddress(),
           "different movement base")
    if verb == "floor" then return reply("floor", identity) end
    if verb == "aim" then
        local door
        for _, obj in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
            if valid(obj) and obj.FormIDInstance == tonumber(reference,16) then
                assert(not door and obj.TESForm.m_formID == 0x1DE1F, "wrong or duplicate door")
                door = obj:GetOwner()
            end
        end
        assert(valid(door) and not door.bHidden and door:GetActorEnableCollision()
            and door:GetWorld():GetAddress() == hero:GetWorld():GetAddress(), "door is not in this world")
        local p, extent = {}, {}
        door:GetActorBounds(true, p, extent, false)
        local eye = pc.PlayerCameraManager:GetCameraLocation()
        local x,y,z = p.X-eye.X,p.Y-eye.Y,p.Z-eye.Z
        local dist = x*x+y*y+z*z
        assert(dist >= 1 and dist <= 300^2, "approach the door first")
        entered = true
        pc:SetControlRotation({Pitch=math.deg(math.atan(z,math.sqrt(x*x+y*y))),
                               Yaw=math.deg(math.atan(y,x)),Roll=0})
        return reply("aim",identity,tostring(door:GetAddress()))
    end
    local result = inspect_target(ticket.." "..reference)
    local sample = assert(result:match("^target\t%x+\t(sample\t.+)\tend$"), "no stable sample")
    if verb == "review" then return reply(sample) end
    assert(verb == "cross" and expected == (sample:gsub(".",function(c)
        return ("%02x"):format(c:byte())
    end)), "changed contact")
    local input = FindFirstOf("EnhancedInputLocalPlayerSubsystem")
    local ia = StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Actions/IA_Game_Actions_Activate.IA_Game_Actions_Activate")
    assert(valid(input) and valid(ia) and check_world("world") == identity, "input changed")
    entered = true
    input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
    return reply("submitted",reference,identity)
end
local ok, result = pcall(run)
if ok then return result end
if entered then error(result,0) end
return reply("refused",(tostring(result):gsub("[%c]", " ")))
