-- A tree of our own for a look: MESH X Y Z YAW SCALE [clear]. Z is found by a ray to the ground when it is «g». Keeps the actor in KompTree.
local mesh, x, y, z, yaw, scale = arg:match("(%S+) (%S+) (%S+) (%S+) (%S+) (%S+)")
x, y, yaw, scale = tonumber(x), tonumber(y), tonumber(yaw), tonumber(scale)
if KompTree and valid(KompTree) then KompTree:K2_DestroyActor() end
KompTree = nil
if mesh == "clear" then return "cleared" end
local pc = controller()
local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
local ks = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
if z == "g" then
  local hit = {}
  local top = tonumber(arg:match("top=(%S+)") or 60000)
  local ok = ks:LineTraceSingle(pc, {X = x, Y = y, Z = top}, {X = x, Y = y, Z = 20000}, 0, false, {}, 0, hit, true, {R=0,G=0,B=0,A=0}, {R=0,G=0,B=0,A=0}, 0)
  local p = hit.ImpactPoint or (hit.OutHit and hit.OutHit.ImpactPoint)
  if not p then return "no ground " .. tostring(ok) end
  z = p.Z
else z = tonumber(z) end
local full = "/Game/Art/Foliage/Tree/" .. mesh .. "." .. mesh
local m = StaticFindObject(full)
if not valid(m) then m = LoadAsset(full) end
local half = math.rad(yaw) / 2
local place = {Rotation = {X = 0, Y = 0, Z = math.sin(half), W = math.cos(half)}, Translation = {X = x, Y = y, Z = z}, Scale3D = {X = scale, Y = scale, Z = scale}}
local a = gs:BeginDeferredActorSpawnFromClass(pc, StaticFindObject("/Script/Engine.StaticMeshActor"), place, 1, nil, 1)
a.StaticMeshComponent:SetMobility(2)
a.StaticMeshComponent:SetStaticMesh(m)
gs:FinishSpawningActor(a, place, 1)
KompTree = a
return ("tree %s at %.0f %.0f %.0f"):format(mesh, x, y, z)
