-- UE4SS test mod for the isolated KOMP game copy.
local here = assert(debug.getinfo(1, "S").source:sub(2):match("^(.*[/\\])"))
-- Each request contains a unique token. An acknowledgement describes dispatch.
-- Acceptance also requires the destination, inventory or equipment in the live game.
local busy = false
LoopAsync(350, function()
    if busy then return end
    local input = io.open(here .. "request.txt", "r")
    if not input then return end
    local request = input:read("*l") or ""
    input:close()
    if not os.remove(here .. "request.txt") then return end
    local id, action, selector = request:match("^(%x+) (%a+)%s*(.*)$")
    if not id then return end
    busy = true
    ExecuteInGameThread(function()
        local ok, value = pcall(function() local actions = assert(loadfile(here .. "actions.lua"))(); return assert(actions[action], "Unknown scene action")(selector) end)
        local out = io.open(here .. id .. ".tmp", "w")
        if out then
            out:write(ok and "OK " or "ERROR ", tostring(value or action))
            out:close()
            os.rename(here .. id .. ".tmp", here .. id .. ".reply")
        end
        busy = false
    end)
end)
