local menu = FindFirstOf("WBP_ModernMenu_SaveLoad_C")
assert(menu and menu:IsValid() and menu:IsVisible(), "Load menu is not open")
local list = menu.WBP_ModernMenu_SaveLoadListView
for i = 0, list:GetSize() - 1 do
    local item = list:GetItemAt(i)
    if item.bIsSectionHeader and item.Text:ToString() == arg then
        menu["BndEvt__WBP_ModernMenu_SaveLoad_WBP_ModernMenu_SaveLoadListView_K2Node_ComponentBoundEvent_1_OnItemClicked__DelegateSignature"](menu, item)
        return "header " .. arg .. " size " .. list:GetSize()
    end
end
return "no header " .. arg
