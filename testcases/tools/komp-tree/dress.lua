-- Dresses KompTree by the table of dress_make.py. Trial of the mod's own way. arg: STAR WARM GARLAND(0|1) FLAMES(0|1) STARYAW
-- Trigger: once for a world. Everything is made once, nothing runs afterwards.
local STAR, WARM, LINE, FIRE, FACE = arg:match("(%S+) (%S+) (%S+) (%S+) (%S+)")
local BIG = 1.45
STAR, WARM, FACE = tonumber(STAR), tonumber(WARM), tonumber(FACE)
local began = os.clock()
--TABLE--
local A, O = "Environment/dungeons/ayleidruins/interior/", "Environment/dungeons/fortruins/exterior/ruinstonesexterior/"
local GLOW = "Environment/dungeons/ayleidruins/Interior/MIC_arvarlastone01a"
local SIGN = O .. "MIC_Fortruins_Ruinstonesexterior_RuneStones_"
-- mesh, scale, how far its middle hangs under the branch, its roll in degrees, material
local KINDS = {
  {"Environment/oblivion/sigil/SM_sigilstonecore01", 1.55, 24, 0},
  {O .. "SM_runestoneext01glyph01", .112, 36, 0},
  {O .. "SM_runestoneext01glyph01", .112, 36, 0, SIGN .. "Doom"},
  {O .. "SM_runestoneext01glyph01", .112, 36, 0, SIGN .. "Hestra"},
  {O .. "SM_runestoneext01glyph01", .112, 36, 0, SIGN .. "Reman"},
  {"Environment/clutter/SM_soulgemlesser01", 2.3, 34, 90},
  {"Environment/clutter/SM_soulgemblack", 2.3, 34, 90},
  {A .. "SM_arvarlastone01", 1.15, 34, 0},
  {A .. "SM_arwelkyditem01", 1.15, 50, 0},
  {"Environment/clutter/SM_se32welkydstoneghostly", 1.1, 48, 0},
  {A .. "SM_argreatwelkydstoneitem01", .68, 24, 90},
  {"Environment/clutter/Gems/SM_diamondflawless", 5, 22, 0},
}
local function get(path)
  local full = "/Game/Art/" .. path .. "." .. path:match("[^/]+$")
  local m = StaticFindObject(full)
  if not valid(m) then m = LoadAsset(full) end
  return m
end
local one = {Rotation = {X = 0, Y = 0, Z = 0, W = 1}, Translation = {X = 0, Y = 0, Z = 0}, Scale3D = {X = 1, Y = 1, Z = 1}}
local ISM = StaticFindObject("/Script/Engine.InstancedStaticMeshComponent")
local function copies(path, material)
  local c = KompTree:AddComponentByClass(ISM, false, one, false)
  c:SetMobility(2)
  c:SetCollisionEnabled(0)
  c:SetStaticMesh(get(path))
  if material then c:SetMaterial(0, get(material)) end
  return c
end
local function turn(yaw, roll)
  local hy, hr = math.rad(yaw) / 2, math.rad(roll) / 2
  return {X = math.cos(hy) * math.sin(hr), Y = math.sin(hy) * math.sin(hr), Z = math.sin(hy) * math.cos(hr), W = math.cos(hy) * math.cos(hr)}
end
local function add(c, x, y, z, s, q) c:AddInstance({Rotation = q, Translation = {X = x, Y = y, Z = z}, Scale3D = {X = s, Y = s, Z = s}}, false) end
local SMC = StaticFindObject("/Script/Engine.StaticMeshComponent")
local function single(path, material, x, y, z, s, q)
  local c = KompTree:AddComponentByClass(SMC, false, {Rotation = q, Translation = {X = x, Y = y, Z = z}, Scale3D = {X = s, Y = s, Z = s}}, false)
  c:SetMobility(2)
  c:SetCollisionEnabled(0)
  c:SetStaticMesh(get(path))
  if material then c:SetMaterial(0, get(material)) end
end
local BALLS, ball = {"Environment/oblivion/sigil/SM_sigilstonecore01", "Environment/clutter/magesguild/SM_davaerminorb", "Environment/clutter/magesguild/SM_sivilusstone"}, 0
for _, p in ipairs(PLACES) do
  local k = KINDS[p[1]]
  if p[1] == 1 then
    ball = ball % 3 + 1
    k = {BALLS[ball], 18.5 / get(BALLS[ball]):GetBounds().BoxExtent.Z, k[3], 0}
  end
  single(k[1], k[5], p[2] * .99, p[3] * .99, p[4] - k[3] * BIG, k[2] * BIG, turn(p[5], k[4]))
end
local stand = copies("Environment/lights/SM_candlefat01")
local flame, flames = get("FX/Environment/NS_Static_Candle_01"), 0
local nia = StaticFindObject("/Script/Niagara.Default__NiagaraFunctionLibrary")
for _, p in ipairs(CANDLES) do
  local x, y, z, s = p[1] * .94, p[2] * .94, p[3] - 1, 1.5
  add(stand, x, y, z, s, one.Rotation)
  if FIRE == "1" then
    local f = nia:SpawnSystemAttached(flame, KompTree.RootComponent, FName("None"), {X = x, Y = y, Z = z + 20 * s}, {Pitch = 0, Yaw = 0, Roll = 0}, 0, true, true, 0, true)
    if valid(f) then flames = flames + 1 f:SetRelativeScale3D({X = s, Y = s, Z = s}) end
  end
end
if LINE == "1" then
  local c = copies("Environment/clutter/Gems/SM_pearlflawless", GLOW)
  local s = 3.4 / get("Environment/clutter/Gems/SM_pearlflawless"):GetBounds().BoxExtent.Z
  for _, p in ipairs(GARLAND) do add(c, p[1], p[2], p[3], s, one.Rotation) end
end
local star = copies("Environment/clutter/SM_daazurasstar", GLOW)
add(star, -6, 0, 1275, 5.6, turn(FACE, 90))
local function light(x, y, z, r, g, b, power, far)
  local place = {Rotation = one.Rotation, Translation = {X = x, Y = y, Z = z}, Scale3D = one.Scale3D}
  local l = KompTree:AddComponentByClass(StaticFindObject("/Script/Engine.PointLightComponent"), false, place, true)
  l:SetMobility(2)
  l:SetIntensityUnits(1)
  l:SetAttenuationRadius(far)
  l:SetLightColor({R = r, G = g, B = b, A = 1}, true)
  l:SetCastShadows(false)
  l:SetIntensity(power)
  KompTree:FinishAddComponent(l, false, place)
end
light(-6, 0, 1300, .80, .76, 1, STAR, 1500)
for i, p in ipairs({{250, 40, 380}, {-90, 260, 420}, {-240, -90, 380}, {90, -260, 430}, {130, 130, 700}, {-130, -130, 720}, {20, -60, 950}}) do
  light(p[1], p[2], p[3], 1, .60, .26, i > 6 and WARM * .5 or WARM, 620)
end
return ("places %d candles %d flames %d garland %s, %.1f ms"):format(#PLACES, #CANDLES, flames, LINE, (os.clock() - began) * 1000)
