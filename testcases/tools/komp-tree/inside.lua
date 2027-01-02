-- Puts the hero inside the crown as a load would, without a sweep and without looking for a free place. arg «X Y Z YAW», he looks along YAW.
local x, y, z, yaw = arg:match("^(%S+) (%S+) (%S+) (%S+)$")
local pc = controller()
local hero = pc:K2_GetPawn()
hero:K2_SetActorLocation({X = tonumber(x), Y = tonumber(y), Z = tonumber(z)}, false, {}, true)
pc:SetControlRotation({Pitch = -5, Yaw = tonumber(yaw), Roll = 0})
hero.CharacterMovement:StopMovementImmediately()
local p = hero:K2_GetActorLocation()
return ("put at %.0f %.0f %.0f"):format(p.X, p.Y, p.Z)
