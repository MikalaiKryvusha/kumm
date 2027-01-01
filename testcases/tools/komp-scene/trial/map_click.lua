-- The open world map: a name as arg clicks its marker as WBP_Modern_MapPage does, «?WORDS» names the markers that hold them, type and whether one can travel there.
-- The question of the game comes next, box.lua reads it. [NOT-TESTED] as one file, its two halves ran in d35rupace57b.
local page, hits = FindFirstOf("VMapMenuViewModel"):GetWorldMapMenuViewModel(), {}
local look = arg:match("^%?(.+)$")
page.MapIcons:ForEach(function(_, e)
  local r = e:get()
  local n = r.Name:ToString()
  if look and n:find(look, 1, true) then hits[#hits + 1] = n .. " " .. tostring(r.Type) .. " " .. tostring(r.FastTravelEnabled) end
  if n == arg then hits[#hits + 1] = {r.FastTravelEnabled, type(r.IconAddress) == "string" and r.IconAddress or r.IconAddress:ToString()} end
end)
if look then return table.concat(hits, " ; ") end
if #hits ~= 1 or not hits[1][1] then return "markers " .. #hits .. " open " .. tostring(hits[1] and hits[1][1]) end
page:RegisterSendWorldMapIconClickedHandlerAddress(hits[1][2])
return "clicked"
