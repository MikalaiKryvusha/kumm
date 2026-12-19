-- KOMP editor stand, run 39 of bug 199: the timeline of the F hint at the editor opening. `kcsopenlog` registers the hooks once (call it on
-- the title screen, before the new game) and returns the lines gathered so far; `kcsopenlog reset` empties the list. Each line:
-- clock ms since the first line · event · whether Enhanced Input maps a key to «Открыть статистику» (IA ToogleStats) at that moment ·
-- for hint widgets the action and the key text they show. Hooks: the menu's Construct, BP_OnActivated, AddSwitchTabIMC, InitFooter,
-- MenuFadeInOut; the footer hint's SetInputBrush, On Input Method Changed, PreConstruct, Construct. Read-only, a probe — never shipped.
-- [NOT-TESTED]
local KOL = KompOpenLog or {lines = {}, t0 = nil, hooked = false}
KompOpenLog = KOL

local MENU = "/Game/UI/Modern/GameMenuLayer/CharacterCreation/WBP_Modern_CharacterCreationMenu.WBP_Modern_CharacterCreationMenu_C"
local HINT = "/Game/UI/Modern/Prefabs/WBP_ModernPrefab_ControllerInputHint.WBP_ModernPrefab_ControllerInputHint_C"
local BOUND = "/Game/UI/Original/GameMenuLayer/Prefabs/WBP_Modern_Menu_Player_BoundAction.WBP_Modern_Menu_Player_BoundAction_C"
local STATS ="/Game/Dev/Input/UserInterface/InputActions/Specific/CharacterCreation/IA_UI_Specific_CharacterCreation_ToogleStats.IA_UI_Specific_CharacterCreation_ToogleStats"

