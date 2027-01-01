-- The parameters of materials, by name and value, the parents too: paths below /Game/Art/ or full ones, parted by spaces.
local function get(path)
  local full = (path:sub(1, 1) == "/" and "" or "/Game/Art/") .. path .. "." .. path:match("[^/]+$")
  local m = StaticFindObject(full)
  if not valid(m) then m = LoadAsset(full) end
  return m
end
local out = {}
for path in arg:gmatch("%S+") do
  local m, deep = get(path), 0
  while valid(m) and deep < 4 do
    local row = {m:GetFName():ToString()}
    pcall(function() m.ScalarParameterValues:ForEach(function(_, e) local v = e:get() row[#row + 1] = ("%s=%.3g"):format(v.ParameterInfo.Name:ToString(), v.ParameterValue) end) end)
    pcall(function() m.VectorParameterValues:ForEach(function(_, e) local v = e:get() local c = v.ParameterValue row[#row + 1] = ("%s=(%.2f %.2f %.2f %.2f)"):format(v.ParameterInfo.Name:ToString(), c.R, c.G, c.B, c.A) end) end)
    pcall(function() m.TextureParameterValues:ForEach(function(_, e) local v = e:get() row[#row + 1] = ("%s:%s"):format(v.ParameterInfo.Name:ToString(), valid(v.ParameterValue) and v.ParameterValue:GetFName():ToString() or "none") end) end)
    out[#out + 1] = table.concat(row, " ")
    local ok, up = pcall(function() return m.Parent end)
    m, deep = ok and up or nil, deep + 1
  end
end
return table.concat(out, " || ")
