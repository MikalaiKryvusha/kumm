-- The host injects the original passive actor reader and world guard above this body.
-- No delegate is entered without an exact previously reviewed observation.
local ticket, verb, wanted, keyhex, expected =
    arg:match("^(%x+) agni47 ([a-z]+) (%x+) (%x+) (%S+)$")
assert(ticket and #ticket == 32 and #wanted == 8 and #keyhex % 2 == 0, "selector")
local function reply(...)
    return "visit\t" .. ticket .. "\t" .. table.concat({...}, "\t") .. "\tend"
end
local entered = false
local function gate()
    local function addr(o)
        assert(valid(o), "invalid object")
        local value = o:GetAddress()
        assert(math.type(value) == "integer" and value > 0, "address")
        return tostring(value)
    end
    local function hex(s)
        return (s:gsub(".",function(c) return ("%02x"):format(c:byte()) end))
    end
    local function one(class)
        local found
        for _, o in ipairs(FindAllOf(class) or {}) do
            if valid(o) then assert(not found, "ambiguous "..class) found = o end
        end
        return assert(found, "missing "..class)
    end
    local function signature(class, method, params)
        local fn = StaticFindObject("/Script/Altar."..class..":"..method)
        assert(valid(fn), "missing method")
        local names = {}
        fn:ForEachProperty(function(p)
            names[#names+1] = p:GetFName():ToString()..":"..p:GetClass():GetFName():ToString()
        end)
        assert(table.concat(names, ",") == params, "method changed")
    end
    local function visible(class)
        for _, w in ipairs(FindAllOf(class) or {}) do
            if valid(w) and w:IsVisible() then return true end
        end
        return false
    end

    if verb == "control" then
        assert(expected == "-", "control is read only")
        return reply("control", check_world("world"))
    end
    assert(verb == "open" or verb == "talk" or verb == "take" or verb == "leave" or verb == "finish", "action")
    if visible("WBP_ModernMenu_QuestAdded_C") or visible("WBP_ModernMenu_Message_C") or
        visible("WBP_ModernMenu_Quantity_C") or visible("WBP_ModernMenu_Dialog_C") then
        return reply("refused", "intervening window")
    end
    local mode = verb == "open" and "body" or verb == "talk" and "speaker" or "inventory"
    local raw, context = observe(ticket.." "..mode.." "..wanted..(verb == "talk" and " 000234B7" or " 0003B302"))
    if not context then return reply("refused", "actor or window") end
    local c = context
    local origin = addr(c.pc).."."..addr(c.hero).."."..addr(c.hero:GetWorld())
    local actor = addr(c.actor).."."..addr(c.ref)
    local window, item, value, send = "-", "-", nil, nil
    if mode ~= "inventory" then
        assert(check_world("world") == "world|"..origin, "wrong world")
        assert(not visible("WBP_ModernMenu_Container_C"), "pre-existing loot")
        local reticle = one("VHUDReticleViewModel")
        assert(reticle:GetIsStealing() == false, "unsafe or unknown reticle")
        local camera = c.pc.PlayerCameraManager
        local p, r = camera:GetCameraLocation(), camera:GetCameraRotation()
        -- Breathing can change direct mesh depth. The passive reader proves it is still clear.
        value = table.concat({c.fields[1], c.fields[2], c.fields[5],
            ("%.1f,%.1f,%.1f,%.2f,%.2f"):format(p.X,p.Y,p.Z,r.Pitch,r.Yaw)}, "\t")
        send = function()
            local input = one("EnhancedInputLocalPlayerSubsystem")
            local ia = StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Actions/IA_Game_Actions_Activate.IA_Game_Actions_Activate")
            assert(valid(ia) and reticle:GetIsStealing() == false
                and addr(c.hero:GetLastHitObjectRefComponent()) == addr(c.ref), "focus changed")
            entered = true
            input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
        end
    else
        local box, vm = c.box, c.model
        local panel = box.cont_take_maincontent
        window = table.concat({addr(box),addr(vm),addr(panel),addr(panel.inv_cont_listview)}, ".")
        local name = keyhex:gsub("..", function(s) return string.char(tonumber(s,16)) end)
        local function key(rows, required)
            local found
            assert(#rows < 200, "incomplete key rows")
            for _, row in ipairs(rows) do
                local x = row:get()
                if x.Name:ToString() == name then
                    assert(not found and x.Count == 1 and not x.bIsEquiped
                        and math.type(x.InventoryIndex) == "integer" and x.InventoryIndex >= 0, "ambiguous key")
                    found = x.InventoryIndex
                end
            end
            assert((found ~= nil) == required, "key on wrong side")
            return found
        end
        local transferred = verb == "finish"
        item = tostring(key(vm:GetContainerItems(), not transferred) or "-")
        key(vm:GetInventory(), transferred)
        value = table.concat(c.fields, "\t")
        send = function()
            assert(box:IsActivated() and vm:IsContainerTab(), "container closed")
            if verb == "take" then
                signature("VInventoryMenuViewModel","RegisterSendClickOnItemHandler","ItemIndex:IntProperty")
                entered = true
                vm:RegisterSendClickOnItemHandler(tonumber(item))
            else
                signature("VContainerMenuViewModel","RegisterSendButtonExitHandler","")
                entered = true
                vm:RegisterSendButtonExitHandler()
            end
        end
    end
    local mark = hex(table.concat({verb, wanted, origin, actor, window, item, value}, "\t"))
    if expected == "-" then
        return reply("review", origin, actor, window, item, mark, table.concat(c.fields, "\t"))
    end
    if expected ~= mark then return reply("refused", "changed observation") end
    send()
    return reply("submitted", verb, origin, actor, window)
end
local ok, result = pcall(gate)
if ok then return result end
if entered then error(result, 0) end
return reply("refused", (tostring(result):gsub("[%c]", " ")))
