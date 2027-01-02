-- A photo studio in any room of the game, for portraits of its people. An idea of KRINIK, 2 January 2027. arg:
--   open [KEY FILL RIM]     three soft lamps round the point 150 cm before the hero, in candelas: key from the left front, fill from the right front, rim from behind
--   light KEY FILL RIM      other strengths for the same lamps, 0 puts one out
--   warm KEY FILL RIM       their colour in kelvin
--   pose                    the nearest visible person is put on the point and turned to the camera
--   still                   a second later: it freezes, and its nose decides where camera and lamps stand
--   face DISTANCE [SIDE UP AIM]   the camera before the face, centimetres
--   look [DISTANCE]         the sitter turns eyes and head to the lens as in a talk, 60 cm before the eyes. Between pose and still, it needs a second of life
--   look off                no person is told where to look any more
--   mood KIND STRENGTH      the emotion of a talk: happy, sad, anger, fear, disgust, surprise, neutral. Between pose and still, two seconds of life
--   away [DISTANCE]         the hero leaves the sitter, 700 cm, and the head comes up. Behind open, for the whole series
--   level DISTANCE [DOWN]   the camera at the height of the eyes straight before the face, DOWN cm lower for more of the chest
--   gaze DISTANCE           the camera stands on the line of sight of the two eyes, behind still
--   lens DEGREES            the angle of the camera, 0 gives back the 78 of the stand, for every face behind it. Nearer than 40 cm the game dissolves a body before the camera, a narrow lens brings it near
--   dark                    the lamps of the room go out, ours alone are left. «dark off» lights them again
--   backdrop [BEHIND GLOW KELVIN]   a plain wall 250 cm behind the sitter with a lamp of its own, 0 leaves it black
--   low KEY [SIDE ANGLE UP SHARE]   the light of a portrait photographer: one big lamp ANGLE degrees from the nose on the far SIDE of the camera, 1 or -1, UP cm above
--                           the eyes, SHARE of it as fill beside the camera, no rim. Behind still
--   quarter DISTANCE [ANGLE DOWN ACROSS]   the camera ANGLE degrees beside the nose at the height of the eyes, DOWN cm lower, the face ACROSS cm out of the middle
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
-- The head of a person: its part, the middle between the eyes and the way they look.
local function eyes_of(who)
  for _, e in ipairs(who:K2_GetComponentsByClass(StaticFindObject("/Script/Engine.SkeletalMeshComponent"))) do
    local part = e.get and e:get() or e
    if valid(part) and part:GetFName():ToString() == "Head Component" and part:DoesSocketExist(FName("FACIAL_L_Eye")) then   -- hair and lashes carry the same bones and an animation of their own
      local mid, way = {X = 0, Y = 0, Z = 0}, {X = 0, Y = 0, Z = 0}
      for _, bone in ipairs({"FACIAL_L_Eye", "FACIAL_R_Eye"}) do
        local p, r = part:GetSocketLocation(FName(bone)), part:GetSocketRotation(FName(bone))
        local P, Y, R = math.rad(r.Pitch), math.rad(r.Yaw), math.rad(r.Roll)
        local cp, sp, cy, sy, cr, sr = math.cos(P), math.sin(P), math.cos(Y), math.sin(Y), math.cos(R), math.sin(R)
        mid.X, mid.Y, mid.Z = mid.X + p.X / 2, mid.Y + p.Y / 2, mid.Z + p.Z / 2
        way.X, way.Y, way.Z = way.X - cr * sp * cy - sr * sy, way.Y + cy * sr - cr * sp * sy, way.Z + cr * cp   -- the Z axis of the bone, so it is on every person
      end
      local n = math.sqrt(way.X ^ 2 + way.Y ^ 2 + way.Z ^ 2)
      return part, mid, {X = way.X / n, Y = way.Y / n, Z = way.Z / n}
    end
  end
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
    for _, tip in ipairs({"FACIAL_C_NoseTip", "facial_c_skin_nosetip_jnt"}) do
      if valid(part) and not nose and part:DoesSocketExist(FName(tip)) then nose = part:GetSocketLocation(FName(tip)) end
    end
  end
  if nose then
    local x, y = nose.X - head.X, nose.Y - head.Y
    local n = math.sqrt(x * x + y * y)
    st.front = {X = x / n, Y = y / n}
    st.face = nose
  else st.face = head end
  place()
  return who:GetFName():ToString() .. " sits" .. (KOMP_MOOD and ", mood written " .. KOMP_MOOD.seen .. " times" or "")
