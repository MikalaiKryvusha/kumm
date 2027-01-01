-- What lies under every point of a square: X Y HALF STEP TOP. A letter for each thing a ray meets, the rows as in ground.lua, then the names of the letters.
local X, Y, H, S, T = arg:match("(%S+) (%S+) (%S+) (%S+) (%S+)")
X, Y, H, S, T = tonumber(X), tonumber(Y), tonumber(H), tonumber(S), tonumber(T)
local pc = controller()
local ks = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local names, count, said = {}, 0, {}
local function ray(x, y)
  local hit = {}
  ks:LineTraceSingle(pc, {X = x, Y = y, Z = T}, {X = x, Y = y, Z = T - 6000}, 0, false, {}, 0, hit, true, {R=0,G=0,B=0,A=0}, {R=0,G=0,B=0,A=0}, 0)
  return hit.ImpactPoint and hit or hit.OutHit
end
local rows = {}
for y = Y - H, Y + H, S do
  local row = {}
  for x = X - H, X + H, S do
    local h, name = ray(x, y), "none"
    pcall(function()
      local c = h.Component:Get()
      name = c:GetFullName():find("Landscape") and "Landscape" or c.StaticMesh:GetFName():ToString()
    end)
    if not names[name] then names[name] = string.char(65 + count) count = count + 1 said[#said + 1] = names[name] .. "=" .. name end
    row[#row + 1] = names[name]
  end
  rows[#rows + 1] = ("%.0f:"):format(y) .. table.concat(row)
end
return ("x from %.0f step %.0f | "):format(X - H, S) .. table.concat(rows, " | ") .. " | " .. table.concat(said, " ")
