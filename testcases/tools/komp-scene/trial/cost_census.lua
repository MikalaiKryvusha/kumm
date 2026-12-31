-- Who stands in the loaded world: placed things by the plugin of their number and by the engine class under their blueprint, how many tick. One pass for one question. [TESTED: 2027-01-01 · d30ruheart55a, d32rubarrel55a, d30rucand55a · testcases/reports/2026-12-31_coord55.md]
local by, ticks, total, sup = {}, {}, 0, {}
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  if valid(r) then
    local a = r:GetOwner()
    if valid(a) then
      total = total + 1
      local top = math.floor((tonumber(r.FormIDInstance) or 0) / 16777216) % 256
      local c = a:GetClass()
      local key = c:GetAddress()
      if not sup[key] then
        local n = c
        while valid(n) and n:GetFName():ToString():sub(1, 3) == "BP_" do n = n:GetSuperStruct() end
        sup[key] = valid(n) and n:GetFName():ToString() or "?"
      end
      local k = string.format("%02X %s", top, sup[key])
      by[k] = (by[k] or 0) + 1
      if a:IsActorTickEnabled() then ticks[k] = (ticks[k] or 0) + 1 end
    end
  end
end
local rows = {}
for k, n in pairs(by) do rows[#rows + 1] = {k, n, ticks[k] or 0} end
table.sort(rows, function(x, y) return x[2] > y[2] end)
local out = {"all " .. total}
for i = 1, math.min(#rows, 34) do out[#out + 1] = rows[i][1] .. " " .. rows[i][2] .. " tick " .. rows[i][3] end
return table.concat(out, " ; ")
