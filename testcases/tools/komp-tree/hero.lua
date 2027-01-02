-- How far the hero stands from the point X Y of arg, and which components his body passes.
local x, y = arg:match("^(%S+) (%S+)$")
local hero = controller():K2_GetPawn()
local p = hero:K2_GetActorLocation()
local passed = #hero.CapsuleComponent:CopyArrayOfMoveIgnoreComponents()
return ("the hero stands %.0f cm from it at height %.0f, passes %d components"):format(math.sqrt((p.X - tonumber(x)) ^ 2 + (p.Y - tonumber(y)) ^ 2), p.Z, passed)
