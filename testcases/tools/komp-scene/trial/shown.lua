-- Things of one plugin by reference, arg its number in the order, 6C. One shown and the rest hidden is right, more than one shown or none shown is wrong. [TESTED: 2027-01-01 · d35rupace57a · testcases/reports/2027-01-01_coord57.md]
local shown, hidden = {}, {}
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  if valid(r) then
    local a, id = r:GetOwner(), tonumber(r.FormIDInstance) or 0
    if valid(a) and math.floor(id / 16777216) % 256 == tonumber(arg, 16) then
      local t = a.bHidden and hidden or shown
      t[id] = (t[id] or 0) + 1
    end
  end
end
local one, more, none, sample = 0, 0, 0, {}
for id, n in pairs(shown) do if n == 1 then one = one + 1 else more = more + 1 if #sample < 6 then sample[#sample + 1] = string.format("%08X x%d", id, n) end end end
for id in pairs(hidden) do if not shown[id] then none = none + 1 end end
return ("one shown %d, more than one shown %d, none shown %d %s"):format(one, more, none, table.concat(sample, " "))
