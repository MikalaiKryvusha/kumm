-- The page of graphics of the open game without a hand, one action a call: open | page 3 | value NAME NUMBER | quit | world. quit brings the numbers of the player back.
-- value moves the handle too. A row that gets its number by ApplyNewValue alone goes back to the old one by itself, d59ruorder74a op 172 to 176.
-- NAME is the variable of the row, for example KrinikOblivionGraphics.ShrubDistance. The world stands still behind the page, its plants are changed all the same.
-- [TESTED: 2027-01-02 · d59ruorder74a and d59enbag74b · testcases/reports/2027-01-02_coord74.md#shrubs]
local what, rest = tostring(arg):match("^(%S+)%s*(.*)$")
local acts = {}
acts.open = function(arg)

 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Default/IA_Game_Default_OpenOptionsMenu.IA_Game_Default_OpenOptionsMenu")
 assert(valid(input) and valid(ia),"no options action")
 input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
 return "options"
end
acts.page = function(arg)

 local menu for _,m in ipairs(FindAllOf("WBP_Modern_SettingsMenu_C") or {}) do if valid(m) and m:IsVisible() then menu=m end end
 local row,rows=nil,{}
 for _,w in ipairs(FindAllOf("WBP_Modern_Settings_SliderWidget_C") or {}) do
  if valid(w) and valid(w:GetParent()) then
   rows[#rows+1]=w
   if w.Slider.SettingData.CVAR:ToString()=="grass.DensityScale" then row=w end
  end
 end
 if not menu then return "no page" end menu:NavigateToPage(tonumber(arg)) return "page "..arg
end
acts.quit = function(arg)

 local menu for _,m in ipairs(FindAllOf("WBP_Modern_SettingsMenu_C") or {}) do if valid(m) and m:IsVisible() then menu=m end end
 local row,rows=nil,{}
 for _,w in ipairs(FindAllOf("WBP_Modern_Settings_SliderWidget_C") or {}) do
  if valid(w) and valid(w:GetParent()) then
   rows[#rows+1]=w
   if w.Slider.SettingData.CVAR:ToString()=="grass.DensityScale" then row=w end
  end
 end
 if not menu then return "no page" end
 if valid(menu.CurrentSettingsValidationPopup) then menu:CloseSettingsValidationPopup(1,true,false,0) return "question answered, quit" end
 menu:RevertAllSettings() menu:TryQuit() return "quit"
end
acts.world = function(arg)
local pc=controller() local a,b=pc.PlayerCameraManager:GetCameraLocation(),pc:K2_GetPawn():K2_GetActorLocation()
 local far=math.sqrt((a.X-b.X)^2+(a.Y-b.Y)^2+(a.Z-b.Z)^2)
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 return ("frozen=%s camera=%s water=%d"):format(tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing()),far<1500 and "hero" or "box",k:GetConsoleVariableIntValue("r.Water.WaterMesh.Enabled"))
end
acts.value = function(arg)

 local menu for _,m in ipairs(FindAllOf("WBP_Modern_SettingsMenu_C") or {}) do if valid(m) and m.IsInPlayerMenu and m:IsActivated() then menu=m end end
 local page for _,w in ipairs(FindAllOf("WBP_ModernMenu_Player_C") or {}) do if valid(w) and menu and valid(w.SettingsMenu) and w.SettingsMenu:GetAddress()==menu:GetAddress() then page=w end end
 if not menu or not page then return "no page" end
 local list=menu.PageSwitcher:GetSwitcher():GetActiveWidget():GetScrollBox()
 local rows={} for n=0,list:GetChildrenCount()-1 do rows[#rows+1]=list:GetChildAt(n) end
 local function class(w) return w:GetClass():GetFName():ToString() end
 local function cvar(w) return class(w)=="WBP_Modern_Settings_SliderWidget_C" and w.Slider.SettingData.CVAR:ToString() or "" end
 local box=menu.PageTitle:GetParent():GetParent():GetParent() local half=box:GetParent()
 local button,grass
 for _,w in ipairs(rows) do
  if class(w)=="WBP_Modern_Settings_ButtonWidget_C" and #w:GetSettingRow().ButtonProperties.Commands==0 then button=w end
  if cvar(w)=="grass.DensityScale" then grass=w end
 end

 local name,x=arg:match("^(%S+)%s+(%S+)$") x=tonumber(x)
 for _,w in ipairs(rows) do if cvar(w)==name then
  local was=w:GetCurrentWidgetValue() w:ApplyNewValue(x,false,false) w.Slider:SetValue(x) return ("was %.2f now %.2f"):format(was,w:GetCurrentWidgetValue()) end end
 return "NO ROW "..tostring(name)
end
return acts[what] and acts[what](rest) or "open | page N | value NAME NUMBER | quit | world"
