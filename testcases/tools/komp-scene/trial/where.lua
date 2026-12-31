-- Every creature within arg metres of the hero (80 without a number): its number, record, distance, health, aggression, confidence, combat state, speed.
-- Text only, one walk over the pawns of the scene for one question. With «names» as arg the reflected fields about combat are listed instead. [TESTED: 2026-12-31 · d25 to d27, wolves, boars, rats · testcases/reports/2026-12-31_coord53.md]
local pc = controller()
local hero = pc:K2_GetPawn()
local at = hero:K2_GetActorLocation()
local function id(n) return string.format("%08X", tonumber(n) or 0) end
local out = {}
if arg == "names" then
  for _, a in ipairs(FindAllOf("VPairedPawn") or {}) do
    if valid(a) and a:GetAddress() ~= hero:GetAddress() then
      local class = a:GetClass()
      while valid(class) do
        local owner = class:GetFName():ToString()
        class:ForEachProperty(function(p)
          local n = p:GetFName():ToString()
          if n:lower():find("combat") then out[#out + 1] = owner .. "." .. n end
        end)
        class = class:GetSuperStruct()
      end
      break
    end
  end
  return #out > 0 and table.concat(out, " ") or "no field"
end
local reach = (tonumber(arg) or 80) * 100
for _, a in ipairs(FindAllOf("VPairedPawn") or {}) do
  local v = valid(a) and a.ActorValuesPairingComponent
  local ref = valid(v) and v.ObjectRefComponent
  if valid(ref) and valid(ref.TESForm) and a:GetAddress() ~= hero:GetAddress() then
    local p = a:K2_GetActorLocation()
    local d = math.sqrt((p.X - at.X) ^ 2 + (p.Y - at.Y) ^ 2 + (p.Z - at.Z) ^ 2)
    if d <= reach then
      local s = a:GetVelocity()
      local fight = a.bInCombatStance == true
      out[#out + 1] = string.format("%.0f %.0f %.0f yaw %.0f | ", p.X/1.42875, -p.Y/1.42875, p.Z/1.42875, a:K2_GetActorRotation().Yaw) .. string.format("%s of %s %.1f m hp %d aggression %d confidence %d combat %s speed %.0f%s", id(ref.FormIDInstance), id(ref.TESForm.m_formID),
        d / 100, v:GetIntModifiedActorValue(8), v:GetIntModifiedActorValue(33), v:GetIntModifiedActorValue(34), tostring(fight),
        math.sqrt(s.X ^ 2 + s.Y ^ 2), a:IsDead() and " DEAD" or "")
    end
  end
end
return #out > 0 and table.concat(out, " ; ") or "nobody"
