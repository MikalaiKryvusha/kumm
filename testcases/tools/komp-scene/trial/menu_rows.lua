-- The rows of the open load menu, place and slot: the menu of the death opens by itself behind `cmd player.kill`. Then load_menu_row.lua SLOT and a message. A row without a slot is a hero. [TESTED: 2027-01-02 · d54rucold72b · testcases/reports/2027-01-02_coord72.md#death]
local menu = FindFirstOf("WBP_ModernMenu_SaveLoad_C")
if not (valid(menu) and menu:IsVisible()) then return "no load menu" end
local list, out = menu.WBP_ModernMenu_SaveLoadListView, {}
for i = 0, list:GetSize() - 1 do
  local ok, s = pcall(function() return list:GetItemAt(i).SaveGameSlot:ToString() end)
  out[#out + 1] = i .. "=" .. (ok and s or "?")
end
return table.concat(out, " ; ")
