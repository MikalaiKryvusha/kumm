-- Puts the hero at every point of a list round the trunk as a load would, from a standing start, and reads where he ends.
-- «ground X Y TOP x,y x,y ...» without the tree: the ground under every point, kept in KompSweep. «run SECONDS» with the tree: one point behind the other, the
-- next one as soon as he stands outside for half a second, SECONDS at most. «read» says how far it is, and every point whose end is not on his feet outside.
local verb, rest = arg:match("^(%S+)%s*(.-)$")
local pc = controller()
local hero = pc:K2_GetPawn()
local S = _G.KompSweep
if verb == "ground" then
  local x, y, top, list = rest:match("^(%S+) (%S+) (%S+) (.+)$")
  x, y, top = tonumber(x), tonumber(y), tonumber(top)
  local ks = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
  local function ray(px, py)
    local hit = {}
    local none = {R = 0, G = 0, B = 0, A = 0}
    ks:LineTraceSingle(pc, {X = px, Y = py, Z = top}, {X = px, Y = py, Z = top - 3000}, 0, false, {}, 0, hit, true, none, none, 0)
    local h = hit.ImpactPoint and hit or hit.OutHit
    return h and h.ImpactPoint and h.ImpactPoint.Z
  end
  S = {x = x, y = y, points = {}}
  _G.KompSweep = S
  local least, most, lost = 1e9, -1e9, 0
  for a, b in list:gmatch("([%-%d%.]+),([%-%d%.]+)") do
    a, b = tonumber(a), tonumber(b)
    local z = ray(x + a, y + b)
    if z and z < top - 1 then S.points[#S.points + 1] = {a, b, z} least, most = math.min(least, z), math.max(most, z) else lost = lost + 1 end
  end
  return ("%d points, %d without ground, ground %.0f to %.0f"):format(#S.points, lost, least, most)
end
if not S then return "no ground yet" end
if verb == "run" then
  local looks = math.ceil(tonumber(rest) * 1000 / 250)
  local half = hero.CapsuleComponent:GetScaledCapsuleHalfHeight()
  S.ends, S.over = {}, false
  local i, n, calm, peak, loop = 0, 0, 2, -1e9, nil
  loop = LoopInGameThreadWithDelay(250, function()
    if S.over then CancelDelayedAction(loop) return end
    if i > 0 then
      local p, v, q = hero:K2_GetActorLocation(), hero:GetVelocity(), S.points[i]
      local far = math.sqrt((p.X - S.x) ^ 2 + (p.Y - S.y) ^ 2)
      local speed = math.sqrt(v.X ^ 2 + v.Y ^ 2 + v.Z ^ 2)
      local mode = hero.CharacterMovement.MovementMode
      peak, n = math.max(peak, p.Z), n + 1
      calm = far >= 250 and mode == 1 and speed < 5 and calm + 1 or 0
      if calm < 2 and n < looks then return end
      S.ends[i] = {far, p.Z - half - q[3], peak - half - q[3], mode, speed, n / 4}
    end
    i, n, calm, peak = i + 1, 0, 0, -1e9
    local q = S.points[i]
    if not q then S.over = true CancelDelayedAction(loop) return end
    hero.CharacterMovement:StopMovementImmediately()
    hero:K2_SetActorLocation({X = S.x + q[1], Y = S.y + q[2], Z = q[3] + half + 2}, false, {}, true)
    hero.CharacterMovement:StopMovementImmediately()
  end)
  return ("running over %d points, half %.0f"):format(#S.points, half)
end
if verb == "stop" then S.over = true return "stopped" end
local out, bad, slow, high, near = {}, 0, 0, 0, 1e9
for i, e in ipairs(S.ends or {}) do
  local q = S.points[i]
  slow, high, near = math.max(slow, e[6]), math.max(high, e[3]), math.min(near, e[1])
  -- Movement mode 1 is walking. Nearer than 250 cm he is still in the crown, more than a metre above or below his ground he is thrown, lifted or fallen.
  local wrong = e[1] < 250 or math.abs(e[2]) > 120 or e[3] > 200 or e[4] ~= 1
  if wrong then bad = bad + 1 end
  if wrong or verb == "all" then out[#out + 1] = ("(%.0f,%.0f) end %.0f cm, up %.0f, peak %.0f, mode %d, speed %.0f, %.1f s"):format(q[1], q[2], e[1], e[2], e[3], e[4], e[5], e[6]) end
end
return ("%d of %d points done, %d wrong, slowest %.1f s, highest %.0f cm, nearest end %.0f cm, over %s | "):format(#(S.ends or {}), #S.points, bad, slow, high, near, tostring(S.over)) .. table.concat(out, " | ")
