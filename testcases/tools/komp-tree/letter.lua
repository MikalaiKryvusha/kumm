-- The letter in the bag and its window. arg: «open WORDS» clicks the row whose name has these words, «read» gives the lines of the open book, «close» closes it,
-- «tongue xx» gives the game another language until the next one, for the letter alone: no text of the game is asked again.
local verb, rest = arg:match("^(%S+)%s*(.-)$")
if verb == "open" then
  local m = FindFirstOf("VInventoryMenuViewModel")
  if not valid(m) then return "no bag" end
  for _, e in ipairs(m:GetInventory()) do
    local r = e:get()
    if r.Name:ToString():find(rest, 1, true) then
      local index, name = r.InventoryIndex, r.Name:ToString()
      m:RegisterSendClickOnItemHandler(index)
      return "clicked " .. index .. " " .. name
    end
  end
  return "not in the bag: " .. rest
elseif verb == "read" then
  for _, w in ipairs(FindAllOf("WBP_Modern_Menu_Book_C") or {}) do
    if valid(w) and w:IsVisible() and #w.AllTextLines > 0 then
      local out = {}
      for i = 1, #w.AllTextLines do out[i] = w.AllTextLines[i]:GetRichText():ToString() end
      return "scroll " .. tostring(w.bIsAScroll) .. " lines " .. #out .. " [" .. table.concat(out, "|") .. "]"
    end
  end
  return "no open book"
elseif verb == "close" then
  local m = FindFirstOf("VBookMenuViewModel")
  if not valid(m) then return "no book" end
  m:RegisterSendCloseButtonClicked()
  return "closed"
elseif verb == "tongue" then
  local lib = StaticFindObject("/Script/Engine.Default__KismetInternationalizationLibrary")
  local was = lib:GetCurrentLanguage():ToString()
  return was .. " -> " .. rest .. " " .. tostring(lib:SetCurrentLanguage(rest, false)) .. " now " .. lib:GetCurrentLanguage():ToString()
end
return "unknown word " .. tostring(verb)
