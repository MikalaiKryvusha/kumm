-- KOMP editor stand, run 44 of bug 199: keyboard focus on «Облики» through the game's own UI navigation (VUINavigationGlobalSubsystem).
-- `kcsnav funcs` — the subsystem's functions; `kcsnav state` — what each navigation getter returns now; `kcsnav go <i>` — SetFocus on
-- row i of the presets list (0 = the Import button). Read-mostly probe, never shipped. [NOT-TESTED]
local function navSub()
    local s = FindFirstOf("VUINavigationGlobalSubsystem")
    assert(s and s:IsValid(), "no VUINavigationGlobalSubsystem")
    return s
end

local function presetsPage()
    for _, p in ipairs(FindAllOf("CanvasPanel") or {}) do
        if p:IsValid() and p:GetFName():ToString() == "KrinikPresetsPage" and p:GetFullName():find("CharacterCreationMenu", 1, true) then
            return p
        end
    end
end

-- Buttons of the page in the order the player sees them: the list rows, then Import, Export, Delete.
local function pageButtons()
    local out = {}
    local page = presetsPage()
    if not page then return out end
    local pageAddr = page:GetAddress()
    for _, b in ipairs(FindAllOf("WBP_Modern_CharacterCreation_IDButtonText_C") or {}) do
        if b:IsValid() then
            -- Created by WidgetBlueprintLibrary:Create, so the full name does not show the page: walk the parents instead.
            local w, depth = b:GetParent(), 0
            while w and w:IsValid() and depth < 16 do
                if w:GetAddress() == pageAddr then out[#out + 1] = b; break end
                w, depth = w:GetParent(), depth + 1
            end
        end
    end
    return out
end

local function describe(w)
    if not (w and w:IsValid()) then return "nil" end
    local label = ""
    pcall(function() label = " «" .. w.Label:GetText():ToString() .. "»" end)
    return w:GetClass():GetFName():ToString() .. ":" .. w:GetFName():ToString() .. label
end

actions.kcsnav = function(arg)
    local ok, res = pcall(function()
        local cmd, rest = (arg or "state"):match("^(%S+)%s*(.*)$")
        local s = navSub()
        if cmd == "funcs" then
            local r = {}
            s:GetClass():ForEachFunction(function(f) r[#r + 1] = f:GetFName():ToString() end)
            return table.concat(r, ",")
        elseif cmd == "state" then
            local r = {}
            s:GetClass():ForEachFunction(function(f)
                local n = f:GetFName():ToString()
                if n:match("^Get") then
                    local ok2, v = pcall(function() return s[n](s) end)
                    r[#r + 1] = n .. "=" .. (ok2 and (type(v) == "userdata" and describe(v) or tostring(v)) or "ERR")
                end
            end)
            local btns = pageButtons()
            r[#r + 1] = "page=" .. tostring(presetsPage() ~= nil) .. " buttons=" .. #btns
            for i, b in ipairs(btns) do r[#r + 1] = i .. ":" .. describe(b) end
            return table.concat(r, " | ")
        elseif cmd == "go" then
            local btns = pageButtons()
            local b = btns[tonumber(rest) or 1]
            assert(b, "no button " .. tostring(rest))
            -- NavigateToWidget takes a TScriptInterface: a raw UObject from Lua crashed the game (run 44, EXP-0699). SetFocus takes nothing.
            b:SetFocus()
            return "focused " .. describe(b) .. " hasFocus=" .. tostring(b:HasKeyboardFocus())
        elseif cmd == "tab" then
            -- The header button's own press handler: page and header change together (game map, character editor).
            local m = FindFirstOf("WBP_Modern_CharacterCreationMenu_C")
            local b = m.Header.ButtonsBox:GetChildAt(tonumber(rest) or 5)
            local ev = "BndEvt__WBP_Modern_CharacterCreation_HeaderButton_Button_K2Node_ComponentBoundEvent_0_OnButtonPressedEvent__DelegateSignature"
            b[ev](b)
            return "pressed tab " .. tostring(rest) .. " index=" .. tostring(m.Header.CurrentIndex)
        elseif cmd == "top" then
            local r = {}
            for i, b in ipairs(pageButtons()) do r[#r + 1] = i .. "=" .. tostring(s:IsWidgetTopMostFocusedOne(b)) end
            return table.concat(r, " ")
        end
        return "use funcs | state | go <i> | tab <i> | top"
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
