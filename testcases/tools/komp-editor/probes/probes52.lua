-- KOMP stand, run 51 (Nikolai 2026-12-20 02:45, a frame of the crosshair label «Овца»: «можно убрать эти подкладки полностью?»).
-- The label is `WBP_ModernHud_Info` (HUD primary layout) → `InfoText`; its backing plate is the widget's `Background_Image`.
-- `kcsinfobg 0|1` sets that image's render opacity in the running HUD so Nikolai sees the label without the plate; a live preview only —
-- the product is an edit of the widget asset in a pak. Trigger: one remote call; N = the HUD's info widgets (one). [NOT-TESTED]
-- `kcsgear` (bug 201): the overlay material on every mesh of the player's held gear (weapon, shield, quiver) — «KOMPChameleon_N» when
-- our chameleon overlay reached it, «none» when the game's own effect material is used. Read-only; one call. [NOT-TESTED]
actions.kcsgear = function()
    local ok, res = pcall(function()
        local pawn = FindFirstOf("BP_OblivionPlayerCharacter_C")
        local pairing = pawn and pawn:IsValid() and pawn.WeaponsPairingComponent
        local cls = StaticFindObject("/Script/Engine.MeshComponent")
        local rows = {}
        for _, slot in ipairs({"WeaponActor", "ShieldActor", "QuiverActor"}) do
            local actor = pairing and pairing:IsValid() and pairing[slot]
            if actor and actor:IsValid() then
                local comps = actor:K2_GetComponentsByClass(cls)
                for i = 1, math.min(#comps, 16) do
                    local m = comps[i]:get()
                    local ov = m.OverlayMaterial
                    rows[#rows + 1] = slot .. ":" .. m:GetFName():ToString() .. "=" .. ((ov and ov:IsValid()) and ov:GetFName():ToString() or "none")
                end
            end
        end
        -- 03:10 «а стрела в натянутом луке хамелионом покрывается?»: actors attached to the bow and to the hero (a nocked arrow) too.
        for _, holder in ipairs({pairing and pairing.WeaponActor, pawn}) do
            if holder and holder:IsValid() then
                local attached = {}
                holder:GetAttachedActors(attached, true, true)
                for i = 1, math.min(#attached, 24) do
                    local a = attached[i]:get()
                    local comps = a:K2_GetComponentsByClass(cls)
                    for j = 1, math.min(#comps, 8) do
                        local m = comps[j]:get()
                        local ov = m.OverlayMaterial
                        rows[#rows + 1] = "attached " .. a:GetClass():GetFName():ToString() .. ":" .. m:GetFName():ToString() .. "="
                            .. ((ov and ov:IsValid()) and ov:GetFName():ToString() or "none")
                    end
                end
            end
        end
        return #rows .. " | " .. table.concat(rows, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

actions.kcsinfobg = function(arg)
    local ok, res = pcall(function()
        local n = 0
        for _, w in ipairs(FindAllOf("WBP_ModernHud_Info_C") or {}) do
            local img = w:IsValid() and w.Background_Image
            if img and img:IsValid() then
                img:SetRenderOpacity(tonumber(arg) or 0)
                n = n + 1
            end
        end
        return "info plates set: " .. n
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
