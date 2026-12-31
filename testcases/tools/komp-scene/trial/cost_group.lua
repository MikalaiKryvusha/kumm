-- One group of things of one plugin: «6F BP_Class|* tick0|tick1|hide|show». The class is a piece of the name of the engine class or of the blueprint, * is everything. [TESTED: 2027-01-01 · d30ruheart55a, d32rubarrel55a, d30rucand55a · testcases/reports/2026-12-31_coord55.md]
local top, class, act = arg:match("^(%x+) (%S+) (%S+)$")
top = tonumber(top, 16)
local n, parts = 0, 0
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  if valid(r) and math.floor((tonumber(r.FormIDInstance) or 0) / 16777216) % 256 == top then
    local a = r:GetOwner()
    if valid(a) then
      local hit, c = class == "*", a:GetClass()
      while not hit and valid(c) do hit = c:GetFName():ToString():find(class, 1, true) ~= nil c = c:GetSuperStruct() end
      if hit then
        n = n + 1
        if act == "hide" or act == "show" then a:SetActorHiddenInGame(act == "hide")
        else
          a:SetActorTickEnabled(act == "tick1")
          for _, p in ipairs(a:K2_GetComponentsByClass(StaticFindObject("/Script/Engine.ActorComponent")) or {}) do
            local q = p.get and p:get() or p
            if valid(q) then q:SetComponentTickEnabled(act == "tick1") parts = parts + 1 end
          end
        end
      end
    end
  end
end
return n .. " things, " .. parts .. " parts, " .. act
