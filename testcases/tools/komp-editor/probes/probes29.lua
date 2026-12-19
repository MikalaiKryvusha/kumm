-- KUMM bug 199 probe 29: set the editor header's CurrentIndex (5 = the mod's «Облики» position) and return the old value.
-- Usage: kcsindex "5". Errors come back as text.
actions.kcsindex = function(n)
    local ok, res = pcall(function()
        local m
        for _, x in ipairs(FindAllOf("WBP_Modern_CharacterCreationMenu_C") or {}) do
            if x:IsValid() and x:IsVisible() then m = x end
        end
        assert(m, "No visible character editor")
        local old = m.Header.CurrentIndex
        m.Header.CurrentIndex = tonumber(n)
        return ("index %s -> %s"):format(tostring(old), tostring(m.Header.CurrentIndex))
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
