-- A camera before the face of one living thing. ID|hero DISTANCE SIDE HEIGHT AIMSIDE AIMHEIGHT, centimetres, from its mouth, in its own axes: front, right, up.
-- The hero stays visible, or the breath of everybody stops. Returns where the camera stands.
local who, far, side, up, aside, aup, rest = arg:match("(%S+) (%S+) (%S+) (%S+) (%S+) (%S+)(.*)")
local afront = tonumber(rest) or 0
far, side, up, aside, aup = tonumber(far), tonumber(side), tonumber(up), tonumber(aside), tonumber(aup)
local hero = controller():K2_GetPawn()
local best
if who == "hero" then best = hero else
  for _, a in ipairs(FindAllOf("VPairedPawn") or {}) do
    if valid(a) and not a.bHidden and valid(a.ActorValuesPairingComponent) then
      local o = a.ActorValuesPairingComponent.ObjectRefComponent
      if valid(o) and ("%08X"):format(o.FormIDInstance) == who then best = a end
    end
  end
end
if not best then return "nobody" end
local bone
for _, k in ipairs({"head", "facial_c_skin_nosetip_jnt", "mouthStart_M", "Head_M"}) do
  if best.Mesh:DoesSocketExist(FName(k)) then bone = k break end
end
local p = best.Mesh:GetSocketLocation(FName(bone))
local f = best:GetActorForwardVector()
local function at(a, b, c) return p.X + f.X * a - f.Y * b, p.Y + f.Y * a + f.X * b, p.Z + c end
local x, y, z = at(far, side, up)
local tx, ty, tz = at(afront, aside, aup)
local dx, dy, dz = tx - x, ty - y, tz - z
local said = ("%.0f %.0f %.0f %.1f %.1f"):format(x, y, z, math.deg(math.atan(dy, dx)), math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy))))
local hidden = hero.bHidden
local moved = actions.wcam(said)
hero:SetActorHiddenInGame(hidden)
return best:GetFName():ToString() .. " bone " .. bone .. " cam " .. said .. " " .. tostring(moved) .. " hidden " .. tostring(hero.bHidden) .. " pov " .. tostring(controller().POV)
