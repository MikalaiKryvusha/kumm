local menu = FindFirstOf("WBP_ModernMenu_SaveLoad_C")
assert(menu and menu:IsValid() and menu:IsVisible(), "Load menu is not open")
local list = menu.WBP_ModernMenu_SaveLoadListView
for i = 0, list:GetSize() - 1 do
    local item = list:GetItemAt(i)
    local slot = item.SaveGameSlot:ToString()
    if slot:find(arg, 1, true) == 1 then
        menu["BndEvt__WBP_ModernMenu_SaveLoad_WBP_ModernMenu_SaveLoadListView_K2Node_ComponentBoundEvent_1_OnItemClicked__DelegateSignature"](menu, item)
        return "clicked " .. slot
    end
end
return "no row " .. arg
