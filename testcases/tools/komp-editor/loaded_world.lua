-- The character editor of the game with our sixth page, opened in a loaded world by `cmd ShowRaceMenu`. «see» says how many pages and tabs it has and which one is open.
-- «tab N» presses tab N as the player does, «press TEXT» presses the button of our page with this text.
local m
for _, e in ipairs(FindAllOf("WBP_Modern_CharacterCreationMenu_C") or {}) do if valid(e) and valid(e.Header) then m = e end end
if not m then return "no editor" end
local pages, box = m.PageSwitcher:GetSwitcher(), m.Header.ButtonsBox
local verb, what = tostring(arg):match("^(%S+)%s*(.*)$")
local said = ""
if verb == "done" then m.VRaceSexMenuViewModel:RegisterSendDoneButtonHandler() return "done is pressed" end
if verb == "tab" then
  local b = box:GetChildAt(tonumber(what))
  b:GetClass():ForEachFunction(function(f)
    local n = f:GetFName():ToString()
    if said == "" and n:find("OnButtonPressedEvent") then b[n](b) said = "pressed tab " .. what .. ", " end
  end)
elseif verb == "press" then
  for _, b in ipairs(FindAllOf("WBP_Modern_CharacterCreation_IDButtonText_C") or {}) do
    local read, text = pcall(function() return b.Label.text_block:GetText():ToString() end)
    if read and text == what and b:IsVisible() then b:BP_OnClicked() said = "pressed " .. what .. ", " break end
  end
end
local last = pages:GetChildAt(pages:GetChildrenCount() - 1)
return said .. ("pages %d, tabs %d, open %d, header %d, last page %s"):format(pages:GetChildrenCount(), box:GetChildrenCount(), pages:GetActiveWidgetIndex(), m.Header.CurrentIndex, last:GetFName():ToString())