-- Keys mapped right now to «Открыть статистику» (the editor's F context), the next tab (switch-tab context) and «Выбрать» (generic).
local WATCH = {
    {"F", STATS},
    {"Next", "/Game/Dev/Input/UserInterface/InputActions/Specific/Common/IA_UI_Specific_Common_NextMenu.IA_UI_Specific_Common_NextMenu"},
    {"Acc", "/Game/Dev/Input/UserInterface/InputActions/Generic/IA_UI_Generic_Accept.IA_UI_Generic_Accept"},
}
local function fMapped()
    local sub = FindFirstOf("EnhancedInputLocalPlayerSubsystem")
    if not (sub and sub:IsValid()) then return "?" end
    local out = {}
    for _, w in ipairs(WATCH) do
        local ac = StaticFindObject(w[2])
        local r = {}
        if ac and ac:IsValid() then
            local keys = sub:QueryKeysMappedToAction(ac)
            for i = 1, #keys do
                local k = keys[i]:get().KeyName:ToString()
                if not k:find("Gamepad", 1, true) then r[#r + 1] = k end
            end
        end
        out[#out + 1] = w[1] .. ":" .. (#r > 0 and table.concat(r, "+") or "-")
    end
    local m = FindFirstOf("WBP_Modern_CharacterCreationMenu_C")
    local okA, act = pcall(function() return m:IsActivated() end)
    out[#out + 1] = "active:" .. (okA and tostring(act) or "?")
    return table.concat(out, ",")
end

local function note(text)
    local now = os.clock()
    KOL.t0 = KOL.t0 or now
    if #KOL.lines < 200 then
        KOL.lines[#KOL.lines + 1] = string.format("%.0f %s F=%s", (now - KOL.t0) * 1000, text, fMapped())
    end
end

local function hintText(h)
    local ok, res = pcall(function()
        local a = h.InputAction
        local an = (a and a:IsValid()) and a:GetFName():ToString() or "nil"
        return an .. ":" .. h.InputKeyText.text_block:GetText():ToString()
    end)
    return ok and res or "?"
end

local MENU_FUNCS = {"Construct", "BP_OnActivated", "BP_OnDeactivated", "AddSwitchTabIMC", "RemoveSwitchTabIMC", "InitFooter", "MenuFadeInOut"}

-- Run 43: which contexts vanish ≈ 6.6 s after the menu is created. A game-thread check every 100 ms for 15 s, a line only on change.
local function watchContexts()
    local last, n = nil, 0
    LoopAsync(100, function()
        n = n + 1
        ExecuteInGameThread(function()
            local now = fMapped()
            if now ~= last then last = now; note("watch") end
        end)
        return n >= 150
    end)
end

local function hookMenu()
    local done = {}
    for _, fn in ipairs(MENU_FUNCS) do
        local ok = pcall(RegisterHook, MENU .. ":" .. fn, function() note("menu " .. fn) end)
        done[#done + 1] = fn .. (ok and "+" or "-")
    end
    return table.concat(done, ","), done[1]:sub(-1) == "+"
end

local function hookAll()
    if KOL.hooked then return "already" end
    local done = {}
    -- On the title screen the menu's class is not loaded yet and RegisterHook fails (run 40): hook it at its first object instead.
    local list, ok = hookMenu()
    done[#done + 1] = list
    if not ok then
        NotifyOnNewObject(MENU, function()
            if KOL.menuHooked then return end
            KOL.menuHooked = true
            note("menu new object")
            ExecuteInGameThread(function() note("menu hooks " .. (hookMenu())) end)
            watchContexts()
        end)
        done[#done + 1] = "menu on new object"
    end
    local okLoad = pcall(RegisterHook, "/Script/Altar.VEnhancedAltarPlayerController:OnLoadFinished", function() note("controller OnLoadFinished") end)
    done[#done + 1] = "load" .. (okLoad and "+" or "-")
    -- The footer entries are WBP_Modern_Menu_Player_BoundAction (run 40: «Открыть статистику» is its Text_ActionName); the key comes from
    -- `Update Hint Key For Keyboard` → GetInputActionKeyText(InputActionWidget.EnhancedInputAction), called by the native OnUpdateInputAction.
    local function hookBound()
        local r = {}
        for _, fn in ipairs({"OnUpdateInputAction", "Update Hint Key For Keyboard"}) do
            local ok = pcall(RegisterHook, BOUND .. ":" .. fn, function(ctx)
                local b = ctx:get()
                local ok2, txt = pcall(function()
                    local a = b.InputActionWidget.EnhancedInputAction
                    return ((a and a:IsValid()) and a:GetFName():ToString() or "nil") .. " key=" .. b.InputKey.text_block:GetText():ToString()
                        .. " overlay=" .. tostring(b.KeyboardOverlay:GetVisibility())
                end)
                txt = ok2 and txt or "?"
                if txt:find("ToogleStats", 1, true) then note("bound " .. fn .. " " .. txt) end
            end)
            r[#r + 1] = fn .. (ok and "+" or "-")
        end
        return table.concat(r, ","), r[1]:sub(-1) == "+"
    end
    local blist, bok = hookBound()
    done[#done + 1] = "bound " .. blist
    if not bok then
        NotifyOnNewObject(BOUND, function()
            if KOL.boundHooked then return end
            KOL.boundHooked = true
            ExecuteInGameThread(function() note("bound hooks " .. (hookBound())) end)
        end)
        done[#done + 1] = "bound on new object"
    end
    KOL.hooked = true
    return table.concat(done, ",")
end

-- `kcshints`: every ControllerInputHint inside the open character editor — name, outer chain tail, action, key text.
actions.kcshints = function(arg)
    if arg and arg ~= "" then KOL.hintFilter = arg end
    local ok, res = pcall(function()
        local r = {}
        for _, h in ipairs(FindAllOf("WBP_ModernPrefab_ControllerInputHint_C") or {}) do
            if h:IsValid() and h:GetFullName():find(KOL.hintFilter or "CharacterCreationMenu", 1, true) then
                local full = h:GetFullName()
                r[#r + 1] = h:GetFName():ToString() .. " @" .. full:sub(-90) .. " = " .. hintText(h)
            end
        end
        return #r .. " hints | " .. table.concat(r, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

-- `kcsfindtext <text>`: TextBlocks showing the text (default «Открыть статистику»), their full names and their parent's class — to find
-- which widget draws a footer entry.
actions.kcsfindtext = function(arg)
    local ok, res = pcall(function()
        local want = (arg and arg ~= "") and arg or "Открыть статистику"
        local r = {}
        for _, t in ipairs(FindAllOf("TextBlock") or {}) do
            local s = t:IsValid() and t:GetText():ToString() or ""
            -- «~text» matches a substring (run 48: the settings option label was not known exactly)
            if (want:sub(1, 1) == "~" and s:find(want:sub(2), 1, true)) or s == want then
                local outer = t:GetOuter()
                local owner = outer and outer:IsValid() and outer:GetOuter()
                r[#r + 1] = t:GetFullName():sub(-160) .. " owner=" .. ((owner and owner:IsValid()) and owner:GetClass():GetFName():ToString() or "?")
            end
        end
        return #r .. " | " .. table.concat(r, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

-- `kcsbound`: the editor footer's entries (WBP_Modern_Menu_Player_BoundAction): action name read three ways, key text, overlay visibility.
actions.kcsbound = function()
    local ok, res = pcall(function()
        local r = {}
        for _, b in ipairs(FindAllOf("WBP_Modern_Menu_Player_BoundAction_C") or {}) do
            if b:IsValid() and b:GetFullName():find("CharacterCreationMenu", 1, true) then
                local parts = {b:GetFName():ToString()}
                local function try(label, f)
                    local ok2, v = pcall(f)
                    parts[#parts + 1] = label .. "=" .. (ok2 and tostring(v) or ("ERR " .. tostring(v):sub(1, 60)))
                end
                try("name", function() return b.Text_ActionName:GetText():ToString() end)
                try("iaw", function() return b.InputActionWidget:GetFName():ToString() end)
                try("eia", function() return b.InputActionWidget.EnhancedInputAction:GetFName():ToString() end)
                try("key", function() return b.InputKey.text_block:GetText():ToString() end)
                try("overlay", function() return b.KeyboardOverlay:GetVisibility() end)
                r[#r + 1] = table.concat(parts, " ")
            end
        end
        return #r .. " | " .. table.concat(r, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end

actions.kcsopenlog = function(arg)
    local ok, res = pcall(function()
        if arg == "reset" then KOL.lines = {}; KOL.t0 = nil; return "reset" end
        local h = hookAll()
        return "hooks " .. h .. " | " .. table.concat(KOL.lines, " | ")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
