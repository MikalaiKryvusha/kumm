-- A photo studio in any room of the game, for portraits of its people. An idea of KRINIK, 2 January 2027. arg:
--   open [KEY FILL RIM]     three soft lamps round the point 150 cm before the hero, in candelas: key from the left front, fill from the right front, rim from behind
--   light KEY FILL RIM      other strengths for the same lamps, 0 puts one out
--   warm KEY FILL RIM       their colour in kelvin
--   pose                    the nearest visible person is put on the point and turned to the camera
--   still                   a second later: it freezes, and its nose decides where camera and lamps stand
--   face DISTANCE [SIDE UP AIM]   the camera before the face, centimetres
--   next                    this person leaves the picture, for the next one
--   close                   the lamps go out and away
-- The lamps are rectangles of 60 cm, the kind a photographer calls a soft box. Nothing is written into the save. [TESTED: 2027-01-02 · d70rueyes81a to d72rusnow81c · testcases/reports/2027-01-02_coord81.md]
local what, a, b, c, d = arg:match("^(%S+)%s*(%S*)%s*(%S*)%s*(%S*)%s*(%S*)")
a, b, c, d = tonumber(a), tonumber(b), tonumber(c), tonumber(d)
KOMP_STUDIO = KOMP_STUDIO or {}
local st = KOMP_STUDIO
local pc = controller()
local hero = pc:K2_GetPawn()
local names = {"key", "fill", "rim"}
local function each(fn) for i, n in ipairs(names) do if valid(st[n]) then fn(st[n], i) end end end
local function place()
  -- Lamps stand in the axes of the sitter: front, right, up from the face.
  local spots = {{110, -90, 45}, {120, 100, 5}, {-100, 60, 60}}
  each(function(lamp, i)
    local s, f, p = spots[i], st.front, st.face
    local x, y, z = p.X + f.X * s[1] - f.Y * s[2], p.Y + f.Y * s[1] + f.X * s[2], p.Z + s[3]
    local dx, dy, dz = p.X - x, p.Y - y, p.Z - z
    lamp:K2_SetActorLocationAndRotation({X = x, Y = y, Z = z},
      {Pitch = math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy))), Yaw = math.deg(math.atan(dy, dx)), Roll = 0}, false, {}, true)
  end)
end
local function lit(k, f, r)
  local want = {k, f, r}
  each(function(lamp, i) if want[i] then lamp.LightComponent:SetIntensity(want[i]) end end)
end
local function nearest()
  local h, near, best = st.point or hero:K2_GetActorLocation(), 1e18, nil
  for _, p in ipairs(FindAllOf("VPairedCharacter") or {}) do
    if valid(p) and p:GetAddress() ~= hero:GetAddress() and not p.bHidden and not p:GetClass():GetFName():ToString():find("InventoryPlayer", 1, true) then
      local q = p:K2_GetActorLocation()
      local far = (q.X - h.X) ^ 2 + (q.Y - h.Y) ^ 2 + (q.Z - h.Z) ^ 2
      if far < near then best, near = p, far end
    end
  end
  return best
end
if what == "open" then
  local p, f = hero:K2_GetActorLocation(), hero:GetActorForwardVector()
  st.point = {X = p.X + 150 * f.X, Y = p.Y + 150 * f.Y, Z = p.Z}
  st.front = {X = -f.X, Y = -f.Y}                -- the sitter looks back at the hero
  st.face = {X = st.point.X, Y = st.point.Y, Z = p.Z + 75}
  local lib = StaticFindObject("/Script/Engine.Default__GameplayStatics")
  local class = StaticFindObject("/Script/Engine.RectLight")
  for _, n in ipairs(names) do
    if not valid(st[n]) then
      local at = {Translation = st.face, Rotation = {X = 0, Y = 0, Z = 0, W = 1}, Scale3D = {X = 1, Y = 1, Z = 1}}
      local lamp = lib:BeginDeferredActorSpawnFromClass(hero, class, at, 1, nil, 1)
      lib:FinishSpawningActor(lamp, at, 1)
      local light = lamp.LightComponent
      light:SetMobility(2)
      light:SetIntensityUnits(1)                  -- candelas
      light:SetSourceWidth(60) light:SetSourceHeight(60)
      light:SetAttenuationRadius(700)
      light:SetUseTemperature(true)
      light:SetCastShadows(true)
      st[n] = lamp
    end
  end
  lit(a or 8, b or 2.5, c or 6)
  place()
elseif what == "light" then lit(a, b, c)
elseif what == "warm" then
  local want = {a, b, c}
  each(function(lamp, i) if want[i] then lamp.LightComponent:SetTemperature(want[i]) end end)
elseif what == "pose" then
  local who = nearest()
  if not who then return "nobody" end
  who:K2_SetActorLocationAndRotation({X = st.point.X, Y = st.point.Y, Z = who:K2_GetActorLocation().Z},
    {Pitch = 0, Yaw = math.deg(math.atan(st.front.Y, st.front.X)), Roll = 0}, false, {}, true)
  who.CustomTimeDilation = 1
  st.sitter = who
  return who:GetFName():ToString() .. " turns, still in a second"
elseif what == "still" then
  -- A frozen person is not drawn anew, so the turn comes first and the frost a second behind it.
  local who = st.sitter
  who.CustomTimeDilation = 0
  -- The nose tells where a face looks, the heading of the actor does not: a body turns behind it in its own time.
  local head, nose = who.Mesh:GetSocketLocation(FName("head")), nil
  for _, e in ipairs(who:K2_GetComponentsByClass(StaticFindObject("/Script/Engine.SkeletalMeshComponent"))) do
    local part = e.get and e:get() or e
    if valid(part) and not nose and part:DoesSocketExist(FName("facial_c_skin_nosetip_jnt")) then nose = part:GetSocketLocation(FName("facial_c_skin_nosetip_jnt")) end
  end
  if nose then
    local x, y = nose.X - head.X, nose.Y - head.Y
    local n = math.sqrt(x * x + y * y)
    st.front = {X = x / n, Y = y / n}
    st.face = nose
  else st.face = head end
  place()
  return who:GetFName():ToString() .. " sits"
elseif what == "face" then
  local p, f = st.sitter.Mesh:GetSocketLocation(FName("head")), st.front
  local far, side, up, aim = a or 60, b or 0, c or 0, d or 2
  local x, y, z = p.X + f.X * far - f.Y * side, p.Y + f.Y * far + f.X * side, p.Z + up
  local dx, dy, dz = p.X - x, p.Y - y, p.Z + aim - z
  local hidden = hero.bHidden
  local moved = actions.wcam(("%.1f %.1f %.1f %.2f %.2f"):format(x, y, z, math.deg(math.atan(dy, dx)), math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy)))))
  hero:SetActorHiddenInGame(true)
  return tostring(moved) .. " hero was hidden " .. tostring(hidden)
elseif what == "next" then
  if valid(st.sitter) then st.sitter:SetActorHiddenInGame(true) st.sitter:K2_SetActorLocation({X = st.point.X, Y = st.point.Y, Z = st.point.Z - 1500}, false, {}, true) end
  st.sitter = nil
elseif what == "close" then
  each(function(lamp) lamp:K2_DestroyActor() end)
  KOMP_STUDIO = {}
else return "no such word" end
local said = {}
each(function(lamp, i) said[#said + 1] = names[i] .. " " .. ("%.1f"):format(lamp.LightComponent.Intensity) end)
return what .. " " .. table.concat(said, " ")
