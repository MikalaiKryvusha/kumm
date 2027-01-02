-- The real ground round one point, for a body that shall lie there. arg «X Y Z HALF STEP» in UE centimetres: a square of rays from 6 m above Z to 20 m below it.
-- Every ray asks for what stops a body, the profile Ragdoll, and for what the eye meets. The answer: rows from -HALF to +HALF in y, in a row x from -HALF to +HALF,
-- heights in centimetres against Z, a small letter names the thing that was hit, the list of the letters stands at the end, «*» marks a point where the eye meets
-- something else more than 5 cm higher, grass is not among it. Nothing moves and nothing is written. Asked for by bug 319.
-- [NOT-TESTED]
local X, Y, Z, H, S = arg:match("^(%S+) (%S+) (%S+) (%S+) (%S+)$")
X, Y, Z, H, S = tonumber(X), tonumber(Y), tonumber(Z), tonumber(H), tonumber(S)
local hero = controller():K2_GetPawn()
local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local c = {R = 0, G = 0, B = 0, A = 0}
local ragdoll = FName("Ragdoll")
local letters, count = {}, 0
local function name(hit)
  local ok, s = pcall(function()
    local p = hit.Component
    p = p.Get and p:Get() or p
    return p:GetOwner():GetClass():GetFName():ToString() .. "/" .. (p.StaticMesh and valid(p.StaticMesh) and p.StaticMesh:GetFName():ToString() or p:GetClass():GetFName():ToString())
  end)
  s = ok and s or "?"
  if not letters[s] then
    count = count + 1
    letters[s] = count <= 26 and string.char(96 + count) or "z"
    letters[#letters + 1] = letters[s] .. "=" .. s
  end
  return letters[s]
end
local rows = {}
for y = Y - H, Y + H, S do
  local row = {}
  for x = X - H, X + H, S do
    local a, b = {X = x, Y = y, Z = Z + 600}, {X = x, Y = y, Z = Z - 2000}
    local body, eye = {}, {}
    local one = sys:LineTraceSingleByProfile(hero, a, b, ragdoll, false, {}, 0, body, true, c, c, 0.0)
    local two = sys:LineTraceSingle(hero, a, b, 0, false, {}, 0, eye, true, c, c, 0.0)
    local high = two and one and eye.ImpactPoint.Z > body.ImpactPoint.Z + 5
    row[#row + 1] = one and ("%.0f%s%s"):format(body.ImpactPoint.Z - Z, name(body), high and "*" or "") or "-"
  end
  rows[#rows + 1] = table.concat(row, " ")
end
return table.concat(rows, " | ") .. " || " .. table.concat(letters, " ")
