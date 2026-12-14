--- Isolated guarded stand only. UI prototype. Return the original CVars before closing the menu.
local taken, dealt
for _,a in ipairs(FindAllOf("WBP_Modern_Settings_StepsWidget_C") or {}) do
 if a:IsValid() and a:IsVisible() then
  local b=a.StepsBox
  local d=b.StepsData
  if #d==6 then
   local key=d[1].Command.ConsoleCommand:ToString()
   if key=="Altar.GameDamageTakenDifficulty 0" then taken=a end
   if key=="Altar.GameDamageDealtDifficulty 0" then dealt=a end
  end
 end
end
assert(taken and dealt)
local steps={}
for i=1,9 do
 steps[i]={Label=FText(tostring(i).." / 9"),Command={ConsoleCommand=FString("")},bRequireExtraPlatformFlags=false,PlatformFlag=0}
end
local box=taken.StepsBox
box:PopulateSteps(4,steps)
if #box.StepsData==9 and #box.Steps==9 then
 box:SelectSteps(4,true)
 taken.SettingsLabel.text_block:SetText(FText("Сложность"))
 dealt:SetVisibility(1)
end
return #box.StepsData.." "..#box.Steps.." "..box.CurrentIndex
