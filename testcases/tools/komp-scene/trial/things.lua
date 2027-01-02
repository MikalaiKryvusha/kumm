-- The placed things round the hero: arg «METRES [PATTERN]», every reference nearer than METRES whose class name fits PATTERN, the nearest first, at most 40.
-- class, number of the reference, distance and height in cm against his feet, hidden or not. «twins METRES» names every number that two visible actors carry,
-- what a load or a return must never leave behind. One walk over the references of the world, for a question and not for a loop.
local verb, pattern = tostring(arg):match("^(%S+)%s*(.*)$")
local reach = tonumber(verb == "twins" and pattern or verb) * 100
local hero = controller():K2_GetPawn()
local at = hero:K2_GetActorLocation()
local floor = at.Z - hero.CapsuleComponent:GetScaledCapsuleHalfHeight()
local rows, seen, twins = {}, {}, {}
for _, r in ipairs(FindAllOf("VTESObjectRefComponent") or {}) do
  local a = valid(r) and r:GetOwner()
  if valid(a) and a:GetAddress() ~= hero:GetAddress() then
    local p = a:K2_GetActorLocation()
    local d = math.sqrt((p.X - at.X) ^ 2 + (p.Y - at.Y) ^ 2)
    if d <= reach then
      local name, ref = a:GetClass():GetFName():ToString(), ("%08X"):format(tonumber(r.FormIDInstance))
      if ref == "00000000" then      -- a part of a prefab, no thing of the old engine
      elseif verb == "twins" then
        if not a.bHidden then
          if seen[ref] then twins[#twins + 1] = ref .. " " .. name end
          seen[ref] = true
          rows[#rows + 1] = ref
        end
      elseif name:lower():find(pattern:lower()) then
        rows[#rows + 1] = {d, ("%s %s %.0f cm, up %.0f%s"):format(name, ref, d, p.Z - floor, a.bHidden and ", hidden" or "")}
      end
    end
  end
end
if verb == "twins" then return ("%d visible things, %d twice | "):format(#rows, #twins) .. table.concat(twins, " | ") end
table.sort(rows, function(x, y) return x[1] < y[1] end)
local out = {}
for i = 1, math.min(40, #rows) do out[i] = rows[i][2] end
return #rows .. " things | " .. table.concat(out, " | ")
