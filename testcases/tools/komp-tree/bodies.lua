-- What the hero and the people around him are for a collision: the kind of their capsule and what a default thing of ours answers to it.
local out = {}
local function say(name, p)
  local c = p.CapsuleComponent
  if not valid(c) then return name .. " no capsule" end
  return ("%s kind %s profile %s on %s r %.0f"):format(name, tostring(c:GetCollisionObjectType()), c:GetCollisionProfileName():ToString(), tostring(c:GetCollisionEnabled()), c:GetScaledCapsuleRadius())
end
local hero = controller():K2_GetPawn()
out[1] = say("hero", hero)
local n = 0
for _, p in ipairs(FindAllOf("VPairedCharacter") or {}) do
  if valid(p) and not p.bHidden and p:GetAddress() ~= hero:GetAddress() and n < 4 then
    n = n + 1
    local ok, s = pcall(say, p:GetFName():ToString(), p)
    out[#out + 1] = ok and s or "fault"
  end
end
for _, k in ipairs({"KompTree", "KompGifts"}) do
  local a = _G[k]
  if a and valid(a) then
    local seen = {}
    for _, c in ipairs(a:K2_GetComponentsByClass(StaticFindObject("/Script/Engine.StaticMeshComponent"))) do
      c = c.get and c:get() or c
      local s = ("%s/%s"):format(c:GetCollisionProfileName():ToString(), tostring(c:GetCollisionEnabled()))
      seen[s] = (seen[s] or 0) + 1
    end
    for s, m in pairs(seen) do out[#out + 1] = k .. " " .. s .. " x" .. m end
  end
end
return table.concat(out, " | ")
