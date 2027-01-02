-- Turns the hero to a point of the placed thing arg (number in hex) that a ray from his eye really meets. For a thing with gaps, a rope ladder, a grate, a knot behind a
-- stone: `near` and look_at aim at its middle, and there is a hole with the wall behind it. 15 by 25 rays over its bounds, water left out, the point with the most hits
-- around it wins. One question, one turn. The answer: how many rays met it and where, or what stands before it.
-- [TESTED: 2027-01-02 · d68ruladders77d, the ropes of Leyawiin · testcases/reports/2027-01-02_coord77.md#ladders]
local K, want = 1.42875, tonumber(arg, 16)
local sys, colour = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary"), {R = 0, G = 0, B = 0, A = 0}
local pc = controller()
local hero, eye = pc:K2_GetPawn(), pc.PlayerCameraManager:GetCameraLocation()
local thing
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  if valid(r) and tonumber(r.FormIDInstance) == want and not r:GetOwner().bHidden then thing = r:GetOwner() end
end
if not thing then return "no such thing here" end
local wet, o, e = {}, {}, {}
for _, w in ipairs(FindAllOf("VWaterVolume") or {}) do wet[#wet + 1] = w end
thing:GetActorBounds(false, o, e, false)
o, e = o.Origin or o, e.BoxExtent or e
local flat = math.sqrt((o.X - eye.X) ^ 2 + (o.Y - eye.Y) ^ 2)
local sx, sy = -(o.Y - eye.Y) / flat, (o.X - eye.X) / flat      -- along the thing, across the view
local wide, before, hits, name = math.max(e.X, e.Y), {}, {}, thing:GetFName():ToString()
local function point(i, j) return {X = o.X + sx * wide * i / 7, Y = o.Y + sy * wide * i / 7, Z = o.Z + e.Z * j / 12} end
for i = -7, 7 do
  for j = -12, 12 do
    local p, hit = point(i, j), {}
    local to = {X = eye.X + (p.X - eye.X) * 1.6, Y = eye.Y + (p.Y - eye.Y) * 1.6, Z = eye.Z + (p.Z - eye.Z) * 1.6}
    if sys:LineTraceSingle(hero, {X = eye.X, Y = eye.Y, Z = eye.Z}, to, 0, true, wet, 0, hit, true, colour, colour, 0.0) == true then
      local c = hit.Component and hit.Component:Get()
      local a = c and c:GetOwner()
      local n = a and a:GetFName():ToString() or "?"
      if n == name then
        local d = math.sqrt((hit.ImpactPoint.X - eye.X) ^ 2 + (hit.ImpactPoint.Y - eye.Y) ^ 2 + (hit.ImpactPoint.Z - eye.Z) ^ 2)
        hits[i .. ":" .. j] = {i = i, j = j, d = d}
      else before[n] = (before[n] or 0) + 1 end
    end
  end
end
local best, most, count = nil, -1000, 0
for _, h in pairs(hits) do
  count = count + 1
  local around = -h.d / 100                                        -- a near one wins among equals
  for a = -1, 1 do for b = -1, 1 do if hits[(h.i + a) .. ":" .. (h.j + b)] then around = around + 1 end end end
  if around > most then best, most = h, around end
end
if not best then
  local first, n = "nothing", 0
  for k, v in pairs(before) do if v > n then first, n = k, v end end
  return "hidden behind " .. first
end
local p = point(best.i, best.j)
local dx, dy, dz = p.X - eye.X, p.Y - eye.Y, p.Z - eye.Z
pc:SetControlRotation({Pitch = math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy))), Yaw = math.deg(math.atan(dy, dx)), Roll = 0})
return string.format("%d rays, %.0f cm away at %.0f %.0f %.0f", count, best.d, p.X / K, -p.Y / K, p.Z / K)
