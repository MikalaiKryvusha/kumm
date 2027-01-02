-- [TESTED: 2027-01-02 · d54ruride72d · testcases/reports/2027-01-02_coord72.md#rider]
-- The camera of the hero as it is now: view, state, the length the state asks for, the real distance of the lens, riding or not.
local pc = controller()
local hero, man = pc:K2_GetPawn(), pc.PlayerCameraManager
local st = man.StateMachineComponent.StateMachineInstance
for _ = 1, 5 do
  if not valid(st) or st:GetFName():ToString():sub(1, 4) == "AST_" then break end
  st = st.CurrentState
end
local want = valid(st) and st.CameraSettings.ThirdPersonCameraSettingDataFar.DesiredArmLength or -1
local c, h = man:GetCameraLocation(), hero:K2_GetActorLocation()
local far = math.sqrt((c.X - h.X) ^ 2 + (c.Y - h.Y) ^ 2 + (c.Z - h.Z) ^ 2)
return ("POV %d, riding %s, state %s, asks %.0f, lens %.0f cm from him, pawn %s"):format(pc.POV, tostring(pc:IsHorseRiding()),
  valid(st) and st:GetFName():ToString() or "none", want, far, hero:GetClass():GetFName():ToString())
