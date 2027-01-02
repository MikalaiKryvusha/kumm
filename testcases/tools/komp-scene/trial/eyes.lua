-- The eyes of one living person, as parts and numbers. arg «WHO WHAT ...», WHO is hero, near or the number of a reference, eight hexadecimal digits.
--   list                     every skeletal part of the body with its materials
--   shadow R G B             the tint of the shadow of the lids, 1 1 1 lets all light through, the game has 0.139 0.087 0.172
--   white BRIGHTNESS [POWER]   the two numbers of the white, people have 0.91 and 1.31017, without POWER it stays as it is
--   hide                     the shadow lets all light through
--   only                     everything but the two eyeballs is hidden, for a picture of the eyes alone
--   corner R G B             the colour of the rim of the white, the elves have 0.497 0.262 0.150 over the whole white
--   tint R G B               a colour over the white, the old have it warm
--   human                    the corners of the white as people have them, without the warm rim and the strong veins of the elves
--   still | alive            the person is frozen for a row of pictures, and lives again
-- Several orders go in one call, « ; » between them: «near only ; near corner 0.92 0.74 0.52 ; near white 3.2».
-- A change lies on a material made in the running game, for this one person, and is gone with the next load. Asked for by KUMM bug 359.
-- [TESTED: 2027-01-02 · d70rueyes81a to d72rusnow81c · testcases/reports/2027-01-02_coord81.md]
local function one(arg)
local who, what, a, b, c = arg:match("^(%S+)%s+(%S+)%s*(%S*)%s*(%S*)%s*(%S*)")
local hero = controller():K2_GetPawn()
local best
if who == "hero" then best = hero else
  local h, near = hero:K2_GetActorLocation(), 1e18
  for _, p in ipairs(FindAllOf("VPairedCharacter") or {}) do
    if valid(p) and p:GetAddress() ~= hero:GetAddress() and not p.bHidden then
      local o = valid(p.ActorValuesPairingComponent) and p.ActorValuesPairingComponent.ObjectRefComponent
      local id = o and valid(o) and ("%08X"):format(o.FormIDInstance) or "?"
      local q = p:K2_GetActorLocation()
      local d = (q.X - h.X) ^ 2 + (q.Y - h.Y) ^ 2 + (q.Z - h.Z) ^ 2
      if id == who or (who == "near" and d < near) then best, near = p, d end
    end
  end
end
if not best then return "nobody" end
if what == "still" or what == "alive" then best.CustomTimeDilation = what == "still" and 0 or 1 return "she stands " .. what end
local out = {best:GetFName():ToString()}
local parts = best:K2_GetComponentsByClass(StaticFindObject("/Script/Engine.SkeletalMeshComponent"))
local function short(o) return valid(o) and o:GetFName():ToString() or "-" end
local function family(m)
  -- The name of the first cooked material behind one made in the running game.
  for _ = 1, 6 do
    if not valid(m) then return "-" end
    if not m:IsA("/Script/Engine.MaterialInstanceDynamic") then return short(m) end
    m = m.Parent
  end
end
if what == "only" then
  for _, e in ipairs(parts) do
    local part = e.get and e:get() or e
    if valid(part) and short(part) == "Head Component" then
      for lod = 0, 3 do for i = 0, part:GetNumMaterials() - 1 do part:ShowMaterialSection(i, i, i == 0, lod) end end
      out[#out + 1] = "eyes alone"
    elseif valid(part) then part:SetVisibility(false, false) end
  end
  return table.concat(out, " ; ")
end
for _, e in ipairs(parts) do
  local part = e.get and e:get() or e
  if valid(part) then
    for i = 0, part:GetNumMaterials() - 1 do
      local m = part:GetMaterial(i)
      local name = family(m)
      if what == "list" then
        out[#out + 1] = short(part) .. "[" .. i .. "] " .. short(m) .. (name ~= short(m) and " < " .. name or "")
      elseif name:find("EyeOcclusion", 1, true) and (what == "shadow" or what == "hide" or what == "show") or
             ((what == "white" or what == "human" or what == "corner" or what == "tint") and name:lower():find("eye", 1, true) and not name:lower():find("occlusion", 1, true)
              and not name:lower():find("lash", 1, true) and not name:lower():find("eyebrow", 1, true)) then
        local d = m:IsA("/Script/Engine.MaterialInstanceDynamic") and m or part:CreateDynamicMaterialInstance(i, m, FName("None"))
        if what == "corner" or what == "tint" then
          d:SetVectorParameterValue(FName(what == "corner" and "ScleraCornerDarkColor" or "ScleraTint"), {R = tonumber(a), G = tonumber(b), B = tonumber(c), A = 1})
        elseif what == "human" then
          d:SetScalarParameterValue(FName("ScleraCornerDarkHardness"), 0.1)
          d:SetScalarParameterValue(FName("ScleraCornerDarkRadius"), 0.6)
          d:SetScalarParameterValue(FName("VeinsPower"), 0.8)
          d:SetScalarParameterValue(FName("ScleraPower"), 1.31017)
          d:SetVectorParameterValue(FName("ScleraCornerDarkColor"), {R = 0.505208, G = 0.144722, B = 0.160773, A = 1})
        elseif what == "white" then
          d:SetScalarParameterValue(FName("ScleraBrightness"), tonumber(a))
          if tonumber(b) then d:SetScalarParameterValue(FName("ScleraPower"), tonumber(b)) end
        else
          local r, g, l = tonumber(a) or 0.139275, tonumber(b) or 0.086833, tonumber(c) or 0.171875
          if what == "hide" then r, g, l = 1, 1, 1 end
          d:SetVectorParameterValue(FName("ShadowTint"), {R = r, G = g, B = l, A = 1})
        end
        out[#out + 1] = short(part) .. "[" .. i .. "] " .. name .. " " .. what .. " " .. table.concat({a, b, c}, " ")
      end
    end
  end
end
return table.concat(out, " ; ")
end
local said = {}
for order in (arg .. " ; "):gmatch("%s*(.-)%s+;%s") do
  if order ~= "" then said[#said + 1] = one(order) end
end
return table.concat(said, " | ")