elseif what == "face" then
  local p, f = st.sitter.Mesh:GetSocketLocation(FName("head")), st.front
  local far, side, up, aim = a or 60, b or 0, c or 0, d or 2
  local x, y, z = p.X + f.X * far - f.Y * side, p.Y + f.Y * far + f.X * side, p.Z + up
  local dx, dy, dz = p.X - x, p.Y - y, p.Z + aim - z
  local hidden = hero.bHidden
  local moved = actions.wcam(("%.1f %.1f %.1f %.2f %.2f"):format(x, y, z, math.deg(math.atan(dy, dx)), math.deg(math.atan(dz, math.sqrt(dx * dx + dy * dy)))))
  if st.lens and valid(KompPhotoCam) then KompPhotoCam.CameraComponent.FieldOfView = st.lens end   -- wcam puts 78 at every move
  hero:SetActorHiddenInGame(true)
  return tostring(moved) .. " hero was hidden " .. tostring(hidden)
elseif what == "look" then
  if arg:find("off", 1, true) then KOMP_GAZE = nil return "nobody is told where to look" end
  local part, mid = eyes_of(st.sitter)
  if not part then return "no eyes of a person" end
  local far = a or 60
  KOMP_GAZE = {anim = part:GetAnimInstance():GetAddress(), seen = 0, at = {X = mid.X + st.front.X * far, Y = mid.Y + st.front.Y * far, Z = mid.Z}}
  if not KOMP_GAZE_HOOK then
    -- ABP_HumanoidHead copies target and switch of the head in BlueprintUpdateAnimation, AimHead. Behind it both are ours for this one person, the pose comes later.
    KOMP_GAZE_HOOK = RegisterHook("/Game/Dev/AnimationBlueprints/ABP_HumanoidHead.ABP_HumanoidHead_C:BlueprintUpdateAnimation", function(self)
      local g = KOMP_GAZE
      if not g then return end
      local anim = self:get()
      if anim:GetAddress() ~= g.anim then return end
      anim.CanAim = true
      anim.AimTarget = g.at
      g.seen = g.seen + 1
    end) or true
  end
  return ("looks at %.0f %.0f %.0f"):format(KOMP_GAZE.at.X, KOMP_GAZE.at.Y, KOMP_GAZE.at.Z)
