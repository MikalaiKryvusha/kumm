-- The hero stands at the start of a lap and looks along it: X Y Z TX TY, Z the ground. The camera goes back to him, the hands are free.
local X, Y, Z, TX, TY = arg:match("(%S+) (%S+) (%S+) (%S+) (%S+)")
X, Y, Z, TX, TY = tonumber(X), tonumber(Y), tonumber(Z), tonumber(TX), tonumber(TY)
local pc = controller()
local hero = pc:K2_GetPawn()
if actions.wcam then pcall(actions.wcam, "off") end
pc:SetViewTargetWithBlend(hero, 0, 0, 0, false)
hero:SetActorHiddenInGame(false)
hero:K2_SetActorLocation({X = X, Y = Y, Z = Z + 130}, false, {}, true)
pc:SetControlRotation({Pitch = 0, Yaw = math.deg(math.atan(TY - Y, TX - X)), Roll = 0})
local at = hero:K2_GetActorLocation()
return ("at %.0f %.0f %.0f"):format(at.X, at.Y, at.Z)
