-- KUMM bug 199 probe 21: the header state the player sees — current page, stock page switcher and «Облики» panel visibility,
-- and every selection flag of each header button. Read-only. Errors come back as text.
actions.kcsheader = function()
    local ok, res = pcall(function()
        local m
        for _, x in ipairs(FindAllOf("WBP_Modern_CharacterCreationMenu_C") or {}) do
            if x:IsValid() and x:IsVisible() then m = x end
        end
        assert(m, "No visible character editor")
        local h = m.Header
        local rows = { "index=" .. tostring(h.CurrentIndex), "switcher=" .. tostring(m.PageSwitcher:GetVisibility()) }
        for _, p in ipairs(FindAllOf("CanvasPanel") or {}) do
            if p:IsValid() and p:GetFName():ToString() == "KrinikPresetsPage" and p:GetFullName():find(m:GetFName():ToString(), 1, true) then
                rows[#rows + 1] = "presets=" .. tostring(p:GetVisibility())
            end
        end
        local box = h.ButtonsBox
        for i = 0, box:GetChildrenCount() - 1 do
            local b = box:GetChildAt(i)
            local flags = {}
            local cls = b:GetClass()
            for _ = 1, 3 do
                if not (cls and cls:IsValid()) then break end
                cls:ForEachProperty(function(p)
                    local n = p:GetFName():ToString()
                    if n:lower():find("select", 1, true) then
                        local okv, v = pcall(function() return b[n] end)
                        if okv and type(v) ~= "userdata" then flags[#flags + 1] = n .. "=" .. tostring(v) end
                    end
                end)
                cls = cls:GetSuperStruct()
            end
            local label = ""
            pcall(function() label = b.Text:GetText():ToString() end)
            rows[#rows + 1] = i .. ":" .. label .. "[" .. table.concat(flags, ",") .. "]"
        end
        return table.concat(rows, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
