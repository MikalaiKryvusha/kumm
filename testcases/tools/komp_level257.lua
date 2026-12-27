-- Replay of bug 257 away from the game: komp_level257.lua <KrinikOblivionGraphics/Scripts/main.lua> [broken]
-- A quality level changes the engine, the sliders of its group have to follow. The model below keeps three values for
-- each slider: engine, saved, shown. Levels come from the game's Scalability files (inventory of 21 December).
-- With "broken" a copy of the script with one part removed is loaded each time, every copy has to fail.
-- GAP: how the real GetCurrentWidgetValue, the revert of Cancel and the frame of the console variable behave is
-- modelled, only a run in the game proves it (cases G7 and G10 to G13 of TC_komp042_options).
local path,broken=arg[1],arg[2]=="broken"
local source=assert(io.open(path,"rb")):read("a"):gsub("\r\n","\n")
local GROUPS={
    FoliageQuality={["foliage.DensityScale"]={0,.4,.8,1},["grass.DensityScale"]={.4,.4,.8,1}},
    EffectsQuality={["r.Nanite.MaxPixelsPerEdge"]={2,1.5,1.5,1}},
    ShadowQuality={["r.Shadow.DistanceScale"]={.6,.7,.85,1},["r.LightMaxDrawDistanceScale"]={.9,.95,1,1},
        ["r.Shadow.Virtual.SMRT.RayCountDirectional"]={4,4,4,16}},
}
local RANGES={["foliage.DensityScale"]={.1,1,.05},["grass.DensityScale"]={.2,2,.05},["r.Nanite.MaxPixelsPerEdge"]={.5,1.5,.05},
    ["r.Shadow.DistanceScale"]={.4,1.5,.05},["r.LightMaxDrawDistanceScale"]={.5,5,.1},
    ["r.Shadow.Virtual.SMRT.RayCountDirectional"]={0,16,1},["r.Color.Mid"]={.4,.6,.01},
    ["Altar.GraphicsOptions.FrameRateLimit"]={0,240,5}}
-- Pack 0.4.6: further sliders, their groups and tracks. A script from before them is checked as before.
local FOG="KrinikOblivionGraphics.FogDistance"
local FURTHER={["r.Shadow.Virtual.SMRT.RayCountLocal"]={"ShadowQuality",{4,4,4,8},{0,16,1}},
    ["r.VolumetricFog.GridPixelSize"]={"ShadowQuality",{8,8,16,8},{4,16,1}},
    ["fx.Niagara.QualityLevel"]={"EffectsQuality",{0,1,2,3},{0,4,1}}}
local further=source:find("KrinikOblivionGraphics.FogDistance",1,true)~=nil      -- since 0.4.6, known by the slider itself and no more by a word of the table
if further then
    RANGES[FOG]={.25,3,.05} RANGES["r.MotionBlur.Scale"]={0,1,.05}
    local known=0
    for name,row in pairs(FURTHER) do
        if source:find('["'..name..'"]={',1,true) then
            known=known+1
            GROUPS[row[1]]=GROUPS[row[1]] or {}
            GROUPS[row[1]][name]=row[2]
            RANGES[name]=row[3]
        else FURTHER[name]=nil end
    end
    assert(known>0)
end
local function float(x) return (string.unpack("<f",string.pack("<f",x))) end
local function near(a,b) return math.abs(a-b)<.001 end

