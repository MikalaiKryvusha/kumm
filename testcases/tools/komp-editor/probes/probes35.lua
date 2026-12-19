-- KUMM bug 199 probe 35 (run 30): control case for the footer hints — remove («off») or re-add («on») the mod's KCS_* mapping
-- contexts on the local player, and go to a page by its header button (arg «page N»). Returns what was done. Errors as text.
actions.kcsctl = function(arg)
    local ok, res = pcall(function()
        local sub = FindFirstOf("EnhancedInputLocalPlayerSubsystem")
        assert(sub and sub:IsValid(), "no input subsystem")
        local done = {}
        if arg == "off" then
            for _, ctx in ipairs(FindAllOf("InputMappingContext") or {}) do
                if ctx:IsValid() and ctx:GetFName():ToString():find("^KCS_") then
                    sub:RemoveMappingContext(ctx, {})
                    done[#done + 1] = "removed " .. ctx:GetFName():ToString()
                end
            end
        end
        local n = arg and arg:match("^page (%d)$")
        if n then
            local m
            for _, x in ipairs(FindAllOf("WBP_Modern_CharacterCreationMenu_C") or {}) do
                if x:IsValid() and x:IsVisible() then m = x end
            end
            assert(m, "No visible character editor")
            m:SwitchPage(true, tonumber(n))
            done[#done + 1] = "SwitchPage " .. n
        end
        return #done > 0 and table.concat(done, ", ") or "nothing"
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
