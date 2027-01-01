-- Camera before the nearest living thing. arg: DISTANCE SIDE HEIGHT AIM [world], centimetres from its middle. With the word world DISTANCE counts to the north, SIDE to the east. [TESTED: 2027-01-01 · d35rupace57b · testcases/reports/2027-01-01_coord57.md]
local far, side, up, aim = arg:match("(%S+) (%S+) (%S+) (%S+)")
local hero = controller():K2_GetPawn()
local h, best, near = hero:K2_GetActorLocation(), nil, 1e9
for _, a in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(a) and a:GetAddress() ~= hero:GetAddress() and not a.bHidden then
    local p = a:K2_GetActorLocation()
    local d = math.sqrt((p.X - h.X) ^ 2 + (p.Y - h.Y) ^ 2 + (p.Z - h.Z) ^ 2)
    if d < near then best, near = a, d end
  end
end
if not best then return "nobody" end
local p, f = best:K2_GetActorLocation(), best:GetActorForwardVector()
if arg:find("world") then f = {X = 0, Y = -1} end  -- north instead of its own front, so DISTANCE is counted to the north of it and SIDE to the east
local x = p.X + f.X * far - f.Y * side
local y = p.Y + f.Y * far + f.X * side
local z = p.Z + up
local dx, dy, dz = p.X - x, p.Y - y, p.Z + aim - z
local said = ("%.0f %.0f %.0f %.1f %.1f"):format(x, y, z, math.deg(math.atan(dy, dx)), math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy))))
return best:GetClass():GetFName():ToString() .. " " .. math.floor(near) .. " cm | " .. said .. " | " .. tostring(actions.wcam(said))
