-- Many cameras by one operation: STEP;X Y Z TX TY TZ;X Y Z TX TY TZ;...  Each stands STEP milliseconds and looks at its T.
-- Z as g170 is 170 cm above the ground, the ray begins 9 m above the target. The hero stays visible, or the breath of everybody stops. tour.py films it.
local pc = controller()
local ks = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local views, step = {}, nil
for part in arg:gmatch("[^;]+") do
  if not step then step = tonumber(part) else
    local x, y, z, tx, ty, tz = part:match("(%S+) (%S+) (%S+) (%S+) (%S+) (%S+)")
    x, y, tx, ty, tz = tonumber(x), tonumber(y), tonumber(tx), tonumber(ty), tonumber(tz)
    local up = z:match("^g(.+)")
    if up then
      local hit = {}
      ks:LineTraceSingle(pc, {X = x, Y = y, Z = tz + 900}, {X = x, Y = y, Z = tz - 4000}, 0, false, {}, 0, hit, true, {R=0,G=0,B=0,A=0}, {R=0,G=0,B=0,A=0}, 0)
      local p = hit.ImpactPoint or (hit.OutHit and hit.OutHit.ImpactPoint)
      z = (p and p.Z or tz) + tonumber(up)
    else z = tonumber(z) end
    local dx, dy, dz = tx - x, ty - y, tz - z
    views[#views + 1] = ("%.0f %.0f %.0f %.1f %.1f"):format(x, y, z, math.deg(math.atan(dy, dx)), math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy))))
  end
end
local hero = pc:K2_GetPawn()
local hidden = hero.bHidden
local function look(v) actions.wcam(v) hero:SetActorHiddenInGame(hidden) end
for i, v in ipairs(views) do ExecuteInGameThreadWithDelay(1 + (i - 1) * step, function() look(v) end) end
return #views .. " views: " .. table.concat(views, "; ")
