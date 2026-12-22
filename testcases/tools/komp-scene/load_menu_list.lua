local menu = FindFirstOf("WBP_ModernMenu_SaveLoad_C")
assert(menu and menu:IsValid() and menu:IsVisible(), "Load menu is not open")
local out = {}
for _, name in ipairs({"OnOneItemClicked", "BndEvt__WBP_ModernMenu_SaveLoad_WBP_ModernMenu_SaveLoadListView_K2Node_ComponentBoundEvent_1_OnItemClicked__DelegateSignature"}) do
    local fn = StaticFindObject(menu:GetClass():GetFullName():match(" (.+)$") .. ":" .. name)
    if fn and fn:IsValid() then
        fn:ForEachProperty(function(p) out[#out + 1] = name:sub(-30) .. " param " .. p:GetFName():ToString() .. " " .. p:GetClass():GetFName():ToString() end)
    else
        out[#out + 1] = name:sub(-30) .. " not found"
    end
end
local list = menu.WBP_ModernMenu_SaveLoadListView
out[#out + 1] = "size " .. tostring(list:GetSize())
for i = 0, math.min(list:GetSize() - 1, 5) do
    local item = list:GetItemAt(i)
    local line = i .. " " .. item:GetFullName():sub(1, 90)
    item:GetClass():ForEachProperty(function(p)
        local key = p:GetFName():ToString()
        local kind = p:GetClass():GetFName():ToString()
        local ok, v = pcall(function()
            local x = item[key]
            if kind == "StrProperty" or kind == "TextProperty" or kind == "NameProperty" then return x:ToString() end
            return tostring(x)
        end)
        line = line .. " | " .. key .. ":" .. kind .. "=" .. (ok and v or "?")
    end)
    out[#out + 1] = line
end
return table.concat(out, "\n")
