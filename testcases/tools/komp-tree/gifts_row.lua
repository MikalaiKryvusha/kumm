-- Candidates for the presents in rows on the ground before the camera. X Y TOP DX DY of one step, BX BY of one row. Keeps them in KompShow. «clear» takes them away.
for _, a in ipairs(KompShow or {}) do if valid(a) then a:K2_DestroyActor() end end
KompShow = {}
if arg == "clear" then return "cleared" end
local X, Y, T, DX, DY, BX, BY = arg:match("(%S+) (%S+) (%S+) (%S+) (%S+) (%S+) (%S+)")
X, Y, T, DX, DY, BX, BY = tonumber(X), tonumber(Y), tonumber(T), tonumber(DX), tonumber(DY), tonumber(BX), tonumber(BY)
local C, U, M, F = "/Game/Art/Environment/clutter/", "/Game/Art/Environment/clutter/upperclass/", "/Game/Art/Environment/clutter/middleclass/", "/Game/Art/Environment/furniture/middleclass/"
local CUBE = "/Engine/BasicShapes/Cube"
local rows = {
  {{F .. "SM_middlechestjewelry"}, {C .. "orderedchest/SM_orderedchest"}, {U .. "SM_upperchest01"}, {U .. "SM_upperchest02"}, {M .. "SM_middlechest01"}, {C .. "lowerclass/SM_lowerclasschest01"}, {M .. "SM_middlecrate01"}, {M .. "SM_middlecrate04"}},
  {{C .. "SM_clothbolt01"}, {C .. "SM_clothbolt02"}, {C .. "SM_clothbolt03"}, {C .. "SM_clothbolt04"}, {C .. "SM_clothbolt05"}, {C .. "SM_foldedcloth01"}, {C .. "SM_foldedcloth02"}, {C .. "SM_foldedcloth03"}, {C .. "SM_foldedcloth04"}, {C .. "SM_foldedcloth05"}},
  {{CUBE, C .. "MIC_clothbolt01"}, {CUBE, C .. "MIC_clothbolt02"}, {CUBE, C .. "MIC_clothbolt03"}, {CUBE, C .. "MIC_clothbolt04"}, {CUBE, C .. "MIC_clothbolt05"}, {CUBE, C .. "MIC_foldedcloth01"}, {CUBE, C .. "MIC_foldedcloth02"}, {CUBE, C .. "MIC_foldedcloth03"}, {CUBE, C .. "MIC_foldedcloth04"}, {CUBE, C .. "MIC_foldedcloth05"}},
}
local function get(path)
  local full = path .. "." .. path:match("[^/]+$")
  local m = StaticFindObject(full)
  if not valid(m) then m = LoadAsset(full) end
  return m
end
local pc = controller()
local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
local ks = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local function ground(x, y)
  local hit = {}
  ks:LineTraceSingle(pc, {X = x, Y = y, Z = T}, {X = x, Y = y, Z = T - 3000}, 0, false, {}, 0, hit, true, {R=0,G=0,B=0,A=0}, {R=0,G=0,B=0,A=0}, 0)
  local p = hit.ImpactPoint or (hit.OutHit and hit.OutHit.ImpactPoint)
  return p and p.Z or T
end
local said, missing = {}, {}
for j, row in ipairs(rows) do
  for i, r in ipairs(row) do
    local m = get(r[1])
    if valid(m) then
      local b = m:GetBounds()
      local s = 40 / math.max(b.BoxExtent.X, b.BoxExtent.Y, b.BoxExtent.Z)
      local x, y = X + DX * (i - 1) + BX * (j - 1), Y + DY * (i - 1) + BY * (j - 1)
      local at = {X = x - b.Origin.X * s, Y = y - b.Origin.Y * s, Z = ground(x, y) + (b.BoxExtent.Z - b.Origin.Z) * s + 26 * (j - 1)}
      local where = {Rotation = {X = 0, Y = 0, Z = 0, W = 1}, Translation = at, Scale3D = {X = s, Y = s, Z = s}}
      local a = gs:BeginDeferredActorSpawnFromClass(pc, StaticFindObject("/Script/Engine.StaticMeshActor"), where, 1, nil, 1)
      a.StaticMeshComponent:SetMobility(2)
      a.StaticMeshComponent:SetStaticMesh(m)
      a.StaticMeshComponent:SetCollisionEnabled(0)
      if r[2] then a.StaticMeshComponent:SetMaterial(0, get(r[2])) end
      gs:FinishSpawningActor(a, where, 1)
      KompShow[#KompShow + 1] = a
      if j == 1 then said[#said + 1] = ("%s %.0fx%.0fx%.0f"):format(r[1]:match("[^/]+$"), 2 * b.BoxExtent.X, 2 * b.BoxExtent.Y, 2 * b.BoxExtent.Z) end
    else missing[#missing + 1] = r[1]:match("[^/]+$") end
  end
end
return #KompShow .. " stand, " .. table.concat(said, ", ") .. ", missing " .. table.concat(missing, ",")
