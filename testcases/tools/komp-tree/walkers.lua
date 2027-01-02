-- Who walks by the tree, and how near. arg: «start X Y METRES» looks twice a second at every creature within METRES of the trunk, «read» gives for each one
-- the record, the samples, the least distance to the trunk, the longest time it stood on one spot, where it is now, «cells» the ground walked on within
-- 5 m as pairs of 20 cm cells, «paths R» the way within 12 m of everyone who came nearer than R cm, a point for a look, «stop» ends it. The path is kept in _G.KompWalk of the remote, nothing stays in the game.
local verb, rest = arg:match("^(%S+)%s*(.-)$")
local W = _G.KompWalk
if verb == "start" then
  local x, y, reach = rest:match("^(%S+) (%S+) (%S+)$")
  if W then W.over = true end
  W = {x = tonumber(x), y = tonumber(y), reach = tonumber(reach) * 100, who = {}, cells = {}, looks = 0, began = os.clock()}
  _G.KompWalk = W
  local mine, loop = W, nil
  loop = LoopInGameThreadWithDelay(500, function()
    if mine.over then CancelDelayedAction(loop) return end
    local hero = controller():K2_GetPawn()
    mine.looks = mine.looks + 1
    for _, a in ipairs(FindAllOf("VPairedPawn") or {}) do
      if valid(a) and a:GetAddress() ~= hero:GetAddress() and not a.bHidden and not a:GetFName():ToString():find("InventoryPlayer") then      -- the doll of the inventory is nobody
        local p = a:K2_GetActorLocation()
        local dx, dy = p.X - mine.x, p.Y - mine.y
        local d = math.sqrt(dx * dx + dy * dy)
        local key = a:GetFName():ToString()
        local one = mine.who[key]
        if d <= mine.reach then
          if not one then one = {n = 0, near = d, still = 0, longest = 0, px = p.X, py = p.Y} mine.who[key] = one end
          one.n, one.near, one.d, one.x, one.y = one.n + 1, math.min(one.near, d), d, p.X, p.Y
          if (p.X - one.px) ^ 2 + (p.Y - one.py) ^ 2 < 900 then one.still = one.still + 1 else one.still, one.px, one.py = 0, p.X, p.Y end
          one.longest = math.max(one.longest, one.still)
          one.way = one.way or {}
          if d < 1200 and (one.still == 0 or #one.way == 0) then one.way[#one.way + 1] = ("%.0f,%.0f"):format(dx, dy) end
          -- The whole way since the last look, a runner makes two metres in between.
          local lx, ly = one.lx or dx, one.ly or dy
          local far = math.sqrt((dx - lx) ^ 2 + (dy - ly) ^ 2)
          for k = 0, far < 400 and math.ceil(far / 10) or 0 do
            local t = far < 400 and far > 0 and k * 10 / far or 1
            local x, y = lx + (dx - lx) * math.min(t, 1), ly + (dy - ly) * math.min(t, 1)
            if x * x + y * y < 250000 then mine.cells[math.floor(x / 20) .. "," .. math.floor(y / 20)] = true end
          end
          one.lx, one.ly = dx, dy
        elseif one then
          one.d = d
        end
      end
    end
  end)
  return "looking"
end
if not W then return "not started" end
if verb == "stop" then W.over = true return "stopped after " .. W.looks end
if verb == "cells" then
  local out = {}
  for k in pairs(W.cells) do out[#out + 1] = k end
  return #out .. " cells " .. table.concat(out, " ")
end
if verb == "paths" then
  local out = {}
  for name, o in pairs(W.who) do
    if o.near < tonumber(rest) then
      out[#out + 1] = ("%s near %.0f: %s"):format(name:gsub("^BP_", ""):gsub("_C_%d+$", ""), o.near, table.concat(o.way or {}, " "))
    end
  end
  return #out .. " came near | " .. table.concat(out, " | ")
end
local out = {}
for name, o in pairs(W.who) do
  out[#out + 1] = ("%s n %d near %.0f now %.0f still %.1f s at %.0f %.0f"):format(name:gsub("^BP_", ""):gsub("_C_%d+$", ""), o.n, o.near, o.d, o.longest / 2, o.x - W.x, o.y - W.y)
end
table.sort(out)
return ("looks %d in %.0f s | "):format(W.looks, os.clock() - W.began) .. table.concat(out, " | ")
