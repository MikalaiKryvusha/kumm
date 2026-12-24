-- Replay the actual native pre-hook's numeric conversion away from the game.
local before, after, layout, init, apply
function RegisterHook(path, pre, post)
    if path:find("Slider:HandleOnValueChanged",1,true) then before,after=pre,post end
    if path:find(":SetSliderProperties",1,true) then layout=pre end
    if path:find(":InitializeSlider",1,true) then init=pre end
    if path:find(":ApplyNewValue",1,true) then apply=pre end
end
local actual=0
function StaticFindObject(path)
    return {path=path,IsValid=function()return true end,GetAddress=function()return 1 end,
        GetConsoleVariableFloatValue=function()return actual end}
end
function FText(s) return s end
function ExecuteInGameThread(cb) cb() end
function NotifyOnNewObject() end
function FindFirstOf() end
package.preload.menu=function() return setmetatable({},{__index=function() return function() end end}) end -- the transparent menu has its own stand
package.preload.plants=package.preload.menu -- and so have the shrubs
package.preload.WaterRays=function() return setmetatable({key="KrinikOblivionGraphics.WaterRays"},{__index=function() return function() end end}) end -- so has the water
local class={GetFName=function()return {ToString=function()return "WBP_Modern_Settings_Slider_C" end}end}
local w={GetClass=function()return class end,IsValid=function()return true end}
local ref={get=function()return w end}
local function number(key,lo,hi,step,x,previous)
    w.SettingData={CVAR={ToString=function()return key end},Value=previous or 0,
        ScrollbarValueProperties={MinValue=lo,MaxValue=hi,StepSize=step}}
    local result
    before(ref,{get=function()return x end,set=function(_,value) result=value end})
    return result
end
dofile(assert(arg[1]))
assert(before and after)
local function float(x) return (string.unpack("<f",string.pack("<f",x))) end
for i=4,40 do
    local x=number("grass.DensityScale",float(.2),2,float(.05),i/20)
    assert(math.floor(float(x)*100)==i*5, i)
end
for i=0,16 do
    assert(number("r.Shadow.Virtual.SMRT.RayCountDirectional",0,16,1,i+.1)==i)
end
assert(not number("Altar.FirstPersonFOV",60,140,1,86))
assert(not number("grass.DensityScale",.2,2,0,.8))
-- All hundredths must survive the native float conversion and truncation.
for _,range in ipairs({
    {"r.SkylightIntensityMultiplier",25,100,5},
    {"r.Color.Mid",40,60,1},
    {"r.EyeAdaptation.LensAttenuation",65,100,1},
}) do
    local name,first,last,step=table.unpack(range)
    assert(not number(name,first/100,last/100,0,first/100))
    for i=first-step,last+step,step do
        local n=number(name,float(first/100),float(last/100),float(step/100),float(i/100))
        assert(n and math.floor(float(n)*100)==math.max(first,math.min(last,i)),name.." "..i)
    end
end
-- Pack 0.4.6: every stop of the further tracks, both ways past the ends. A script from before them does not know the names and leaves the number alone.
local further=0
for _,range in ipairs({
    {"KrinikOblivionGraphics.ShrubDistance",40,200,5},{"KrinikOblivionGraphics.TextureSharpness",0,200,5},{"fx.Niagara.QualityLevel",0,400,100},{"r.Shadow.Virtual.SMRT.RayCountLocal",0,1600,100},{"r.VolumetricFog.GridPixelSize",400,1600,100},
    {"r.MotionBlur.Scale",0,100,5},{"KrinikOblivionGraphics.FogDistance",25,300,5},
}) do
    local name,first,last,step=table.unpack(range)
    if number(name,float(first/100),float(last/100),float(step/100),float(first/100)) then
        for i=first-step,last+step,step do
            local want=math.max(first,math.min(last,i))
            local n=number(name,float(first/100),float(last/100),float(step/100),float(i/100))
            assert(n and math.floor(float(n)*100)==want,name.." "..i)
            n=number(name,float(first/100),float(last/100),float(step/100),float((i+step*.4)/100))
            assert(math.floor(float(n)*100)==want,name.." a pull near "..i)
        end
        further=further+1
    end
end
local cap="Altar.GraphicsOptions.FrameRateLimit"
local position,shown,scale=nil,nil,1
local fontCalls=0
-- The sign comes from a font that has it, the digits from the font of the menu. Values read in the game, 22 December.
local font={FontObject={path="Font_Robinson_Localized"},TypefaceFontName={ToString=function() return "Medium" end}}
function FName(s) return {ToString=function() return s end} end
local function sign() return shown=="∞" and font.FontObject.path=="/Engine/EngineFonts/Roboto.Roboto" and font.TypefaceFontName:ToString()=="Bold" and scale==1.2 end
local function digits(n) return shown==n and font.FontObject.path:find("Font_Robinson_Localized",1,true) and font.TypefaceFontName:ToString()=="Medium" and scale==1 end
local row={Slider=w,GetClass=function()return {GetFName=function()return {ToString=function()
    return "WBP_Modern_Settings_SliderWidget_C" end}end}end}
local parent={get=function()return row end}
local function param(v)
    return {get=function()return v end,set=function(_,n)v=n end}
end
function w:SetValue(x) position=x end
w.EditableText={IsValid=w.IsValid,GetParent=function()end,
    GetEditableText=function() return {SetText=function(_,s)shown=s end,IsValid=function() return true end,WidgetStyle={Font=font},
        SetRenderScale=function(_,v)scale=v.X; assert(v.X==v.Y) end,SetFont=function(_,f)assert(f==font); fontCalls=fontCalls+1 end} end,
    UpdateTextNumber=function(_,n)shown=math.floor(n) end}
assert(init and apply)
for _,maximum in ipairs({200,240}) do
    local unlimited=maximum+5
    local steps=(unlimited-30)//5
    for _,legacy in ipairs({0,15,75,200,205,235,240}) do
        actual=legacy
        number(cap,0,maximum,5,75,legacy)
        local lo,hi,start=param(0),param(maximum),param(legacy)
        init(ref,lo,hi,param(5),start)
        assert(lo:get()==30 and hi:get()==unlimited)
        assert(start:get()==(legacy==0 and unlimited or math.max(30,math.min(legacy,maximum))))
        w.SettingData.Value=start:get()
        layout(ref)
        layout(ref)
        assert((legacy==0 and sign() or legacy~=0 and digits(legacy)))
        assert(w.SettingData.Value==start:get())
    end
    assert(not number(cap,0,maximum,0,unlimited))
    for i=0,2*steps do
        local x=unlimited-math.abs(i-steps)*5
        local drawn=number(cap,0,maximum,5,x+.12,actual)
        assert(drawn==x)
        local dispatched=param(drawn)
        apply(parent,dispatched)
        actual=dispatched:get()
        assert(actual==(x==unlimited and 0 or x),x)
        after(ref)
        assert(position==x and (actual==0 and sign() or actual~=0 and digits(actual)))
    end
    assert(number(cap,0,maximum,5,2)==30 and number(cap,0,maximum,5,maximum+2.49)==maximum)
    assert(number(cap,0,maximum,5,maximum+2.51)==unlimited)
end
local other=param(205)
number("Altar.FirstPersonFOV",60,140,1,86)
apply(parent,other)
assert(other:get()==205)
assert(number("r.Nanite.MaxPixelsPerEdge",.5,1.5,.05,2)==1.5)
print("PASS: 37 grass steps, 17 shadow counts, 36 and 44 cap positions both ways, infinity, legacy, malformed bounds, native FOV, further tracks: "..further)
