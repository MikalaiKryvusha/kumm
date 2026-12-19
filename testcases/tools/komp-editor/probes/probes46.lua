-- KOMP stand, run 46 (plan 139, 0.4.1 item «FPS counter»): the game's own FPS counter. `kcsfps` lists the live AltarGraphicsSettingsDebugInfo
-- widgets (native class with FPSTextBlock and VRAMTextBlock): class, visibility, the FPS text, the text block's justification, the widget's
-- canvas slot (anchors, position, alignment) and the parent chain. Read-only probe, never shipped. [NOT-TESTED]
local function slotInfo(w)
    local ok, res = pcall(function()
        local s = w.Slot
        if not (s and s:IsValid()) then return "no slot" end
        local cls = s:GetClass():GetFName():ToString()
        local r = {cls}
        pcall(function()
            local a = s:GetAnchors()
            r[#r + 1] = string.format("anch=%.2f,%.2f-%.2f,%.2f", a.Minimum.X, a.Minimum.Y, a.Maximum.X, a.Maximum.Y)
            local p = s:GetPosition(); r[#r + 1] = string.format("pos=%.0f,%.0f", p.X, p.Y)
            local z = s:GetSize(); r[#r + 1] = string.format("size=%.0f,%.0f", z.X, z.Y)
            local al = s:GetAlignment(); r[#r + 1] = string.format("align=%.2f,%.2f", al.X, al.Y)
            r[#r + 1] = "auto=" .. tostring(s:GetAutoSize())
        end)
        pcall(function()
            local pd = s.Padding; r[#r + 1] = string.format("pad=%.0f,%.0f,%.0f,%.0f", pd.Left, pd.Top, pd.Right, pd.Bottom)
            r[#r + 1] = "h=" .. tostring(s.HorizontalAlignment) .. " v=" .. tostring(s.VerticalAlignment)
        end)
        return table.concat(r, " ")
    end)
    return ok and res or ("slot ERR " .. tostring(res))
end

local function chain(w)
    local r, p, n = {}, w:GetParent(), 0
    while p and p:IsValid() and n < 8 do
        r[#r + 1] = p:GetClass():GetFName():ToString() .. ":" .. p:GetFName():ToString() .. "[" .. slotInfo(p) .. "]"
        p, n = p:GetParent(), n + 1
    end
    return table.concat(r, " < ")
end

-- `kcsfpsapi`: the two engine reads the FPS average needs, called once each (frame counter, real seconds with the widget as world context).
actions.kcsfpsapi = function()
    local ok, res = pcall(function()
        local w = FindFirstOf("WBP_BasicDebugInfo_C")
        local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
        local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
        local f1, t1 = sys:GetFrameCount(), gs:GetRealTimeSeconds(w)
        return "frames=" .. tostring(f1) .. " real=" .. tostring(t1) .. " fpsTarget=" .. w.FPSTextBlock:GetFName():ToString()
            .. " fpsBlock=" .. w.FPS:GetFName():ToString()
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

-- `kcscmd <console line>`: one console command through KismetSystemLibrary (e.g. «Altar.GraphicsOptions.ShowFPS 0», the variable the game's
-- settings toggle for the FPS display).
actions.kcscmd = function(line)
    local ok, res = pcall(function()
        local pc = FindFirstOf("PlayerController")
        local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
        sys:ExecuteConsoleCommand(pc, line, pc, nil)
        return "ran: " .. line
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

-- `kcsfpsvis`: visibility of the counter widget, its visible «FPS» block, the block FPSTextBlock points to, and «VRAM».
actions.kcsfpsvis = function()
    local ok, res = pcall(function()
        local r = {}
        for _, w in ipairs(FindAllOf("WBP_BasicDebugInfo_C") or {}) do
            local function v(o) return (o and o:IsValid()) and (o:GetFName():ToString() .. "=" .. tostring(o:GetVisibility())) or "nil" end
            r[#r + 1] = "widget=" .. tostring(w:GetVisibility()) .. " inViewport=" .. tostring(w:IsInViewport()) .. " " .. v(w.FPS)
                .. " target " .. v(w.FPSTextBlock) .. " " .. v(w.VRAM) .. " vramTarget " .. v(w.VRAMTextBlock)
        end
        return #r .. " | " .. table.concat(r, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

-- `kcsfpswatch start` samples the visible «FPS» text every 50 ms for 5 s (game thread); `kcsfpswatch` returns each change with its time in ms.
actions.kcsfpswatch = function(arg)
    local ok, res = pcall(function()
        if arg == "start" then
            KompFpsWatch = {t0 = os.clock(), last = nil, rows = {}}
            local n = 0
            LoopAsync(50, function()
                n = n + 1
                ExecuteInGameThread(function()
                    local w = FindFirstOf("WBP_BasicDebugInfo_C")
                    if w and w:IsValid() then
                        local s = w.FPS:GetText():ToString()
                        if s ~= KompFpsWatch.last then
                            KompFpsWatch.last = s
                            KompFpsWatch.rows[#KompFpsWatch.rows + 1] = string.format("%.0f=%s", (os.clock() - KompFpsWatch.t0) * 1000, s)
                        end
                    end
                end)
                return n >= 100
            end)
            return "started"
        end
        return KompFpsWatch and table.concat(KompFpsWatch.rows, " ") or "not started"
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

-- `kcsfpscost [n]`: the mod's tick body (two reads, two visibility reads, one SetText) repeated n times (default 500) in one game-thread
-- call; os.clock has 1 ms steps, so the total over many calls gives the real cost of one.
actions.kcsfpscost = function(arg)
    local ok, res = pcall(function()
        local n = tonumber(arg) or 500
        local w = FindFirstOf("WBP_BasicDebugInfo_C")
        local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
        local gs = StaticFindObject("/Script/Engine.Default__GameplayStatics")
        local text, decided = w.FPS, w.FPSTextBlock
        local keep = text:GetText():ToString()
        local t0 = os.clock()
        for i = 1, n do
            local want = decided:GetVisibility()
            if text:GetVisibility() ~= want then text:SetVisibility(want) end
            local vis = text:IsVisible()
            local f, t = sys:GetFrameCount(), gs:GetRealTimeSeconds(w)
            text:SetText(FText(tostring(i % 300)))
        end
        local ms = (os.clock() - t0) * 1000
        text:SetText(FText(keep))
        return string.format("%d ticks %.1f ms → %.4f ms per tick", n, ms, ms / n)
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

actions.kcsfps = function()
    local ok, res = pcall(function()
        local r = {}
        for _, cls in ipairs({"AltarGraphicsSettingsDebugInfo", "WBP_BasicDebugInfo_C"}) do
            for _, w in ipairs(FindAllOf(cls) or {}) do
                if w:IsValid() then
                    local t = w.FPSTextBlock
                    local txt, just = "?", "?"
                    pcall(function() txt = t:GetText():ToString() end)
                    pcall(function() just = tostring(t.Justification) end)
                    r[#r + 1] = cls .. " " .. w:GetFullName():sub(-120) .. " class=" .. w:GetClass():GetFName():ToString()
                        .. " vis=" .. tostring(w:GetVisibility()) .. " inViewport=" .. tostring(w:IsInViewport())
                        .. " fps='" .. txt .. "' just=" .. just .. " textSlot=[" .. slotInfo(t) .. "] widgetSlot=[" .. slotInfo(w) .. "]"
                        .. " textParents=" .. chain(t)
                end
            end
        end
        return #r .. " | " .. table.concat(r, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
