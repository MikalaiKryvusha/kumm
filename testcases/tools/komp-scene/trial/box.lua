-- The words and the buttons of the open question. [TESTED: 2027-01-01 · d35rupace57b · testcases/reports/2027-01-01_coord57.md]
local m = FindFirstOf("VMessageMenuViewModel")
if not valid(m) then return "no box" end
local out = {m:GetMessage():ToString()}
m.ButtonsText:ForEach(function(_, e) out[#out + 1] = e:get():ToString() end)
return table.concat(out, " | ")
