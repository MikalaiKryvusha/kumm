-- A whole Christmas tree in the open game, the trial of the mod's own way. table.lua stands in the place of the line TABLE, join.py puts it there.
-- arg: X Y Z or g, TURN, and words: noflames nolights bare top=HEIGHT of the rays s=SIZE sink=CM of the trunk below the ground,
-- glow=R G B STRENGTH of the small lights, single: every thing a component of its own. «clear» takes the tree away. Keeps the actor in KompTree.
-- Trigger: once for a world. Everything is made once, nothing runs afterwards.
--TABLE--
if KompTree and valid(KompTree) then KompTree:K2_DestroyActor() end
KompTree = nil
if arg:match("^clear") then return "cleared" end
local X, Y, Z, TURN, WORDS = arg:match("(%S+) (%S+) (%S+) (%S+)(.*)")
X, Y, TURN = tonumber(X), tonumber(Y), tonumber(TURN)
local function word(name, other) return tonumber(WORDS:match(" " .. name .. "=(%S+)") or other) end
local function said(w) return WORDS:find(w, 1, true) ~= nil end
local S = word("s", 1)
local began = os.clock()
local pc = controller()
local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
local ks = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local lib = StaticFindObject("/Script/Engine.Default__KismetMaterialLibrary")
if Z == "g" then
  local hit, top = {}, word("top", 60000)
  ks:LineTraceSingle(pc, {X = X, Y = Y, Z = top}, {X = X, Y = Y, Z = top - 6000}, 0, false, {}, 0, hit, true, {R=0,G=0,B=0,A=0}, {R=0,G=0,B=0,A=0}, 0)
  local p = hit.ImpactPoint or (hit.OutHit and hit.OutHit.ImpactPoint)
  Z = p and p.Z
else Z = tonumber(Z) end
if not Z then return "no ground" end
local FOOT = Z
Z = Z - word("sink", 0)

local function get(path)
  local full = (path:sub(1, 1) == "/" and "" or "/Game/Art/") .. path .. "." .. path:match("[^/]+$")
  local m = StaticFindObject(full)
  if not valid(m) then m = LoadAsset(full) end
  return m
end
local function quat(yaw, roll)
  local hy, hr = math.rad(yaw) / 2, math.rad(roll or 0) / 2
  return {X = math.cos(hy) * math.sin(hr), Y = math.sin(hy) * math.sin(hr), Z = math.sin(hy) * math.cos(hr), W = math.cos(hy) * math.cos(hr)}
end
local function place(x, y, z, s, q) return {Rotation = q or quat(0), Translation = {X = x, Y = y, Z = z}, Scale3D = {X = s, Y = s, Z = s}} end
local function piece(path, u, v, du, dv)
  local m = lib:CreateDynamicMaterialInstance(pc, get(path), FName("None"), 0)
  m:SetVectorParameterValue(FName("UVParameters"), {R = u, G = v, B = du, A = dv})
  return m
end
local E = "Environment/"
local AYL = E .. "dungeons/ayleidruins/interior/"
local GOLD = piece(E .. "clutter/Gems/MIC_goldnugget_0", .03, .03, .1, .5)
-- mesh, how long it is against the half of a ball, its roll, many copies in one component, material. The order of SHARE in dress_make.py.
local KINDS = {
  {E .. "oblivion/sigil/SM_sigilstonecore01", 1, 0, false}, {E .. "clutter/magesguild/SM_davaerminorb", 1, 0, false}, {E .. "clutter/magesguild/SM_sivilusstone", 1, 0, false},
  {"/Engine/BasicShapes/Sphere", 1, 0, true, GOLD},
  {E .. "clutter/SM_soulgemlesser01", 2.1, 90, false}, {E .. "clutter/SM_soulgemblack", 2.1, 90, false},
  {AYL .. "SM_arvarlastone01", 1.9, 0, false}, {AYL .. "SM_arwelkyditem01", 1.9, 0, false},
}

local foot = place(X, Y, Z, S, quat(TURN))
local a = gs:BeginDeferredActorSpawnFromClass(pc, StaticFindObject("/Script/Engine.StaticMeshActor"), foot, 1, nil, 1)
a.StaticMeshComponent:SetMobility(2)
gs:FinishSpawningActor(a, foot, 1)
KompTree = a
local SMC, ISM = StaticFindObject("/Script/Engine.StaticMeshComponent"), StaticFindObject("/Script/Engine.InstancedStaticMeshComponent")
local function component(class, mesh, where, material, solid)
  local c = a:AddComponentByClass(class, false, where, false)
  c:SetMobility(2)
  if not solid then c:SetCollisionEnabled(0) end
  c:SetStaticMesh(mesh)
  if material then c:SetMaterial(0, material) end
  return c
