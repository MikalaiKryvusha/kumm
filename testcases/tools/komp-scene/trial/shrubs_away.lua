-- Bug 348: the slider of the shrubs is pulled to 2 and leaves for 1 while its pass is at work, three frames later it is back. settings_page.lua open and page 3 first.
-- No arg starts it, said gives the answer behind 5 s. right counts the groups that stand on 2. [TESTED: 2027-01-02 · d59ruorder74a · testcases/reports/2027-01-02_coord74.md#shrubs]
if arg=="said" then return KompShrub or "nothing" end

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

 local row for _,w in ipairs(rows) do if cvar(w)=="KrinikOblivionGraphics.ShrubDistance" then row=w end end
 if not row then return "NO ROW" end
 local OWN={7500,10000,15000,20000,6000,8000,12000,16000}
 local known={} for _,d in ipairs(OWN) do known[d]=true end
 local all={} for _,c in ipairs(FindAllOf("FoliageInstancedStaticMeshComponent") or {}) do if valid(c) and c.InstanceEndCullDistance>0 and (c.InstanceEndCullDistance%10>0 or known[c.InstanceEndCullDistance]) then all[#all+1]=c end end
 local function give(x) row:ApplyNewValue(x,false,false) row.Slider:SetValue(x) end
 local function census(x) local right,wrong,example=0,0,"" for _,c in ipairs(all) do if valid(c) then local e=c.InstanceEndCullDistance local p=e%10
  local own=p>0 and OWN[p] or e if math.abs(e-own*x)<=13 then right=right+1 else wrong=wrong+1 example=own.."=>"..e end end end return right,wrong,example end

 KompShrub="still at work"
 give(2)
 local began,state,at,line=os.clock(),0,0,"" local shown,trace,t0="","",os.clock()
 local loop loop=LoopInGameThreadAfterFrames(1,function()
  local ok,err=pcall(function()
   local v=("%.2f/%.2f"):format(row:GetCurrentWidgetValue(),row.Slider.SettingData.Value) if v~=shown then shown=v trace=trace.." "..("%.0f"):format((os.clock()-t0)*1000)..":"..v end
   local ms=(os.clock()-began)*1000
   if state==0 then local right,wrong=census(2)
     if right>0 then line=("away at %.0f ms, %d laid, %d to come"):format(ms,right,wrong) give(1) state,at=1,0 end
   elseif state==1 then at=at+1 if at==3 then give(2) line=line..("; back at %.0f ms"):format(ms) state=2 began=os.clock() end
   elseif state==2 and ms>4000 then local r,w,e=census(2) KompShrub=line.."; values"..trace.."; 4 s later right "..r.." wrong "..w.." "..e state=3 CancelDelayedAction(loop) end
   if state==0 and ms>3000 then KompShrub="the pass never began" state=3 CancelDelayedAction(loop) end
  end) if not ok then KompShrub="FAULT "..tostring(err) CancelDelayedAction(loop) end end)
 return "started, groups "..#all
