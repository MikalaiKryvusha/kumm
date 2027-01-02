-- Is there a floor that carries a hero? arg «X Y TOP BOTTOM» in units of the game: nine points 40 units apart round X Y, a ray from TOP down to BOTTOM each,
-- once with the eye (visibility) and once with the collision profile of the hero's own capsule. Answer per ray: height of the first hit, class of the actor.
-- A floor the eye meets and the capsule does not is a picture of a floor. Nine points, two rays, nothing moves. [TESTED: 2027-01-02 · d62rudoors75a · testcases/reports/2027-01-02_coord75.md#balcony]
local K = 1.42875
local x, y, top, bottom = arg:match("(%S+) (%S+) (%S+) (%S+)")
x, y, top, bottom = tonumber(x), tonumber(y), tonumber(top), tonumber(bottom)
local hero = controller():K2_GetPawn()
local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local c = {R = 0, G = 0, B = 0, A = 0}
local profile = hero.CapsuleComponent:GetCollisionProfileName()
local function name(hit)
  local ok, s = pcall(function()
    local a = hit.HitObjectHandle and hit.HitObjectHandle.Actor or hit.Actor
    a = a.Get and a:Get() or a
    return a:GetClass():GetFName():ToString()
  end)
  return ok and s or "?"
end
local function said(ok, hit) return ok == true and ("%.0f %s"):format(hit.ImpactPoint.Z / K, name(hit)) or "-" end
local out = {"profile " .. profile:ToString()}
for i = -1, 1 do
  for j = -1, 1 do
    local a = {X = (x + 40 * i) * K, Y = -(y + 40 * j) * K, Z = top * K}
    local b = {X = a.X, Y = a.Y, Z = bottom * K}
    local eye, body = {}, {}
    local one = sys:LineTraceSingle(hero, a, b, 0, false, {}, 0, eye, true, c, c, 0.0)
    local two = sys:LineTraceSingleByProfile(hero, a, b, profile, false, {}, 0, body, true, c, c, 0.0)
    out[#out + 1] = ("%+d %+d eye %s body %s"):format(40 * i, 40 * j, said(one, eye), said(two, body))
  end
end
return table.concat(out, " ; ")
