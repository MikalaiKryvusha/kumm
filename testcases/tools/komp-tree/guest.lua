-- «take» the nearest grown person is set inside the crown as a load would set him, arg «take X Y Z»; «read X Y» says where he is now and how high above his start.
local verb, a, b, c = arg:match("^(%S+) (%S+) (%S+) ?(%S*)$")
local hero = controller():K2_GetPawn()
if verb == "take" then
  local at, best, near = hero:K2_GetActorLocation(), nil, 1e12
  for _, p in ipairs(FindAllOf("VPairedCharacter") or {}) do
    if valid(p) and p:GetAddress() ~= hero:GetAddress() and not p.bHidden and valid(p.CharacterMovement) and p.CharacterMovement.MovementMode == 1 and not p:GetFName():ToString():find("Inventory") then
      local q = p:K2_GetActorLocation()
      local d = (q.X - at.X) ^ 2 + (q.Y - at.Y) ^ 2
      if d < near then best, near = p, d end
    end
  end
  if not best then return "nobody" end
  _G.KompGuest = {who = best, z = tonumber(c)}
  best:K2_SetActorLocation({X = tonumber(a), Y = tonumber(b), Z = tonumber(c)}, false, {}, true)
  best.CharacterMovement:StopMovementImmediately()
  return best:GetFName():ToString() .. (" came from %.0f m"):format(math.sqrt(near) / 100)
end
local g = _G.KompGuest
if not g or not valid(g.who) then return "gone" end
local p, v = g.who:K2_GetActorLocation(), g.who:GetVelocity()
return ("%s %.0f cm from the trunk, up %.0f, mode %d, speed %.0f"):format(g.who:GetFName():ToString(), math.sqrt((p.X - tonumber(a)) ^ 2 + (p.Y - tonumber(b)) ^ 2), p.Z - g.z, g.who.CharacterMovement.MovementMode, math.sqrt(v.X ^ 2 + v.Y ^ 2))
