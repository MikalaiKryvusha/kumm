-- KUMM research 199 probe 33 (run 30): the native sixth tab — header buttons and labels, the menu's page count (GetMaxTabValue),
-- HeaderLabes of the current race in the view model, the page switcher's WidgetSwitcher children and active index, the mod's page.
-- Read-only. Errors come back as text.
actions.kcsnative = function()
    local ok, res = pcall(function()
        local m
        for _, x in ipairs(FindAllOf("WBP_Modern_CharacterCreationMenu_C") or {}) do
            if x:IsValid() and x:IsVisible() then m = x end
        end
        assert(m, "No visible character editor")
        local h, vm = m.Header, m.VRaceSexMenuViewModel
        local rows = { "index=" .. tostring(h.CurrentIndex), "pageIndex=" .. tostring(m.CurrentPageIndex) }
        local labels = {}
        for i = 0, h.ButtonsBox:GetChildrenCount() - 1 do
            local l = "?"
            pcall(function() l = h.ButtonsBox:GetChildAt(i).Text:GetText():ToString() end)
            labels[#labels + 1] = l
        end
        rows[#rows + 1] = "buttons=" .. #labels .. "[" .. table.concat(labels, ",") .. "]"
        local race = vm:GetCurrentRace():ToString()
        local okn, n = pcall(function() return #vm:GetRaceModificationProperties(race).HeaderLabes end)
        rows[#rows + 1] = "race=" .. race .. " labels=" .. (okn and tostring(n) or ("ERR " .. tostring(n)))
        local okm, maxv = pcall(function() local out = {}; m:GetMaxTabValue(out); return out.NewSize end)
        rows[#rows + 1] = "max=" .. (okm and tostring(maxv) or ("ERR " .. tostring(maxv)))
        local sw = m.PageSwitcher:GetSwitcher()
        local kids = {}
        for i = 0, sw:GetChildrenCount() - 1 do
            local c = sw:GetChildAt(i)
            kids[#kids + 1] = c:GetFName():ToString()
        end
        rows[#rows + 1] = "pages=" .. #kids .. " active=" .. tostring(sw:GetActiveWidgetIndex()) .. "[" .. table.concat(kids, ",") .. "]"
        local page = sw:GetChildAt(5)
        if page and page:IsValid() then rows[#rows + 1] = "presetsVisible=" .. tostring(page:IsVisible()) .. " vis=" .. tostring(page:GetVisibility()) end
        return table.concat(rows, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
