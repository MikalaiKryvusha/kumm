-- Puts the hero on the floor beside the placed thing of the number arg (hex) and turns him to it. For a thing whose bounds lie, a Welkynd stone carries
-- a glowing sphere of metres and «near» of screen.lua finds no place then. Measures from the point of the thing, not from its bounds. One action.
-- [TESTED: 2027-01-01 · d39rustones60c · testcases/reports/2027-01-01_coord60.md]
local want = tonumber(arg, 16)
local target
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  if valid(r) and tonumber(r.FormIDInstance) == want then
    if target then return "two such things" end
    target = r:GetOwner()
  end
end
if not valid(target) or target.bHidden then return "no such thing here" end
local pc = controller()
local hero = pc:K2_GetPawn()
local sys, colour = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"), {R = 0, G = 0, B = 0, A = 0}
local function trace(from, to)
  local hit = {}
  return sys:LineTraceSingle(hero, from, to, 0, false, {}, 0, hit, true, colour, colour, 0.0) == true and hit or nil
end
local p, at = target:K2_GetActorLocation(), hero:K2_GetActorLocation()
local r, h = hero.CapsuleComponent:GetScaledCapsuleRadius(), hero.CapsuleComponent:GetScaledCapsuleHalfHeight()
local function floor(x, y)
  local hit = trace({X = x, Y = y, Z = p.Z + 120}, {X = x, Y = y, Z = p.Z - 260})
  return hit and hit.ImpactNormal.Z >= 0.8 and hit.ImpactPoint.Z
end
local heading, tried = math.atan(at.Y - p.Y, at.X - p.X), 0
for _, away in ipairs({90, 120, 150, 180}) do
  for turn = 0, 345, 30 do
    local yaw = heading + math.rad(turn)
    local x, y = p.X + away * math.cos(yaw), p.Y + away * math.sin(yaw)
    local z = floor(x, y)
    for _, d in ipairs(z and {{r, 0}, {-r, 0}, {0, r}, {0, -r}} or {}) do
      local side = floor(x + d[1], y + d[2])
      if not side or math.abs(side - z) > 15 then z = nil break end
    end
    if z then
      local wall = trace({X = x, Y = y, Z = z + 2 * h - 15}, p)
      tried = tried + 1
      if (not wall or wall.Distance > math.sqrt(away ^ 2 + (z + 2 * h - 15 - p.Z) ^ 2) - 22)
          and hero:K2_TeleportTo({X = x, Y = y, Z = z + h + 3}, hero:K2_GetActorRotation()) == true then
        local dz = p.Z + 14 - (z + 2 * h - 15)     -- a little above its point: the holder of a stone covers the lower half from some sides
        pc:SetControlRotation({Pitch = math.deg(math.atan(dz, away)), Yaw = math.deg(math.atan(p.Y - y, p.X - x)), Roll = 0})
        return ("stands %d cm away, turn %d, the floor %.0f cm under the thing"):format(away, turn, p.Z - z)
      end
    end
  end
end
return "no place to stand, tried " .. tried
