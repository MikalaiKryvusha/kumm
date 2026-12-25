-- The shortest way to a changed ray world under running rays: lua rays_race.lua <Scripts> <test_water_rays.lua>
-- The player switches the water, and within the module's pause the row «Lumen Hardware RT» of the game. The game writes its own variable at once.
local file = assert(io.open(arg[2], "rb")):read("a")
local head = file:sub(1, file:find("local cases = {}", 1, true) - 1)
local tail = [=[
for _, wait in ipairs({0, 5, 15, 29, 31, 45, 59, 61, 100}) do
    local water = fresh()
    water.choose(true) frames(wait)
    cvars[OWN], cvars[RAYS] = 1, 1 water.follow() frames(300)
    io.write(("on, %3d frames, then the light of the game by rays: %s\n"):format(wait, clash and "RAYS RUN while " .. clash .. " changes" or "clean"))
end
for _, wait in ipairs({5, 45, 100}) do
    local water = fresh()
    water.choose(true) frames(200) water.choose(false) frames(wait)
    cvars[OWN], cvars[RAYS] = 1, 1 water.follow() frames(300)
    io.write(("off, %3d frames, then the light of the game by rays: %s\n"):format(wait, clash and "RAYS RUN while " .. clash .. " changes" or "clean"))
end
]=]
assert(load(head .. tail, "race"))()
