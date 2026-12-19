-- KUMM research 199 probe 32: write the game's Mappings.usmap through the UE4SS dumper (read-only for the game). Errors as text.
actions.kcsusmap = function()
    local ok, res = pcall(function()
        assert(type(DumpUSMAP) == "function", "DumpUSMAP is not a Lua global here")
        DumpUSMAP()
        return "usmap dump requested"
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
