-- The presents under the tree, the trial: X Y of the trunk, TOP for the rays. Keeps them in KompGifts. «clear» takes them away. Models alone, nothing opens.
if KompGifts and valid(KompGifts) then KompGifts:K2_DestroyActor() end
KompGifts = nil
if arg == "clear" then return "cleared" end
local X, Y, T = arg:match("(%S+) (%S+) (%S+)")
X, Y, T = tonumber(X), tonumber(Y), tonumber(T)
local began = os.clock()
local C, CUBE, CONE, BALL = "Environment/clutter/", "/Engine/BasicShapes/Cube", "/Engine/BasicShapes/Cone", "/Engine/BasicShapes/Sphere"
local function get(path)
  local full = (path:sub(1, 1) == "/" and "" or "/Game/Art/") .. path .. "." .. path:match("[^/]+$")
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
local base = tonumber(arg:match("foot=(%S+)")) or ground(X, Y + 60)
local heights = {}
local function mul(a, b) return {
  X = a.W * b.X + a.X * b.W + a.Y * b.Z - a.Z * b.Y, Y = a.W * b.Y - a.X * b.Z + a.Y * b.W + a.Z * b.X,
  Z = a.W * b.Z + a.X * b.Y - a.Y * b.X + a.Z * b.W, W = a.W * b.W - a.X * b.X - a.Y * b.Y - a.Z * b.Z} end
local function about(axis, deg) local h = math.rad(deg) / 2 return {X = axis == "x" and math.sin(h) or 0, Y = axis == "y" and math.sin(h) or 0, Z = axis == "z" and math.sin(h) or 0, W = math.cos(h)} end
local one = {Rotation = about("z", 0), Translation = {X = X, Y = Y, Z = base}, Scale3D = {X = 1, Y = 1, Z = 1}}
local a = gs:BeginDeferredActorSpawnFromClass(pc, StaticFindObject("/Script/Engine.StaticMeshActor"), one, 1, nil, 1)
a.StaticMeshComponent:SetMobility(2)
gs:FinishSpawningActor(a, one, 1)
KompGifts = a
local SMC = StaticFindObject("/Script/Engine.StaticMeshComponent")
local function put(mesh, x, y, z, q, sx, sy, sz, paint, solid)
  local c = a:AddComponentByClass(SMC, false, {Rotation = q, Translation = {X = x, Y = y, Z = z}, Scale3D = {X = sx, Y = sy, Z = sz}}, false)
  c:SetMobility(2)
  if not solid then c:SetCollisionEnabled(0) end
  c:SetStaticMesh(get(mesh))
  if paint then c:SetMaterial(0, paint) end
  return c
end
-- A clean piece of a cloth of the game: how wide and high the piece is and where it begins, in parts of its picture. A tint does nothing here,
-- M_BaseMaterial takes it only from an instance that was cooked with it. A tiny piece gives one plain colour.
local lib = StaticFindObject("/Script/Engine.Default__KismetMaterialLibrary")
local function paint(path, u, v, du, dv)
  local m = lib:CreateDynamicMaterialInstance(pc, get(path), FName("None"), 0)
  m:SetVectorParameterValue(FName("UVParameters"), {R = u, G = v, B = du, A = dv})
  return m
end
local I, R = "Environment/Architecture/", "Environment/clutter/castleinterior/"
-- A face of the cube of the engine reads the picture from its beginning to both sides, so a piece lies left and right of where it begins.
local WRAP = {
  paint(C .. "MIC_clothbolt01", .45, .31, .5, .66), paint(C .. "MIC_clothbolt02", .2, .2, .24, .62), paint(R .. "leyawiincastleinterior/MIC_leyawiinrugend01", .45, .22, .5, .31),
  paint(I .. "castle/MIC_castlebanner01", .1, .04, .5, .93), paint(I .. "chorrol/interior/MIC_chorrolfguildcarpet01", .1, .15, .18, .68), paint(C .. "MIC_clothbolt05", .35, .25, .5, .62),
}
local BAND = {paint(C .. "Gems/MIC_goldnugget_0", .03, .03, .1, .5), paint(I .. "chorrol/interior/MIC_chorrolfguildcarpet01", .02, .02, .18, .7), paint(C .. "MIC_clothbolt05", .05, .05, .3, .5)}
--GIFTS--
for _, p in ipairs(BOXES) do
  local x, y, q, w, d, h = p[1], p[2], about("z", p[3]), p[4], p[5], p[6]
  local z = ground(X + x, Y + y) - base - (p[6] < 27 and 0 or 1)
  heights[#heights + 1] = ("%.0f"):format(z)
  put(CUBE, x, y, z + h / 2, q, w / 100, d / 100, h / 100, WRAP[p[7]], true)
  local band = BAND[p[8]]
  put(CUBE, x, y, z + h / 2, q, w * 1.02 / 100, .09 + d * .0004, h * 1.02 / 100, band)
  put(CUBE, x, y, z + h / 2, q, .09 + w * .0004, d * 1.02 / 100, h * 1.02 / 100, band)
  -- The bow: two cones with their points together, flat, a knot between them and two short ends.
  local top, size = z + h * 1.01, math.min(w, d) / 100
  for side = -1, 1, 2 do
    local ax, ay = math.cos(math.rad(p[3] + 45)) * side, math.sin(math.rad(p[3] + 45)) * side
    put(CONE, x + ax * 15 * size, y + ay * 15 * size, top + 8 * size, mul(about("z", p[3] + 45), about("y", -side * 78)), .17 * size, .26 * size, .30 * size, band)
    local bx, by = math.cos(math.rad(p[3] - 45)) * side, math.sin(math.rad(p[3] - 45)) * side
    put(CUBE, x + bx * 15 * size, y + by * 15 * size, top + 2 * size, mul(about("z", p[3] - 45), about("y", side * 6)), .30 * size, .09 * size, .012, band)
  end
  put(BALL, x, y, top + 6 * size, q, .11 * size, .11 * size, .11 * size, band)
end
local MESH = {orderedchest = C .. "orderedchest/SM_orderedchest", jewel = "Environment/furniture/middleclass/SM_middlechestjewelry", upper = C .. "upperclass/SM_upperchest01"}
for _, p in ipairs(CHESTS) do
  local mesh = MESH[p[1]]
  local m = get(mesh)
  local b = m:GetBounds()
  local z = ground(X + p[2], Y + p[3]) - base - (b.Origin.Z - b.BoxExtent.Z) * p[5] - 1
  heights[#heights + 1] = ("c%.0f"):format(z)
  put(mesh, p[2], p[3], z, about("z", p[4]), p[5], p[5], p[5], nil, true)
end
return ("presents %d chests %d, %.1f ms, heights %s"):format(#BOXES, #CHESTS, (os.clock() - began) * 1000, table.concat(heights, " "))
