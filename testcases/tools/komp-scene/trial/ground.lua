-- What does the hero stand on? One ray down through everything solid below him, by the exact shape, every thing it meets with its physical material, the first one is under the foot.
-- arg «[METRES]»: also four points this far north, east, south and west. Behind it the time of one question in microseconds, 200 asked in a row.
-- The names of the ground of Cyrodiil are /Game/Art/landscape/PM_Landscape_*, snow is PM_Landscape_Snow. Nothing moves. Asked for by KUMM bug 358. [TESTED: 2027-01-02 · d70rueyes81a to d72rusnow81c · testcases/reports/2027-01-02_coord81.md]
local hero = controller():K2_GetPawn()
local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local zero = {R = 0, G = 0, B = 0, A = 0}
local function object(w)
  if w == nil then return nil end
  local ok, o = pcall(function() return w.Get and w:Get() or w end)
  return ok and o or nil
end
local function name(o) return o and o.IsValid and o:IsValid() and o:GetFName():ToString() or "-" end
local function single(p, top, bottom)
  local hit = {}
  local ok = sys:LineTraceSingle(hero, {X = p.X, Y = p.Y, Z = p.Z + top}, {X = p.X, Y = p.Y, Z = p.Z - bottom}, 0, true, {}, 0, hit, true, zero, zero, 0.0)
  return ok, hit
end
local function said(p)
  local many = {}
  sys:LineTraceMultiForObjects(hero, {X = p.X, Y = p.Y, Z = p.Z + 50}, {X = p.X, Y = p.Y, Z = p.Z - 3000}, {0}, true, {}, 0, many, true, zero, zero, 0.0)
  local out = {}
  for _, e in ipairs(many) do
    local hit = e.get and e:get() or e
    out[#out + 1] = ("%s on %s at %.0f"):format(name(object(hit.PhysMaterial)), name(object(hit.Component)), hit.ImpactPoint.Z - p.Z)
  end
  local ok, hit = single(p, 50, 400)
  return ("first %s | all %s"):format(ok and name(object(hit.PhysMaterial)) or "nothing", #out > 0 and table.concat(out, ", ") or "nothing")
end
local p = hero:K2_GetActorLocation()
local out = {("at %.0f %.0f %.0f %s: "):format(p.X, p.Y, p.Z, hero:GetWorld():GetFName():ToString()) .. said(p)}
local far = tonumber(arg)
if far then
  for _, w in ipairs({{"north", 0, -1}, {"east", 1, 0}, {"south", 0, 1}, {"west", -1, 0}}) do
    out[#out + 1] = w[1] .. ": " .. said({X = p.X + w[2] * far * 100, Y = p.Y + w[3] * far * 100, Z = p.Z + 300})
  end
end
local start = os.clock()
for _ = 1, 200 do single(p, 50, 400) end
out[#out + 1] = ("one question %.1f microseconds"):format((os.clock() - start) * 1e6 / 200)
return table.concat(out, " ; ")
