-- Passive candidate for the private tempmenu callback. No input or console writes.
-- The local UE4SS log confirms the viewport links. Scrollback exposure is unverified.
local function capture(query)
    local ticket = query:match("^([ab][0-9a-f]+)$")
    assert(ticket and #ticket == 32, "ticket")
    local pc = controller()
    assert(valid(pc) and valid(pc.Player), "no player")
    local viewport = pc.Player.ViewportClient
    assert(valid(viewport), "no local viewport")
    local console = viewport.ViewportConsole
    assert(valid(console), "no viewport console")
    local buffer = console.ScrollbackText
    assert(buffer and #buffer <= 4096, "unavailable scrollback")
    local size, out = #buffer, {}
    -- Only read the tail. The consumer requires the complete delta and stable prefix.
    for i = math.max(1, size-7), size do
        local v = buffer[i]
        local line = type(v) == "string" and v or v:ToString()
        assert(type(line) == "string" and #line <= 512 and not line:find("[\r\n]"), "torn line")
        out[#out+1] = line
    end
    assert(#buffer == size and console:GetAddress() == pc.Player.ViewportClient.ViewportConsole:GetAddress(),
           "console changed")
    return ("CONSOLE47 %s %d %d %d\n%s"):format(ticket,pc:GetAddress(),console:GetAddress(),size,
                                                table.concat(out,"\n"))
end
local ok, result = pcall(capture, arg)
if not ok then return "CONSOLE47 unavailable" end
return result
