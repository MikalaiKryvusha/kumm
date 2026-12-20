-- KOMP stand, run 49 (plan 139, 0.4.1 «more light from spell discharges»): which data drives a spell's light. `kcslight arm` logs every new
-- PointLightComponent for 6 s (outer chain, attenuation radius, intensity, colour) — arm it, then cast; `kcslight` returns the lines.
-- `kcsform <EditorID>` reads the UE form object of a light (`Data` radius, `Fade`) — e.g. kcsform SpellFireDamage. Read-only probe. [NOT-TESTED]
actions.kcslight = function(arg)
    local ok, res = pcall(function()
        if arg == "arm" then
            KompLight = {t0 = os.clock(), rows = {}, armed = true}
            if not KompLightHooked then
                KompLightHooked = true
                NotifyOnNewObject("/Script/Engine.PointLightComponent", function(c)
                    local L = KompLight
                    if not L or not L.armed or os.clock() - L.t0 > 6 or #L.rows >= 30 then return end
                    ExecuteInGameThreadAfterFrames(2, function()
                        if not c:IsValid() then return end
                        local o, chain = c:GetOuter(), {}
                        for _ = 1, 3 do
                            if o and o:IsValid() then chain[#chain + 1] = o:GetClass():GetFName():ToString(); o = o:GetOuter() end
                        end
                        local col = c.LightColor
                        L.rows[#L.rows + 1] = string.format("%.0fms %s radius=%.0f intensity=%.2f units=%s color=%d,%d,%d",
                            (os.clock() - L.t0) * 1000, table.concat(chain, "<"), c.AttenuationRadius, c.Intensity,
                            tostring(c.IntensityUnits), col.R, col.G, col.B)
                    end)
                end)
            end
            return "armed"
        end
        return KompLight and table.concat(KompLight.rows, " | ") or "not armed"
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

-- `kcsnear [n]`: the n nearest point lights to the hero (default 8): distance in metres, owner class, radius, intensity, colour — to compare a
-- spell's light with a campfire or a torch (Nikolai 2026-12-20 01:40 «сравни с факелом и костром»). One scene search per call (a probe).
actions.kcsnear = function(arg)
    local ok, res = pcall(function()
        local pawn = FindFirstOf("PlayerController"):K2_GetPawn()
        local p = pawn:K2_GetActorLocation()
        local rows = {}
        for _, c in ipairs(FindAllOf("PointLightComponent") or {}) do
            if c:IsValid() and c:IsVisible() then
                local l = c:K2_GetComponentLocation()
                local d = math.sqrt((l.X - p.X) ^ 2 + (l.Y - p.Y) ^ 2 + (l.Z - p.Z) ^ 2) / 100
                local o = c:GetOuter()
                local col = c.LightColor
                -- 2026-12-20 02:11 (Nikolai «цвет фаербола отличается от цвета костров и факелов»): a light may colour itself by its
                -- temperature (bUseTemperature, Temperature in K) on top of LightColor, so both are read.
                rows[#rows + 1] = {d, string.format("%.1fm %s radius=%.0f intensity=%.1f units=%s color=%d,%d,%d temp=%s/%.0f", d,
                    (o and o:IsValid()) and o:GetClass():GetFName():ToString() or "?", c.AttenuationRadius, c.Intensity,
                    tostring(c.IntensityUnits), col.R, col.G, col.B, tostring(c.bUseTemperature), c.Temperature or -1)}
            end
        end
        table.sort(rows, function(a, b) return a[1] < b[1] end)
        local out = {}
        for i = 1, math.min(tonumber(arg) or 8, #rows) do out[#out + 1] = rows[i][2] end
        return #rows .. " lights | " .. table.concat(out, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

actions.kcsform = function(id)
    local ok, res = pcall(function()
        for _, f in ipairs(FindAllOf("TESObjectLIGH") or {}) do
            if f:IsValid() and f:GetFName():ToString() == id then
                local d = f.Data
                return string.format("%s class=%s radius=%s fade=%s time=%s flags=%s", f:GetFullName():sub(-80), f:GetClass():GetFName():ToString(),
                    tostring(d.Radius), tostring(f.Fade), tostring(d.Time), tostring(d.Flags))
            end
        end
        return "not found: " .. tostring(id)
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
