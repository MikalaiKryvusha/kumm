-- The hero runs a lap by himself and every frame is written down: HOLD FILE X,Y,Z X,Y,Z:NAME ...   for bruma_lap.py. «state» answers how far he is.
-- He stands HOLD seconds at the start, rule 7, then the forward key is held by the input of the game and the view turns to the next point, so stairs, people
-- and the camera are those of a player. A point with a name begins a stretch. Whoever does not get on for 2.5 s is set on to the next point, that counts.
if arg == "state" then return KompLap or "no lap" end
local words = {}
for w in arg:gmatch("%S+") do words[#words + 1] = w end
local hold, file, points = tonumber(words[1]), words[2], {}
for i = 3, #words do
  local x, y, z, name = words[i]:match("^(%-?%d+),(%-?%d+),(%-?%d+):?(%S*)$")
  points[#points + 1] = {X = tonumber(x), Y = tonumber(y), Z = tonumber(z), name = name ~= "" and name or nil}
end
local pc = controller()
local hero = pc:K2_GetPawn()
local sub = FindFirstOf("EnhancedInputLocalPlayerSubsystem")
local ia = StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Movement/IA_Game_Movement_MovementForward.IA_Game_Movement_MovementForward")
local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
assert(valid(hero) and valid(sub) and valid(ia) and not pc:IsMoveInputIgnored(), "no movement")
local now = os.clock      -- whole milliseconds, so the length of a frame comes from the engine
local begun, last, at, part, rows, stuck, seen, since = now(), now(), 2, points[1].name or "start", {}, 0, hero:K2_GetActorLocation(), now()
KompLap = "standing"
local h
local function finish(how)
  CancelDelayedAction(h)
  local out = io.open(file, "w")
  out:write("seconds,ms,stretch\n" .. table.concat(rows, "\n") .. "\n")
  out:close()
  KompLap = ("%s frames %d stuck %d seconds %.1f"):format(how, #rows, stuck, now() - begun)
end
h = LoopInGameThreadAfterFrames(1, function()
  local t = now()
  local dt = gs:GetWorldDeltaSeconds(pc)
  if t - last > dt + .1 then dt = t - last end      -- the engine cuts a very long frame
  last = t
  if t - begun < hold then since = t return end
  if not valid(hero) or not valid(sub) then return finish("LOST") end
  rows[#rows + 1] = ("%.4f,%.3f,%s"):format(t - begun - hold, dt * 1000, part)
  local p, goal = hero:K2_GetActorLocation(), points[at]
  local dx, dy = goal.X - p.X, goal.Y - p.Y
  if dx * dx + dy * dy < 110 * 110 then
    if goal.name then part = goal.name end
    at = at + 1
    if at > #points then return finish("done") end
    goal = points[at]
    dx, dy = goal.X - p.X, goal.Y - p.Y
  end
  if t - since > 2.5 then
    local mx, my = p.X - seen.X, p.Y - seen.Y
    if mx * mx + my * my < 120 * 120 then
      stuck = stuck + 1
      hero:K2_SetActorLocation({X = goal.X, Y = goal.Y, Z = goal.Z + 130}, false, {}, true)
    end
    seen, since = p, t
  end
  -- The view turns like a hand turns it, 220 degrees a second at most.
  local r = pc:GetControlRotation()
  local turn = (math.deg(math.atan(dy, dx)) - r.Yaw + 540) % 360 - 180
  local most = 220 * math.min(dt, .05)
  pc:SetControlRotation({Pitch = 0, Yaw = r.Yaw + math.max(-most, math.min(most, turn)), Roll = 0})
  if math.abs(turn) < 70 then sub:InjectInputVectorForAction(ia, {X = 1, Y = 0, Z = 0}, {}, {}) end
  KompLap = ("running point %d of %d, %s, stuck %d"):format(at, #points, part, stuck)
  if t - begun > hold + 240 then finish("TOO LONG") end
end)
return "lap of " .. #points .. " points"
