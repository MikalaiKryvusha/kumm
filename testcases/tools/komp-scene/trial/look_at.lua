-- Turns the camera of the hero towards X Y Z in units of the game (arg). One action, SetControlRotation takes one argument here. [TESTED: 2027-01-01 · d35rupace57b · testcases/reports/2027-01-01_coord57.md]
local x, y, z = arg:match("(%S+) (%S+) (%S+)")
local pc = controller()
local p = pc:K2_GetPawn():K2_GetActorLocation()
local dx, dy, dz = tonumber(x) * 1.42875 - p.X, -tonumber(y) * 1.42875 - p.Y, tonumber(z) * 1.42875 - p.Z - 60
pc:SetControlRotation({Pitch = math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy))), Yaw = math.deg(math.atan(dy, dx)), Roll = 0})
return ("from %.0f %.0f %.0f, %.0f m away"):format(p.X / 1.42875, -p.Y / 1.42875, p.Z / 1.42875, math.sqrt(dx * dx + dy * dy) / 100)
