-- A row of candidates for the tree, each about 40 cm, in the air before the camera. X Y Z of the first, DX DY between two. Keeps them in KompShow.
local X, Y, Z, DX, DY = arg:match("(%S+) (%S+) (%S+) (%S+) (%S+)")
X, Y, Z, DX, DY = tonumber(X), tonumber(Y), tonumber(Z), tonumber(DX), tonumber(DY)
for _, a in ipairs(KompShow or {}) do if valid(a) then a:K2_DestroyActor() end end
KompShow = {}
local E, F = "/Game/Art/Environment/", "/Game/Art/FX/_Shared/meshes/"
local R = E .. "dungeons/fortruins/exterior/ruinstonesexterior/"
local A = E .. "dungeons/ayleidruins/interior/"
local rows = {
  {E .. "clutter/Gems/SM_rubyflawless"}, {E .. "clutter/Gems/SM_emeraldflawless"}, {E .. "clutter/Gems/SM_sapphireflawless"}, {E .. "clutter/Gems/SM_diamondflawless"},
  {E .. "clutter/Gems/SM_pearlflawless"}, {E .. "clutter/Gems/SM_goldnugget"}, {E .. "oblivion/sigil/SM_sigilstonecore01"}, {F .. "SM_sigilstonecore01"},
  {F .. "SM_SplineGreatSigilStone"}, {A .. "SM_arwelkydstone01"}, {A .. "SM_arwelkydstonewhite01"}, {A .. "SM_arwelkydlump01"},
  {R .. "SM_runestoneext01glyph01"}, {R .. "SM_runestoneext01glyph01", R .. "MIC_Fortruins_Ruinstonesexterior_RuneStones_Doom"}, {R .. "SM_runestoneext01glyph01", R .. "MIC_Fortruins_Ruinstonesexterior_RuneStones_Hestra"},
  {R .. "SM_runestoneext01glyph01", R .. "MIC_Fortruins_Ruinstonesexterior_RuneStones_Reman"}, {F .. "SM_MERGED_ACTRuneStoneExt01Glyph01a"}, {F .. "SM_MERGED_ACTRuneStoneExt02Glyph02"},
  {E .. "Plants/SM_floranirnroot01"}, {E .. "Plants/SM_frostsalts"}, {A .. "SM_argreatwelkydstoneitem01"}, {E .. "clutter/SM_se32welkydstoneghostly"}, {E .. "clutter/SM_soulgemlesser01"}, {E .. "clutter/SM_soulgemblack"},
}
local function get(path)
  local full = path .. "." .. path:match("[^/]+$")
  local m = StaticFindObject(full)
  if not valid(m) then m = LoadAsset(full) end
  return m
end
local pc = controller()
local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
local missing = {}
for i, r in ipairs(rows) do
  local m = get(r[1])
  if valid(m) then
    local b = m:GetBounds()
    local s = 22 / math.max(b.BoxExtent.X, b.BoxExtent.Y, b.BoxExtent.Z)
    local col, row = (i - 1) % 8, math.floor((i - 1) / 8)
    local at = {X = X + DX * col, Y = Y + DY * col, Z = Z - 62 * row - b.Origin.Z * s}
    local place = {Rotation = {X = 0, Y = 0, Z = 0, W = 1}, Translation = at, Scale3D = {X = s, Y = s, Z = s}}
    local a = gs:BeginDeferredActorSpawnFromClass(pc, StaticFindObject("/Script/Engine.StaticMeshActor"), place, 1, nil, 1)
    a.StaticMeshComponent:SetMobility(2)
    a.StaticMeshComponent:SetStaticMesh(m)
    a.StaticMeshComponent:SetCollisionEnabled(0)
    if r[2] then a.StaticMeshComponent:SetMaterial(0, get(r[2])) end
    gs:FinishSpawningActor(a, place, 1)
    KompShow[#KompShow + 1] = a
  else missing[#missing + 1] = i end
end
return #KompShow .. " stand, missing " .. table.concat(missing, ",")
