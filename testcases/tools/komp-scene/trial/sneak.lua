-- arg «names»: the input actions about sneaking. arg «press»: presses the sneak action of the game once. Always answers whether the hero sneaks now.
-- One key press on request, nothing stays behind. [TESTED: 2026-12-31 · d26rubeast53a, down and up again · testcases/reports/2026-12-31_coord53.md]
local pc = controller()
local h = pc:K2_GetPawn()
local out, action = {}, nil
for _, a in ipairs(FindAllOf("InputAction") or {}) do
  if valid(a) then
    local n = a:GetFName():ToString()
    if n:lower():find("sneak") or n:lower():find("crouch") then
      out[#out + 1] = n
      if n:find("^IA_Game") then action = a end
    end
  end
end
if arg == "press" then
  assert(action, "no sneak action of the game")
  local sub = FindFirstOf("EnhancedInputLocalPlayerSubsystem")
  assert(valid(sub) and not pc:IsMoveInputIgnored(), "no input")
  sub:InjectInputVectorForAction(action, {X = 1, Y = 0, Z = 0}, {}, {})
end
return table.concat(out, " ") .. " | crouched " .. tostring(h.bIsCrouched)