end
-- The middle of the trunk of the mesh lies 5 and 3 cm beside its origin.
local spruce = get("Foliage/Tree/SM_TreeEastHemlockSnow")
for i, p in ipairs(COPIES) do
  local c, s = math.cos(math.rad(p[1])), math.sin(math.rad(p[1]))
  component(SMC, spruce, place((5 * c - 3 * s) * p[2], (5 * s + 3 * c) * p[2], p[3], p[2], quat(p[1])), nil, i == 1)
end
if said("bare") then return ("bare tree at %.0f %.0f %.0f"):format(X, Y, FOOT) end

local one, rows = place(0, 0, 0, 1), {}
for _, k in ipairs(KINDS) do
  k.mesh = get(k[1])
  local b = k.mesh:GetBounds()
  k.size, k.mid = math.max(b.BoxExtent.X, b.BoxExtent.Y, b.BoxExtent.Z), k[3] == 0 and b.Origin.Z or 0
end
for _, p in ipairs(PLACES) do
  local k = KINDS[p[1]]
  local s = p[6] * k[2] / k.size
  local where = place(p[2], p[3], p[4] - k.mid * s, s, quat(p[5], k[3]))
  if k[4] and not said("single") then
    if not rows[k] then rows[k] = component(ISM, k.mesh, one, k[5]) end
    rows[k]:AddInstance(where, false)
  else component(SMC, k.mesh, where, k[5]) end
end
local stand = component(ISM, get(E .. "lights/SM_candlefat01"), one)
local flame, flames = get("FX/Environment/NS_Static_Candle_01"), 0
local nia = StaticFindObject("/Script/Niagara.Default__NiagaraFunctionLibrary")
for _, p in ipairs(CANDLES) do
  local x, y, z, s = p[1], p[2], p[3], 1.5
  stand:AddInstance(place(x, y, z, s), false)
  if not said("noflames") then
    local f = nia:SpawnSystemAttached(flame, a.RootComponent, FName("None"), {X = x, Y = y, Z = z + 20 * s}, {Pitch = 0, Yaw = 0, Roll = 0}, 0, true, true, 0, true)
    if valid(f) then flames = flames + 1 f:SetRelativeScale3D({X = s, Y = s, Z = s}) end
  end
end
local glow = E .. "dungeons/ayleidruins/Interior/MIC_arvarlastone01a"
local r, g, b, strength = WORDS:match("glow=(%S+) (%S+) (%S+) (%S+)")
if r then      -- M_Prop_Crystal shines by the colours of its two layers and of its edge
  local m = lib:CreateDynamicMaterialInstance(pc, get(glow), FName("None"), 0)
  for _, name in ipairs({"Silhouette_Color", "FirstLayer_ColorB", "SecondLayer_ColorB"}) do m:SetVectorParameterValue(FName(name), {R = tonumber(r), G = tonumber(g), B = tonumber(b), A = 0}) end
  m:SetScalarParameterValue(FName("EmissiveLayers_Intensity"), tonumber(strength))
  glow = m
else glow = get(glow) end
local pearl = get(E .. "clutter/Gems/SM_pearlflawless")
local line, half = component(ISM, pearl, one, glow), pearl:GetBounds().BoxExtent.Z
for _, p in ipairs(GARLAND) do line:AddInstance(place(p[1], p[2], p[3], 2.8 / half), false) end
for _, p in ipairs(SPARKS) do line:AddInstance(place(p[1], p[2], p[3], 1.7 / half), false) end
if not said("nolights") then
  for i, p in ipairs({{250, 40, 400}, {-90, 260, 440}, {-240, -90, 400}, {90, -260, 450}, {170, 150, 720}, {-170, -150, 740}, {110, -130, 960}, {-110, 130, 980}}) do
    local where = place(p[1], p[2], p[3], 1)
    local l = a:AddComponentByClass(StaticFindObject("/Script/Engine.PointLightComponent"), false, where, true)
    l:SetMobility(2)
    l:SetIntensityUnits(1)
    l:SetAttenuationRadius(620)
    l:SetLightColor({R = 1, G = .64, B = .30, A = 1}, true)
    l:SetCastShadows(false)
    l:SetIntensity(i > 6 and 14 or 26)
    a:FinishAddComponent(l, false, where)
  end
end
return ("tree at %.0f %.0f %.0f, hanging %d candles %d flames %d, %.1f ms"):format(X, Y, FOOT, #PLACES, #CANDLES, flames, (os.clock() - began) * 1000)
