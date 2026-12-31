-- One arrow of the hero at the creature with this number: «FF000812 1.5», the second number lifts the aim in degrees. Draws the bow for 2.2 s, all by the
-- player's own Attack. The answer comes at once, the arrow flies three seconds later. [TESTED: 2026-12-31 · d30rucand55a, a wolf hit three times · testcases/reports/2026-12-31_coord55.md]
local want, lift = arg:match("^(%x+) (%S+)$")
lift = tonumber(lift)
local pc = controller()
local input = FindFirstOf("EnhancedInputLocalPlayerSubsystem")
local attack = StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Attack.IA_Game_Combat_Attack")
assert(valid(input) and valid(attack), "no input")
local target
for _, a in ipairs(FindAllOf("VPairedPawn") or {}) do
  local v = valid(a) and a.ActorValuesPairingComponent
  local ref = valid(v) and v.ObjectRefComponent
  if valid(ref) and string.format("%08X", tonumber(ref.FormIDInstance) or 0) == want then target = a break end
end
assert(target, "nobody of this number")
local began = os.clock()
local h
h = LoopInGameThreadAfterFrames(1, function()
  local t = os.clock() - began
  if t > 3.2 or not valid(pc) or not valid(target) then CancelDelayedAction(h) return end
  local c, p = pc.PlayerCameraManager:GetCameraLocation(), target:K2_GetActorLocation()
  local x, y, z = p.X - c.X, p.Y - c.Y, p.Z - c.Z
  pc:SetControlRotation({Pitch = math.deg(math.atan(z, math.sqrt(x * x + y * y))) + lift, Yaw = math.deg(math.atan(y, x)), Roll = 0})
  if t > 0.3 and t < 2.5 then input:InjectInputVectorForAction(attack, {X = 1, Y = 0, Z = 0}, {}, {}) end
end)
return "drawing at " .. want