local function run(code)
    local engine,saved,rows,level,later,applied,errors={},{},{},{},{},0,{}
    -- graphics_sliders.py prepends one build announcement to the packaged script.
    local banner=code:match('^print%("(%[KrinikOblivionGraphics %d+%.%d+%.%d+ build %d+ %d%d%d%d%-%d%d%-%d%dT[%d:+%.Z%-]+%])"%)\n')
    local hook,back,built
    local forced=0
    local function named(name) return function() return {GetFName=function() return {ToString=function() return name end} end} end end
    local function yes() return true end
    local env=setmetatable({
        require=function() return setmetatable({key="KrinikOblivionGraphics.WaterRays",active=yes},{__index=function() return function() end end}) end, -- menu.lua and WaterRays.lua have models of their own, the menu is open
        MakeActionHandle=yes, RetriggerableExecuteInGameThreadWithDelay=function() end, -- a number that is kept back never comes here
        RegisterHook=function(p,pre,post) if p:find(":ApplyNewValue",1,true) then hook=pre elseif p:find(":RevertSettingToLastChange",1,true) then back=post end end,
        ModRef={GetSharedVariable=function(_,k) return engine[k] end,SetSharedVariable=function(_,k,v) engine[k]=v end}, -- the script of the fog, it is no part of the engine
        NotifyOnNewObject=function(p,f) if p:find("Settings_Slider",1,true) then built=f end end, FindFirstOf=function() end, ExecuteInGameThread=function(f) f() end, FText=function(s) return s end,
        ExecuteInGameThreadAfterFrames=function(_,f) later[#later+1]=f end,
        print=function(s)
            if banner and s==banner then banner=nil return end
            errors[#errors+1]=s
        end,
        FindAllOf=function(c) if c=="WBP_Modern_Settings_SliderWidget_C" then return rows end end,
        StaticFindObject=function() return {IsValid=yes,GetAddress=function() return 1 end,
            GetConsoleVariableFloatValue=function(_,n) return n==FOG and 0 or engine[n] end,
            ExecuteConsoleCommand=function(_,_,line) local n,x=line:match("^(%S+) (%S+)$"); engine[n]=float(tonumber(x)) forced=forced+1 end} end,
    },{__index=_G})
    assert(load(code,"main.lua","t",env))()
    assert(not banner,"missing build announcement")
    -- The native call: the hook sees the value first, then the engine and the saved setting take it.
    local function native(w,x,store)
        local v=float(x)
        -- What a row with fixed choices is asked: is it the switch of the water? A group of the game is none.
        w.GetSettingRow=w.GetSettingRow or function() return {StepProperties={Steps={{get=function() return {Command={ConsoleCommand={ToString=function() return "sg.FoliageQuality 0" end}}} end}}}} end
        hook({get=function() return w end},{get=function() return v end,set=function(_,n) v=n end})
        store(v)
    end
    local byName={}
    for name,r in pairs(RANGES) do
        local s={IsValid=yes,GetClass=named("WBP_Modern_Settings_Slider_C"),SettingData={Value=0,
            CVAR={ToString=function() return name end},ScrollbarValueProperties={MinValue=float(r[1]),MaxValue=r[2],StepSize=float(r[3])}}}
        s.EditableText={IsValid=yes,GetParent=function() end,UpdateTextNumber=function(_,n) s.text=math.floor(n*100)/100 end,
            GetEditableText=function() return {IsValid=function() return false end,SetText=function() end} end}
        function s:SetValue(x) self.SettingData.Value=float(x) end
        function s:GetAddress() return self end
        local w={IsValid=yes,Slider=s,GetClass=named("WBP_Modern_Settings_SliderWidget_C"),GetParent=function() return {IsValid=yes} end}
        function w:GetAddress() return self end
        function w:GetCurrentWidgetValue() return saved[name] end
        function w:ApplyNewValue(x,popup,other)
            assert(popup==false and other==false and name~=FOG,"a level has touched the fog")
            applied=applied+1
            -- Observed on 22 December: the row already holds the number, then the engine is left alone.
            native(self,x,function(v) if not near(saved[name],v) then engine[name],saved[name]=v,v end end)
        end
        -- The row of an earlier visit, as traced in the game on 22 December: no parent, an old number on the slider, and
        -- every change through it ends with the lower end of the track in the engine.
        local old={IsValid=yes,Slider={IsValid=yes,GetClass=s.GetClass,EditableText=s.EditableText,SetValue=function() end,
            SettingData={Value=float(r[2]),CVAR=s.SettingData.CVAR,ScrollbarValueProperties=s.SettingData.ScrollbarValueProperties}},
            GetClass=w.GetClass,GetParent=function() return {IsValid=function() return false end} end}
        function old:ApplyNewValue() applied=applied+1; engine[name],saved[name]=float(r[1]),float(r[1]) end
        rows[#rows+1]=old
        rows[#rows+1],byName[name]=w,w
    end
    local function own(name,x) -- the player drags a slider
        engine[name],saved[name]=float(x),float(x); byName[name].Slider:SetValue(x)
    end
    local function step(class,values) -- a click on a level, values: group -> index 0 to 3
        for group,i in pairs(values) do
            local w={GetClass=named(class),GetCurrentWidgetValue=function() return level[group] end}
            native(w,i,function(v)
                level[group]=v
                for name,l in pairs(GROUPS[group]) do engine[name]=float(l[i+1]) end
            end)
        end
    end
    local function frames()
        local passes=#later
        local list=later; later={}
        for _,f in ipairs(list) do f() end
        return passes
    end
    local function equal(name,x)
        assert(near(engine[name],x),name.." engine "..engine[name].." expected "..x)
        assert(near(saved[name],x),name.." saved "..saved[name].." expected "..x)
        assert(near(byName[name].Slider.SettingData.Value,x),name.." shown "..byName[name].Slider.SettingData.Value)
    end
    local STEPS,PRESETS="WBP_Modern_Settings_StepsWidget_C","WBP_Modern_Settings_PresetsWidget_C"
    for group in pairs(GROUPS) do level[group]=2 end
    for name,x in pairs({["foliage.DensityScale"]=.8,["r.Nanite.MaxPixelsPerEdge"]=1.5,["r.Shadow.DistanceScale"]=1,
        ["r.LightMaxDrawDistanceScale"]=3,["r.Shadow.Virtual.SMRT.RayCountDirectional"]=16,["r.Color.Mid"]=.5,
        ["Altar.GraphicsOptions.FrameRateLimit"]=245}) do own(name,x) end
    if further then for name,row in pairs(FURTHER) do own(name,row[2][3]) end own(FOG,1) own("r.MotionBlur.Scale",1) engine["r.MotionBlurQuality"]=2 end
    engine["Altar.GraphicsOptions.FrameRateLimit"]=0

    -- The repro of the bug: own grass 1.15, then Medium, High, Ultra, High.
    own("grass.DensityScale",1.15)
    for _,want in ipairs({{1,.4},{2,.8},{3,1},{2,.8}}) do
        step(STEPS,{FoliageQuality=want[1]})
        frames()
        equal("grass.DensityScale",want[2]); equal("foliage.DensityScale",want[2])
        assert(near(byName["grass.DensityScale"].Slider.text,want[2]))
    end
    -- A number chosen after the level stays.
    own("grass.DensityScale",1.15); equal("grass.DensityScale",1.15)
    -- The same level applied again is not a choice: the player's number survives in the engine and in the file.
    local before=applied
    native({GetClass=named(STEPS),GetCurrentWidgetValue=function() return 2 end},2,function() end)
    assert(frames()==1 and applied==before)
    equal("grass.DensityScale",1.15)
    native({GetClass=named(STEPS),GetCurrentWidgetValue=function() return 2 end},2,function()
        for name,l in pairs(GROUPS.FoliageQuality) do engine[name]=float(l[3]) end
    end)
    frames()
    equal("grass.DensityScale",1.15)
    -- Reset after a level: the game puts the level and its sliders back, the group writes its own light distance.
    step(STEPS,{ShadowQuality=1}); frames()
    level.ShadowQuality=2
    for name,l in pairs(GROUPS.ShadowQuality) do engine[name]=float(l[3]) end
    own("r.Shadow.DistanceScale",1); own("r.Shadow.Virtual.SMRT.RayCountDirectional",16)
    native({GetClass=named(STEPS),GetCurrentWidgetValue=function() return 2 end},2,function() end)
    frames()
    equal("r.LightMaxDrawDistanceScale",3); equal("r.Shadow.DistanceScale",1); equal("r.Shadow.Virtual.SMRT.RayCountDirectional",16)
    equal("grass.DensityScale",1.15)
    -- A choice that comes while a pass without a choice waits is not lost.
    native({GetClass=named(STEPS),GetCurrentWidgetValue=function() return 2 end},2,function() end)
    step(STEPS,{FoliageQuality=3})
    assert(frames()==1)
    equal("grass.DensityScale",1)
    step(STEPS,{FoliageQuality=2}); frames(); own("grass.DensityScale",1.15)
    -- Levels outside the track.
    step(STEPS,{FoliageQuality=0,EffectsQuality=0})
    assert(frames()==1,"one pass serves several groups")
    equal("foliage.DensityScale",.1); equal("r.Nanite.MaxPixelsPerEdge",1.5); equal("grass.DensityScale",.4)
    -- The distance of lights belongs to the pack.
    step(STEPS,{ShadowQuality=3}); frames()
    equal("r.LightMaxDrawDistanceScale",3); equal("r.Shadow.DistanceScale",1)
    step(STEPS,{ShadowQuality=1}); frames()
    equal("r.LightMaxDrawDistanceScale",3); equal("r.Shadow.DistanceScale",.7); equal("r.Shadow.Virtual.SMRT.RayCountDirectional",4)
    -- A preset, all groups in one pass.
    step(PRESETS,{ShadowQuality=2,FoliageQuality=3,EffectsQuality=3})
    assert(frames()==1)
    equal("foliage.DensityScale",1); equal("r.Nanite.MaxPixelsPerEdge",1); equal("r.Shadow.DistanceScale",.85)
    -- Neighbours: a variable outside the groups, the frame limit and its extra stop.
    equal("r.Color.Mid",.5)
    assert(engine["Altar.GraphicsOptions.FrameRateLimit"]==0 and byName["Altar.GraphicsOptions.FrameRateLimit"].Slider.SettingData.Value==245)
    if further then
        -- The page is built anew: the game applies the quality levels once more, and after them no slider that stands on the default of its table, 16 rays of the sun on High.
        -- Seen in the game on 24 December 2026, run p301: 4 in the row and in the file, 8 in the engine, also after the page was left. KUMM bug 301.
        local sun="r.Shadow.Virtual.SMRT.RayCountDirectional"
        step(STEPS,{ShadowQuality=2}); frames(); own(sun,16)
        for name,l in pairs(GROUPS.ShadowQuality) do engine[name]=float(l[3]) end
        local calls=applied
        built() built()
        assert(frames()==1,"one pass for a page, not one for each slider")
        equal(sun,16); equal("r.LightMaxDrawDistanceScale",3); equal("r.Shadow.DistanceScale",.85)
        assert(applied==calls,"a page that opens has changed a number of the player")
        forced=0 built() frames()
        assert(forced==0,"a page without a difference has written into the engine")
        -- The fog hears a number of the player at once, also when he takes it back, and no level changes it.
        local fog=byName[FOG]
        native(fog,2.35,function(v) saved[FOG]=v fog.Slider:SetValue(v) end)
        equal(FOG,2.35)
        step(PRESETS,{ShadowQuality=1}); frames()
        equal(FOG,2.35); equal("r.Shadow.Virtual.SMRT.RayCountLocal",4)
        step(STEPS,{ShadowQuality=3}); frames()
        equal("r.Shadow.Virtual.SMRT.RayCountLocal",8)
        -- Every further slider follows each level of its group, and the fog, which no engine knows, stays.
        for name,row in pairs(FURTHER) do
            local before=level[row[1]]
            for i=0,3 do
                step(STEPS,{[row[1]]=i}) frames()
                equal(name,row[2][i+1]) equal(FOG,2.35)
            end
            step(STEPS,{[row[1]]=before}) frames()
        end
        -- The strength of the blur is ours, its switch is the game's: no number and no level of ours moves the switch, on or off.
        local strength=byName["r.MotionBlur.Scale"]
        for _,switch in ipairs({2,0}) do
            engine["r.MotionBlurQuality"]=switch
            for _,x in ipairs({.35,0,.8}) do
                native(strength,x,function(v) engine["r.MotionBlur.Scale"],saved["r.MotionBlur.Scale"]=v,v strength.Slider:SetValue(v) end)
                assert(engine["r.MotionBlurQuality"]==switch,"blur "..x.." has moved the switch of the game")
            end
            step(PRESETS,{ShadowQuality=1}); frames()
            equal("r.MotionBlur.Scale",.8)
            assert(engine["r.MotionBlurQuality"]==switch,"a level has moved the switch of the game")
        end
        saved[FOG]=float(.5) fog.Slider:SetValue(.5) back({get=function() return fog end}) -- the game moves the slider itself
        assert(near(engine[FOG],.5),"the fog has not heard that the number was taken back")
        local lamps="r.Shadow.Virtual.SMRT.RayCountLocal"
        saved[lamps]=3 local was=engine[lamps]
        back({get=function() return byName[lamps] end})
        assert(engine[lamps]==was and near(engine[FOG],.5),"the way back of another row has touched something")
        saved[lamps]=was
    end
    -- A second pass finds nothing to do, and a widget that is gone does not stop the others.
    before=applied
    step(STEPS,{EffectsQuality=2}); step(STEPS,{EffectsQuality=3}); frames()
    assert(applied==before,"no call without a difference")
    table.insert(rows,1,{IsValid=function() return false end})
    step(STEPS,{FoliageQuality=1}); frames()
    equal("grass.DensityScale",.4)
    assert(#errors==0,errors[1])
end

-- A red baseline must never count as detection of every mutation.
run(source)
if not broken then
    print("PASS: repro, same level, three groups out of range or owned by the pack, preset, neighbours, repeat")
    return
end
local function without(a,b)
    local i,j=source:find(a,1,true)
    assert(i and not source:find(a,j+1,true),"anchor: "..a)
    return source:sub(1,i-1)..b..source:sub(j+1)
end
local MUTANTS={
    {"unexpected log message","local slider = ",'print("unexpected warning")\nlocal slider = '},
    {"no follow at all","\n    levelChanged(w,v)\n","\n"},
    {"the same level counts as a choice","math.abs(w:GetCurrentWidgetValue()-v:get())>=0.5","true"},
    {"a choice during a waiting pass is lost","pending=pending or other return end","return end"},
    {"the engine is not forced","                force(k,s,name,x)\n",""},
    {"no clamp","math.max(bounds.MinValue,math.min(n,bounds.MaxValue))","n"},
    {"lights follow the level","name~=lights and ",""},
    {"nothing saved","pcall(row.ApplyNewValue,row,x,false,false)","true"},
    {"slider not moved","    if not ok then error(err) end\n    s:SetValue(x)\n","    if not ok then error(err) end\n"},
    {"label not drawn","    if not ok then error(err) end\n    s:SetValue(x)\n    label(s,x,name)\n","    if not ok then error(err) end\n    s:SetValue(x)\n"},
    {"the grass of a level is kept back","    if passing then return end\n",""},
    {"no presets",' and class~="WBP_Modern_Settings_PresetsWidget_C"'," "},
    {"one pass per group","    if pending~=nil then pending=pending or other return end\n",""},
    {"frame limit included","if bounds and name~=limit then","if bounds then"},
    {"pages of earlier visits","if parent and parent:IsValid() then list","if true then list"},
    {"only the first time","        pending=nil\n",""},
}
if further then
    -- 0.4.6 speaks to the fog by its name, the module after it through the table of numbers no engine knows.
    local table_of=source:find("local hands = {",1,true)~=nil
    local tell=table_of and "    if name and hands[name] then act(name,n) end\n" or "    if name==fog then ModRef:SetSharedVariable(fog,n) end\n"
    local ask=table_of and "    if hands[name] then return held[name] or 1 end\n" or "    if name==fog then return ModRef:GetSharedVariable(fog) or 1 end\n"
    local all=table_of and "    if name then act(fog,n) end\n" or "    if name then ModRef:SetSharedVariable(fog,n) end\n"
    MUTANTS[#MUTANTS+1]={"the opened page leaves the numbers of the levels in the engine","        ok,err=pcall(follow,false)\n",""}
    for _,m in ipairs({{"the blur moves the switch of the game",tell,tell:sub(1,-2).." if name=='r.MotionBlur.Scale' then StaticFindObject('/Script/Engine.Default__KismetSystemLibrary'):ExecuteConsoleCommand(FindFirstOf('Engine'),'r.MotionBlurQuality 4',nil,true) end\n"},{"the fog is asked in the engine",ask,""},
        {"the fog does not hear the row","    own(w,v:get())\n",""},{"every row speaks to the fog",tell,all},
        {"the fog does not hear the way back","own(w,w:GetCurrentWidgetValue())","local _=w"}}) do MUTANTS[#MUTANTS+1]=m end
end
for _,m in ipairs(MUTANTS) do
    local ok,err=pcall(run,without(m[2],m[3]))
    assert(not ok,"not caught: "..m[1])
    print("caught: "..m[1].." · "..tostring(err):sub(1,90))
end
print("PASS: "..#MUTANTS.." broken versions caught")
