-- How far everything lies below an eye that looks straight down: X Y TOP FOV FOLDER CUT CUT ...   One picture for every CUT, CUT.exr in FOLDER, red is the
-- depth in centimetres. CUT is a height of the world: what is higher is left out, so the lower branches show too. Up in the picture is +x, right is +y.
-- The picture shows the real needles, a ray of the engine meets the trunk alone, and a flat camera gets the plain copy of the mesh, so it is an eye.
-- KRINIK on 1 January 2027, 14:57: no candle hangs in the air, its foot sinks into a branch.
local words = {}
for w in arg:gmatch("%S+") do words[#words + 1] = w end
local X, Y, T, FOV, folder = tonumber(words[1]), tonumber(words[2]), tonumber(words[3]), tonumber(words[4]), words[5]
local pc = controller()
local krl = StaticFindObject("/Script/Engine.Default__KismetRenderingLibrary")
local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
if KompEye and valid(KompEye) then KompEye:K2_DestroyActor() end
local where = {Rotation = {X = 0, Y = math.sin(math.rad(45)), Z = 0, W = math.cos(math.rad(45))}, Translation = {X = X, Y = Y, Z = T}, Scale3D = {X = 1, Y = 1, Z = 1}}
local eye = gs:BeginDeferredActorSpawnFromClass(pc, StaticFindObject("/Script/Engine.SceneCapture2D"), where, 1, nil, 1)
local c = eye.CaptureComponent2D
local rt = krl:CreateRenderTarget2D(pc, 2048, 2048, 6, {R = 0, G = 0, B = 0, A = 1}, false, false)
c.bCaptureEveryFrame = false
c.bCaptureOnMovement = false
c.FOVAngle = FOV
c.CaptureSource = 4
c.TextureTarget = rt
c.bOverride_CustomNearClippingPlane = true
gs:FinishSpawningActor(eye, where, 1)
for i = 6, #words do
  c.CustomNearClippingPlane = T - tonumber(words[i])
  c:CaptureScene()
  krl:ExportRenderTarget(pc, rt, folder, words[i] .. ".exr")
end
eye:K2_DestroyActor()
return ("pictures %d from %.0f %.0f %.0f"):format(#words - 5, X, Y, T)
