-- Camera before the nearest living thing. DISTANCE SIDE HEIGHT AIM [world]
-- [breath [hero|horse]], centimetres from the middle or the horse's mouth.
-- With world, distance counts to the north and side to the east.
-- [TESTED: 2027-01-01 · d37rubreath58a and d38rubreath58b · testcases/reports/2027-01-01_coord58.md]
local far, side, up, aim = arg:match("(%S+) (%S+) (%S+) (%S+)")
local pc = controller()
local hero = pc:K2_GetPawn()
local horse = arg:find("horse", 1, true)
local h, best, near = hero:K2_GetActorLocation(), nil, 1e9
for _, a in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(a) and a:GetAddress() ~= hero:GetAddress() and not a.bHidden and
      (not horse or (a:IsHorse() and not a:IsDead())) then
    local p = a:K2_GetActorLocation()
    local d = math.sqrt((p.X - h.X) ^ 2 + (p.Y - h.Y) ^ 2 + (p.Z - h.Z) ^ 2)
    if d < near then best, near = a, d end
  end
end
if arg:find("breath hero", 1, true) then best, near = hero, 0 end
if not best then return "nobody" end
-- Optional breath check before the camera hides the player. A failed
-- observation leaves the camera alone.
local details = ""
if arg:find("breath", 1, true) then
  local function inspect(a)
    local human = a:IsA("/Script/Altar.VPairedCharacter")
    local bone = FName(human and "head" or "mouthStart_M")
    local socket = a.Mesh:DoesSocketExist(bone)
    local loc = socket and a.Mesh:GetSocketLocation(bone)
    local pair = a.OblivionActorStatePairingComponent
    local dock = human and a.DockingPairingComponent
    return ("hidden=%s dead=%s swim=%s sit=%s horse=%s socket=%s"):format(
      tostring(a.bHidden), tostring(a:IsDead()), tostring(valid(pair) and pair.bIsSwimming),
      tostring(dock and valid(dock) and dock:GetSitSleepState()), tostring(a:IsHorse()),
      loc and ("%.0f,%.0f,%.0f"):format(loc.X,loc.Y,loc.Z) or "missing")
  end
  details = (" | POV=%s hero %s | subject %s"):format(tostring(pc.POV),inspect(hero),inspect(best))
end
local p, f = best:K2_GetActorLocation(), best:GetActorForwardVector()
if horse then
  local mouth = FName("mouthStart_M")
  if not valid(best.Mesh) or not best.Mesh:DoesSocketExist(mouth) then return "no mouth" end
  p = best.Mesh:GetSocketLocation(mouth)
end
if arg:find("world") then f = {X = 0, Y = -1} end  -- north instead of its own front, so DISTANCE is counted to the north of it and SIDE to the east
local x = p.X + f.X * far - f.Y * side
local y = p.Y + f.Y * far + f.X * side
local z = p.Z + up
local dx, dy, dz = p.X - x, p.Y - y, p.Z + aim - z
local said = ("%.0f %.0f %.0f %.1f %.1f"):format(x, y, z, math.deg(math.atan(dy, dx)), math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy))))
local hidden = hero.bHidden
local moved = actions.wcam(said)
if details ~= "" and moved == "moved" then
  -- The player must remain visible for the mod's nearby query to run.
  hero:SetActorHiddenInGame(hidden)
  details = details .. " | after hidden=" .. tostring(hero.bHidden)
end
return best:GetClass():GetFName():ToString() .. " " .. math.floor(near) .. " cm | " .. said .. " | " .. tostring(moved) .. details
