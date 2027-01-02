-- Where the hero is and when the floor comes behind a door, frame by frame. «start X Y TOP BOTTOM [SECONDS]» in units of the game, before the press, then «read».
-- X Y is the marker of the door. Every 50 ms until SECONDS (60) are over: the height of the hero's feet, whether he falls, and the first thing a ray from TOP to BOTTOM
-- meets at the marker, its height and class. Only a change is kept: another floor, another way of moving, 50 units of height. One ray, nothing moves.
-- The answer: seconds since the start, feet, x and y, movement mode, floor at the marker.
-- [TESTED: 2027-01-02 · d64 and d65, the rear door of the lighthouse of Leyawiin · testcases/reports/2027-01-02_coord76.md#lighthouse]
local K = 1.42875
if arg == "read" then return KompFloor and table.concat(KompFloor, " ; ") or "not started" end
local x, y, top, bottom, seconds = arg:match("^start (%S+) (%S+) (%S+) (%S+)%s*(%S*)")
x, y, top, bottom, seconds = tonumber(x), tonumber(y), tonumber(top), tonumber(bottom), tonumber(seconds) or 60
local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local c = {R = 0, G = 0, B = 0, A = 0}
local rows, began, last, h = {}, os.clock(), 0, nil
local key, height = "", 1e9
KompFloor = rows
h = LoopInGameThreadAfterFrames(1, function()
  local now = os.clock()
  if now - began > seconds then return CancelDelayedAction(h) end
  if now - last < .05 then return end
  last = now
  local ok, line, mark, feet = pcall(function()
    local pc = controller()
    local hero = pc:K2_GetPawn()
    local p = hero:K2_GetActorLocation()
    local foot = (p.Z - hero.CapsuleComponent:GetScaledCapsuleHalfHeight()) / K
    local hit = {}
    local found = sys:LineTraceSingle(hero, {X = x * K, Y = -y * K, Z = top * K}, {X = x * K, Y = -y * K, Z = bottom * K}, 0, false, {}, 0, hit, true, c, c, 0.0)
    local floor = "-"
    if found == true then
      local a = hit.HitObjectHandle and hit.HitObjectHandle.Actor or hit.Actor
      a = a.Get and a:Get() or a
      floor = ("%.0f %s"):format(hit.ImpactPoint.Z / K, a:GetClass():GetFName():ToString())
    end
    local mode = hero.CharacterMovement.MovementMode
    return ("%.2f feet %.0f at %.0f %.0f mode %d floor %s"):format(now - began, foot, p.X / K, -p.Y / K, mode, floor), mode .. floor, foot
  end)
  if not ok then line, mark, feet = ("%.2f no hero"):format(now - began), "none", height end
  if mark ~= key or math.abs(feet - height) > 50 then
    key, height = mark, feet
    rows[#rows + 1] = line
  end
end)
return "watching"
