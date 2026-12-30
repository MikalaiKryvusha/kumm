-- Every gate near the hero: which mesh its arch shows, the whole one or the destroyed one. Text, no picture.
local out = {}
local pc = controller()
local h = pc:K2_GetPawn():K2_GetActorLocation()
local function name(o) local ok, s = pcall(function() return o:GetFullName() end) return ok and (s:match("([^%./:]+)$") or s) or "none" end
for _, a in ipairs(FindAllOf("BP_OblivionGateBase_C") or {}) do
  if valid(a) then
    local p = a:K2_GetActorLocation()
    local d = math.sqrt((p.X - h.X) ^ 2 + (p.Y - h.Y) ^ 2)
    if d < 20000 then
      local g = a.Gate
      local mesh = "?"
      for _, way in ipairs({"StaticMesh", "SkeletalMeshAsset", "SkeletalMesh"}) do
        local ok, m = pcall(function() return g[way] end)
        if ok and m and valid(m) then mesh = way .. ":" .. name(m) break end
      end
      out[#out + 1] = string.format("%s away %.0f cm, shows %s, open is %s, destroyed is %s, hidden %s", name(a), d, mesh, name(a.OpenMesh), name(a.DestroyedMesh),
        tostring(a.bHidden))
    end
  end
end
return #out > 0 and table.concat(out, " ; ") or "no gate"
