local out=assert(io.open(assert(Fade122Output),"w"))
out:write("sec,menu,panel,row,container,logo,button,version,visible,active,stage,native,parent,grand,title,prompt,promptParent,titleAlpha,nativeVisible,nativeAlpha,logos,feedbacks\n")
local function value(w)
    return w and w:IsValid() and w:GetRenderOpacity() or -1
end
local start=os.clock()
local last=0
BenchFrameExtra=function(now)
    local elapsed=os.clock()-start
    if elapsed>45 or Fade122Stop then
        out:close()
        BenchFrameExtra=nil
        return
    end
    local m=FindFirstOf("WBP_LegacyMenu_Main_C")
    if not m or not m:IsValid() then return end
    local p=m.MainMenuCanvas
    if not p or not p:IsValid() then return end
    local l,b
    local logos,feedbacks=0,0
    for i=0,p:GetChildrenCount()-1 do
        local w=p:GetChildAt(i)
        if w and w:IsValid() then
            local name=w:GetFName():ToString()
            if name=="KrinikManagerLogo" then l=w;logos=logos+1 end
            if name:find("WBP_MainMenu_Button_Wrapper",1,true) then b=w;feedbacks=feedbacks+1 end
        end
    end
    local row=m.ButtonLayout
    local native=m.Logo
    local parent=native and native:IsValid() and native:GetParent() or nil
    local grand=parent and parent:IsValid() and parent:GetParent() or nil
    local page=m.OnboardingMenu
    local title=page and page:IsValid() and page:GetCurrentPage() or nil
    local press=title and title:IsValid() and title:GetClass():GetFName():ToString():find("TitleScreen") and title.PressText or nil
    local pressParent=press and press:IsValid() and press:GetParent() or nil
    local function alpha(x)
        if not x or not x:IsValid() then return -1 end
        local v=x.ColorAndOpacity.A
        if type(v)~="number" then v=v:get() end
        return v
    end
    local ta=press and alpha(title) or -1
    local na=alpha(native)
    out:write(string.format("%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%d,%d,%d,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%d,%.6f,%d,%d\n",
         elapsed,value(m),value(p),value(row),value(m.ButtonPanel),value(l),value(b),value(m.Version),
         (row and row:IsValid() and row:IsVisible()) and 1 or 0,m:IsVisible() and 1 or 0,Fade122Stage or 0,value(native),value(parent),value(grand),value(title),value(press),value(pressParent),ta,native and native:IsValid() and native:IsVisible() and 1 or 0,na,logos,feedbacks))
    if elapsed-last>.25 then out:flush() last=elapsed end
end
return "monitor"
