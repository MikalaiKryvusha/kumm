-- The ground round a place: X Y HALF STEP TOP. One ray for a point, a table of heights in centimetres, x to the right, y downwards, and what the middle ray hit.
local X, Y, H, S, T = arg:match("(%S+) (%S+) (%S+) (%S+) (%S+)")
X, Y, H, S, T = tonumber(X), tonumber(Y), tonumber(H), tonumber(S), tonumber(T)
local pc = controller()
local ks = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local function ray(x, y)
  local hit = {}
  ks:LineTraceSingle(pc, {X = x, Y = y, Z = T}, {X = x, Y = y, Z = T - 6000}, 0, false, {}, 0, hit, true, {R=0,G=0,B=0,A=0}, {R=0,G=0,B=0,A=0}, 0)
  return hit.ImpactPoint and hit or hit.OutHit
end
local rows = {}
for y = Y - H, Y + H, S do
  local row = {}
  for x = X - H, X + H, S do
    local h = ray(x, y)
    row[#row + 1] = h and h.ImpactPoint and h.ImpactPoint.Z < T - 1 and ("%.0f"):format(h.ImpactPoint.Z) or "none"      -- a ray that begins inside a house has hit nothing
  end
  rows[#rows + 1] = ("%.0f:"):format(y) .. table.concat(row, " ")
end
local mid = ray(X, Y)
local name = "?"
pcall(function() name = mid.Component:Get():GetFullName() end)
return ("x from %.0f step %.0f | "):format(X - H, S) .. table.concat(rows, " | ") .. " | mid " .. name