elseif what == "mood" then
  -- The emotion of a talk. The person puts her own back on every frame, so ours is written behind her tick and before the face is computed, for this one sitter.
  local part = eyes_of(st.sitter)
  local word = (arg:match("^mood%s+(%a+)") or ""):lower()
  local kind, all = nil, {}
  StaticFindObject("/Script/Altar.EDialogueEmotion"):ForEachName(function(n, v)
    local short = n:ToString():match("([^:]+)$")
    all[#all + 1] = short .. "=" .. tostring(v)
    if short:lower() == word then kind = v end
  end)
  if not part or not kind then return "no eyes of a person or no such mood: " .. table.concat(all, " ") end
  KOMP_MOOD = {who = st.sitter:GetAddress(), part = part, kind = kind, value = b or 30, seen = 0}
  if not KOMP_MOOD_HOOK then
    KOMP_MOOD_HOOK = RegisterHook("/Game/Dev/NPCs/BP_Generic_NPC.BP_Generic_NPC_C:ReceiveTick", function(self)
      local m = KOMP_MOOD
      if not m or self:get():GetAddress() ~= m.who or not valid(m.part) then return end
      m.part.CurrentEmotion.Emotion = m.kind
      m.part.CurrentEmotion.Value = m.value
      m.seen = m.seen + 1
    end) or true
  end
  return ("mood %s %.0f of %s"):format(word, KOMP_MOOD.value, table.concat(all, " "))
elseif what == "away" then
  -- People follow the hero with the head, to the middle of the body: at 150 cm they look 30 degrees down, at 700 cm 6.
  local far = a or 700
  hero:K2_SetActorLocation({X = st.point.X + st.front.X * far, Y = st.point.Y + st.front.Y * far, Z = hero:K2_GetActorLocation().Z + (b or 0)}, false, {}, true)
  return "the hero stands " .. far .. " cm away"
elseif what == "level" then
  -- The camera at the height of the eyes, straight before the face, never from above or below.
  local _, mid, way = eyes_of(st.sitter)
  if not mid then return "no eyes of a person" end
  local far = a or 60
  local moved = actions.wcam(("%.2f %.2f %.2f %.3f 0"):format(mid.X + st.front.X * far, mid.Y + st.front.Y * far, mid.Z - (b or 0), math.deg(math.atan(-st.front.Y, -st.front.X))))
  if st.lens and valid(KompPhotoCam) then KompPhotoCam.CameraComponent.FieldOfView = st.lens end
  hero:SetActorHiddenInGame(true)
  return ("%s, the eyes look %.1f up and %.1f aside"):format(tostring(moved), math.deg(math.asin(way.Z)), math.deg(math.atan(way.Y, way.X)) - math.deg(math.atan(st.front.Y, st.front.X)))
elseif what == "gaze" then
  local _, mid, way = eyes_of(st.sitter)
  if not mid then return "no eyes of a person" end
  local far = a or 60
  local moved = actions.wcam(("%.2f %.2f %.2f %.3f %.3f"):format(mid.X + way.X * far, mid.Y + way.Y * far, mid.Z + way.Z * far, math.deg(math.atan(-way.Y, -way.X)), math.deg(math.asin(-way.Z))))
  if st.lens and valid(KompPhotoCam) then KompPhotoCam.CameraComponent.FieldOfView = st.lens end
  hero:SetActorHiddenInGame(true)
  return ("%s, the eyes look %.1f up and %.1f aside of the face, told %s times"):format(tostring(moved), math.deg(math.asin(way.Z)),
    math.deg(math.atan(way.Y, way.X)) - math.deg(math.atan(st.front.Y, st.front.X)), KOMP_GAZE and KOMP_GAZE.seen or 0)
elseif what == "lens" then
  st.lens = (a or 0) > 0 and a or nil
  return "lens " .. tostring(st.lens or 78) .. " from the next face on"
elseif what == "dark" then
  -- Only the lamps of this room that burn now are remembered, each once.
  st.out = st.out or {}
  if arg:find("off", 1, true) then
    for _, l in ipairs(st.out) do if valid(l) then l:SetVisibility(true, false) end end
    local n = #st.out
    st.out = nil
    return n .. " lamps burn again"
  end
  local ours = {}
  each(function(lamp) ours[lamp.LightComponent:GetAddress()] = true end)
  if valid(st.glow) then ours[st.glow.LightComponent:GetAddress()] = true end
  for _, class in ipairs({"PointLightComponent", "SpotLightComponent", "RectLightComponent", "SkyLightComponent", "DirectionalLightComponent"}) do
    for _, l in ipairs(FindAllOf(class) or {}) do
      if valid(l) and not ours[l:GetAddress()] and l.bVisible then l:SetVisibility(false, false) st.out[#st.out + 1] = l end
    end
  end
  return #st.out .. " lamps are out"
elseif what == "backdrop" then
  local lib = StaticFindObject("/Script/Engine.Default__GameplayStatics")
  local far, glow, kelvin = a or 250, b or 0, c or 3200
  local f, p = st.front, st.face
  local yaw = math.deg(math.atan(f.Y, f.X))
  if not valid(st.wall) then
    local at = {Translation = p, Rotation = {X = 0, Y = 0, Z = 0, W = 1}, Scale3D = {X = .05, Y = 9, Z = 6}}
    st.wall = lib:BeginDeferredActorSpawnFromClass(hero, StaticFindObject("/Script/Engine.StaticMeshActor"), at, 1, nil, 1)
    st.wall.StaticMeshComponent:SetMobility(2)
    lib:FinishSpawningActor(st.wall, at, 1)
    LoadAsset("/Engine/BasicShapes/Cube")
    st.wall.StaticMeshComponent:SetStaticMesh(StaticFindObject("/Engine/BasicShapes/Cube.Cube"))
    st.wall:SetActorEnableCollision(false)
  end
  st.wall:K2_SetActorLocationAndRotation({X = p.X - f.X * far, Y = p.Y - f.Y * far, Z = p.Z}, {Pitch = 0, Yaw = yaw, Roll = 0}, false, {}, true)
  st.wall:SetActorScale3D({X = .05, Y = 9, Z = 6})
  if not valid(st.glow) then
    local at = {Translation = p, Rotation = {X = 0, Y = 0, Z = 0, W = 1}, Scale3D = {X = 1, Y = 1, Z = 1}}
    st.glow = lib:BeginDeferredActorSpawnFromClass(hero, StaticFindObject("/Script/Engine.SpotLight"), at, 1, nil, 1)
    lib:FinishSpawningActor(st.glow, at, 1)
    local l = st.glow.LightComponent
    l:SetMobility(2) l:SetIntensityUnits(1) l:SetAttenuationRadius(600) l:SetUseTemperature(true) l:SetOuterConeAngle(62) l:SetInnerConeAngle(5)
  end
  -- The lamp of the wall stands low behind the back of the sitter and looks at the wall, a soft halo round the shoulders.
  st.glow:K2_SetActorLocationAndRotation({X = p.X - f.X * 60, Y = p.Y - f.Y * 60, Z = p.Z - 45}, {Pitch = 8, Yaw = yaw + 180, Roll = 0}, false, {}, true)
  st.glow.LightComponent:SetIntensity(glow)
  st.glow.LightComponent:SetTemperature(kelvin)
  return ("backdrop %.0f cm behind, glow %.1f at %.0f K"):format(far, glow, kelvin)
elseif what == "low" then
  local words = {}
  for w in arg:gmatch("%S+") do words[#words + 1] = tonumber(w) end
  local key, side, angle, up, share = words[1] or 20, words[2] or 1, words[3] or 40, words[4] or 35, words[5] or .04
  local f, p = st.front, st.face
  local function stand(lamp, turn, far, high, size)
    local t = math.rad(turn)
    local dx, dy = f.X * math.cos(t) - f.Y * math.sin(t), f.Y * math.cos(t) + f.X * math.sin(t)
    lamp:K2_SetActorLocationAndRotation({X = p.X + dx * far, Y = p.Y + dy * far, Z = p.Z + high},
      {Pitch = -math.deg(math.atan(high, far)), Yaw = math.deg(math.atan(-dy, -dx)), Roll = 0}, false, {}, true)
    lamp.LightComponent:SetSourceWidth(size) lamp.LightComponent:SetSourceHeight(size)
  end
  stand(st.key, side * angle, 110, up, 80)
  stand(st.fill, -side * 45, 160, 0, 120)
  lit(key, key * share, 0)
  return ("one lamp %.1f at %d degrees, fill %.2f"):format(key, side * angle, key * share)
elseif what == "quarter" then
  local words = {}
  for w in arg:gmatch("%S+") do words[#words + 1] = tonumber(w) end
  local _, mid = eyes_of(st.sitter)
  if not mid then return "no eyes of a person" end
  local far, t, down, across = words[1] or 150, math.rad(words[2] or -35), words[3] or 0, words[4] or 0
  local f = st.front
  local dx, dy = f.X * math.cos(t) - f.Y * math.sin(t), f.Y * math.cos(t) + f.X * math.sin(t)
  -- The camera moves sideways with its own axis, so the lines stay straight and the face goes to the third of the picture.
  local moved = actions.wcam(("%.2f %.2f %.2f %.3f 0"):format(mid.X + dx * far - dy * across, mid.Y + dy * far + dx * across, mid.Z - down, math.deg(math.atan(-dy, -dx))))
  if st.lens and valid(KompPhotoCam) then KompPhotoCam.CameraComponent.FieldOfView = st.lens end
  hero:SetActorHiddenInGame(true)
  return tostring(moved) .. " a quarter beside the nose"
elseif what == "next" then
  if valid(st.sitter) then st.sitter:SetActorHiddenInGame(true) st.sitter:K2_SetActorLocation({X = st.point.X, Y = st.point.Y, Z = st.point.Z - 1500}, false, {}, true) end
  st.sitter = nil
elseif what == "close" then
  each(function(lamp) lamp:K2_DestroyActor() end)
  if valid(st.wall) then st.wall:K2_DestroyActor() end
  if valid(st.glow) then st.glow:K2_DestroyActor() end
  KOMP_STUDIO = {}
else return "no such word" end
local said = {}
each(function(lamp, i) said[#said + 1] = names[i] .. " " .. ("%.1f"):format(lamp.LightComponent.Intensity) end)
return what .. " " .. table.concat(said, " ")
