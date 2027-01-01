-- A wall of cloths: X Y Z of its upper left corner, then materials below /Game/Art/Environment/, eight in a row, 110 cm each, facing +Y. «clear» takes it away.
for _, a in ipairs(KompShow or {}) do if valid(a) then a:K2_DestroyActor() end end
KompShow = {}
if arg == "clear" then return "cleared" end
local X, Y, Z, rest = arg:match("(%S+) (%S+) (%S+) (.+)")
X, Y, Z = tonumber(X), tonumber(Y), tonumber(Z)
local function get(full)
  local m = StaticFindObject(full)
  if not valid(m) then m = LoadAsset(full) end
  return m
end
local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
local i, missing = 0, {}
for path in rest:gmatch("%S+") do
  local m = get("/Game/Art/Environment/" .. path .. "." .. path:match("[^/]+$"))
  if valid(m) then
    local where = {Rotation = {X = 0, Y = 0, Z = 0, W = 1}, Translation = {X = X + 110 * (i % 8), Y = Y, Z = Z - 110 * math.floor(i / 8)}, Scale3D = {X = 1, Y = .02, Z = 1}}
    local a = gs:BeginDeferredActorSpawnFromClass(controller(), StaticFindObject("/Script/Engine.StaticMeshActor"), where, 1, nil, 1)
    a.StaticMeshComponent:SetMobility(2)
    a.StaticMeshComponent:SetStaticMesh(get("/Engine/BasicShapes/Cube.Cube"))
    a.StaticMeshComponent:SetMaterial(0, m)
    a.StaticMeshComponent:SetCollisionEnabled(0)
    gs:FinishSpawningActor(a, where, 1)
    KompShow[#KompShow + 1] = a
  else missing[#missing + 1] = path end
  i = i + 1
end
return #KompShow .. " cloths, missing " .. table.concat(missing, ",")
