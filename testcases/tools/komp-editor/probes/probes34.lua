-- KUMM bug 199 probe 34 (run 30): the editor's keyboard map as the game holds it — every loaded InputMappingContext whose
-- mappings touch the editor's actions (accept, next/previous page, back, stats, reset), key → action, and which contexts the
-- local player has now. Read-only. Errors come back as text.
actions.kcskeys = function()
    local ok, res = pcall(function()
        local want = { "" }
        local rows = {}
        for _, ctx in ipairs(FindAllOf("InputMappingContext") or {}) do
            if ctx:IsValid() then
                local hits = {}
                local okm = pcall(function()
                    local maps = ctx.Mappings   -- UE 5.3: UInputMappingContext::Mappings (TArray<FEnhancedActionKeyMapping>)
                    for i = 1, #maps do
                        local mp = maps[i]
                        local a = mp.Action and mp.Action:IsValid() and mp.Action:GetFName():ToString() or "?"
                        for _, w in ipairs(want) do
                            if a:find(w, 1, true) then
                                local key = "?"
                                pcall(function() key = mp.Key.KeyName:ToString() end)
                                hits[#hits + 1] = key .. "->" .. a
                                break
                            end
                        end
                    end
                end)
                if not okm then hits[#hits + 1] = "unreadable" end
                if #hits > 0 then rows[#rows + 1] = ctx:GetFName():ToString() .. ": " .. table.concat(hits, ", ") end
            end
        end
        return table.concat(rows, " || ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
