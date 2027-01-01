-- The star of KompTree: WAY FACE LIGHT REACH [A B C D ...]. WAY own | gold | coin | varla, the numbers go into the emissive colour or its strength.
-- Made anew at every call, the last one goes. KRINIK, 1 January 2027, 13:51: warm gold and not drowned in light.
local way, face, power, reach, rest = arg:match("(%S+) (%S+) (%S+) (%S+)(.*)")
face, power, reach = tonumber(face), tonumber(power), tonumber(reach)
local n = {}
for w in rest:gmatch("%S+") do n[#n + 1] = tonumber(w) end
for _, c in ipairs(KompStar or {}) do if valid(c) then c:K2_DestroyComponent(c) end end
KompStar = {}
local function get(path)
  local full = "/Game/Art/" .. path .. "." .. path:match("[^/]+$")
  local m = StaticFindObject(full)
  if not valid(m) then m = LoadAsset(full) end
  return m
end
local function where(x, y, z, s)
  local hy, hr = math.rad(face) / 2, math.rad(90) / 2
  return {Rotation = {X = math.cos(hy) * math.sin(hr), Y = math.sin(hy) * math.sin(hr), Z = math.sin(hy) * math.cos(hr), W = math.cos(hy) * math.cos(hr)},
          Translation = {X = x, Y = y, Z = z}, Scale3D = {X = s, Y = s, Z = s}}
end
local c = KompTree:AddComponentByClass(StaticFindObject("/Script/Engine.StaticMeshComponent"), false, where(0, 0, 1275, 5.6), false)
c:SetMobility(2)
c:SetCollisionEnabled(0)
c:SetStaticMesh(get("Environment/clutter/SM_daazurasstar"))
KompStar[1] = c
local from = {gold = "Environment/clutter/Gems/MIC_goldnugget_0", coin = "Environment/clutter/MIC_goldcoin01", varla = "Environment/dungeons/ayleidruins/Interior/MIC_arvarlastone01a"}
if from[way] then
  local m = c:CreateDynamicMaterialInstance(0, get(from[way]), FName("None"))
  if way == "gold" then m:SetVectorParameterValue(FName("UVParameters"), {R = n[1] or 1, G = n[1] or 1, B = .1, A = .5}) end
  if way == "varla" then
    for _, name in ipairs({"Silhouette_Color", "FirstLayer_ColorB", "SecondLayer_ColorB"}) do m:SetVectorParameterValue(FName(name), {R = n[1] or 1, G = n[2] or .6, B = n[3] or .2, A = 0}) end
    if n[4] then m:SetScalarParameterValue(FName("EmissiveLayers_Intensity"), n[4]) end
  end
end
if power > 0 then
  for i, y in ipairs({-60, 60}) do      -- one lamp before the star and one behind it, both faces shine
    local a = math.rad(face)
    local at = where(-math.sin(a) * y, math.cos(a) * y, 1290, 1)
    local l = KompTree:AddComponentByClass(StaticFindObject("/Script/Engine.PointLightComponent"), false, at, true)
    l:SetMobility(2)
    l:SetIntensityUnits(1)
    l:SetAttenuationRadius(reach)
    l:SetLightColor({R = 1, G = .68, B = .28, A = 1}, true)
    l:SetCastShadows(false)
    l:SetIntensity(power)
    KompTree:FinishAddComponent(l, false, at)
    KompStar[i + 1] = l
  end
end
local m = c:GetMaterial(0)
return way .. " " .. (valid(m) and m:GetFName():ToString() or "none")
