-- Replay of bug 272 away from the game: komp_first272.lua <KrinikOblivionGraphics/Scripts/main.lua> [broken]
-- A player comes from a pack without the sliders. The game has put the table default, the number of the High level, on
-- every slider. The first start has to give each slider the number of the player's own quality level, once.
-- With "broken" copies of the script with one part changed are loaded, every copy has to fail.
-- GAP: the maps and the two calls of AltarGameUserSetting are modelled after run low1 of 22 December. That the game keeps
-- the mark on the disk and applies the numbers is proven in the game only.
local path,broken=arg[1],arg[2]=="broken"
local source=assert(io.open(path,"rb")):read("a"):gsub("\r\n","\n")
local DEFAULT={["grass.DensityScale"]="0.80",["foliage.DensityScale"]="0.80",["grass.CullDistanceScale"]="1.00",["r.ViewDistanceScale"]="0.80",
    ["r.Nanite.MaxPixelsPerEdge"]="1.50",["r.Shadow.DistanceScale"]="1.00",["r.Shadow.Virtual.SMRT.RayCountDirectional"]="16",
    ["r.LightMaxDrawDistanceScale"]="3.0",["r.Color.Mid"]="0.50"}
local GROUPS={"ViewDistanceQuality","EffectsQuality","FoliageQuality","ShadowQuality"}
-- Measured in the game at 21:25: grass, shrubs, grass distance, objects, Nanite, shadow distance, rays.
local ORDER={"grass.DensityScale","foliage.DensityScale","grass.CullDistanceScale","r.ViewDistanceScale","r.Nanite.MaxPixelsPerEdge",
    "r.Shadow.DistanceScale","r.Shadow.Virtual.SMRT.RayCountDirectional"}
local GAME={{.4,0,.8,.2,2,.6,4},{.4,.4,.8,.5,1.5,.7,4},{.8,.8,1,.8,1.5,.85,4},{1,1,1,1,1,1,16}}
local TRACK={["foliage.DensityScale"]={.1,1},["r.Nanite.MaxPixelsPerEdge"]={.5,1.5}}

-- Pack 0.4.6 brings further sliders. A player of 0.4.2 to 0.4.5 has the mark already, he gets these and nothing else. A script from before them is checked as before.
local FURTHER={{"foliage.CullDistanceScale","1.00",{.8,.8,1,1}},{"r.Shadow.Virtual.SMRT.RayCountLocal","4",{4,4,4,8}},{"r.VolumetricFog.GridPixelSize","16",{8,8,16,8}},
    {"r.MaxAnisotropy","4",{0,2,4,8}},{"r.EmitterSpawnRateScale","0.50",{.1,.25,.5,1}}}
local FOG,MARK="KrinikOblivionGraphics.FogDistance","KrinikOblivionGraphics.Levels"
local LATER={}
local WRITES=source:match('mark%.%." (%d)"')      -- the mark this script leaves: 1 before 0.4.6, 2 in 0.4.6, 3 after it
local SINCE={}                                    -- the mark with which a further slider came
if WRITES~="1" then
    if source:find('{"TextureQuality"',1,true) then GROUPS[#GROUPS+1]="TextureQuality" end
    DEFAULT[FOG]="1.00"
    DEFAULT["r.MotionBlur.Scale"]="1.00"
    for _,row in ipairs(FURTHER) do
        if source:find('["'..row[1]..'"]={',1,true) then
            LATER[#LATER+1]=row[1] ORDER[#ORDER+1]=row[1] DEFAULT[row[1]]=row[2]
            SINCE[row[1]]=tonumber(source:match('%["'..row[1]:gsub("%.","%%.")..'"%]={[^}]-since=(%d)')) or 2
            for i=1,4 do GAME[i][#ORDER]=row[3][i] end
        end
    end
    assert(#LATER>0)
end

local function run(code)
    local function start(saved,ready)
        local log,hooks,applies,shared={},{},0,{}
        local function map(t) return {Contains=function(_,k) return t[k]~=nil end,
            Find=function(_,k) return {get=function() return {ToString=function() return t[k] end} end} end} end
        local object={IsValid=function() return ready~=false end,SavedSettings=map(saved),DefaultSavedSettings=map(DEFAULT),
            AddOrUpdateSettingsToSave=function(_,c) local k,v=c.ConsoleCommand:match("^(%S+) (%S+)$"); saved[k]=v end,
            ApplyAltarCVARSettings=function(_,force) assert(force==false); applies=applies+1 end}
        local env=setmetatable({
        require=function() return setmetatable({key="KrinikOblivionGraphics.WaterRays"},{__index=function() return function() end end}) end, -- menu.lua and WaterRays.lua have models of their own
            ModRef={SetSharedVariable=function(_,k,v) shared[k]=v end,GetSharedVariable=function(_,k) return shared[k] end},
            FindFirstOf=function(c) return c=="AltarGameUserSetting" and object or nil end,
            RegisterHook=function(p,f) hooks[p:match("[^:]+$")]=f end,NotifyOnNewObject=function() end,
            ExecuteInGameThread=function(f) f() end,ExecuteInGameThreadAfterFrames=function() end,
            StaticFindObject=function() return {IsValid=function() return false end,GetConsoleVariableFloatValue=function(_,k) return shared[k] or 0 end,
                ExecuteConsoleCommand=function(_,_,line) local k,v=line:match("^(%S+) (%S+)$") shared[k]=tonumber(v) end} end,print=function(s) log[#log+1]=s end},{__index=_G})
        assert(load(code,"main.lua","t",env))()
        return {saved=saved,log=log,shared=shared,world=function(now) if now then for k,v in pairs(now) do saved[k]=v end end hooks.OnFadeToGameBeginEventReceived() end,
            applies=function() return applies end}
    end
    local function player(level,own)
        local t={}
        for k,v in pairs(DEFAULT) do t[k]=v end
        for _,g in ipairs(GROUPS) do t["Altar.GraphicsOptions."..g]=tostring(level) end
        for k,v in pairs(own or {}) do t[k]=v end
        return t
    end
    local function clean(g,what) for _,s in ipairs(g.log) do assert(not s:find("main.lua",1,true),what..": "..s) end end
    for level=0,3 do
        local g=start(player(level))
        clean(g,"level "..level)
        for i,name in ipairs(ORDER) do
            local want,track=GAME[level+1][i],TRACK[name]
            if track then want=math.max(track[1],math.min(track[2],want)) end
            assert(math.abs(tonumber(g.saved[name])-want)<.001,("level %d: %s is %s, not %s"):format(level,name,g.saved[name],want))
        end
        assert(g.saved["r.LightMaxDrawDistanceScale"]=="3.0" and g.saved["r.Color.Mid"]=="0.50","a number of the pack changed")
        assert(g.applies()==1,"level "..level..": applied "..g.applies().." times")
    end
    -- His levels: high, high, high, ultra. They equal the defaults, so nothing is written but the mark.
    local owner=player(2,{["Altar.GraphicsOptions.ShadowQuality"]="3"})
    local g=start(owner)
    local ultra={["r.Shadow.Virtual.SMRT.RayCountLocal"]="8",["r.VolumetricFog.GridPixelSize"]="8"} -- these two start with the High level of the game
    local differ=0
    for name,v in pairs(DEFAULT) do
        if ultra[name] then differ=1 end
        assert(g.saved[name]==(ultra[name] or v),"owner's levels: "..name)
    end
    assert(g.applies()==differ,"applied "..g.applies().." times")
    -- Own numbers stay, the others follow.
    g=start(player(0,{["grass.DensityScale"]="1.15"}))
    assert(g.saved["grass.DensityScale"]=="1.15" and g.saved["r.ViewDistanceScale"]=="0.20","own number")
    -- Later starts: the player chose the default by himself on Low. It stays.
    local later=g.saved
    later["r.ViewDistanceScale"]="0.80"
    g=start(later)
    g.world()
    assert(g.saved["r.ViewDistanceScale"]=="0.80" and g.applies()==0,"the second start touched his choice")
    -- The very first start of the game: no levels yet, they are known in the world.
    local fresh=player(0)
    for _,n in ipairs(GROUPS) do fresh["Altar.GraphicsOptions."..n]=nil end
    g=start(fresh)
    assert(g.saved["r.ViewDistanceScale"]=="0.80" and g.saved["KrinikOblivionGraphics.Levels"]==nil,"decided without the levels")
    g.world({["Altar.GraphicsOptions.ViewDistanceQuality"]="0",["Altar.GraphicsOptions.EffectsQuality"]="0",
        ["Altar.GraphicsOptions.FoliageQuality"]="0",["Altar.GraphicsOptions.ShadowQuality"]="0",["Altar.GraphicsOptions.TextureQuality"]="0"})
    assert(g.saved["r.ViewDistanceScale"]=="0.20","the first world did not decide")
    clean(g,"first start")
    if #LATER>0 then
        -- A player of an earlier pack on every level. He has the mark, and he chose a default of the first seven by himself.
        for level=0,3 do
            local before=player(level,{[MARK]="1"})
            g=start(before)
            clean(g,"earlier pack, level "..level)
            for i,name in ipairs(ORDER) do
                local new=false
                for _,n in ipairs(LATER) do new=new or n==name end
                local want=new and GAME[level+1][i] or tonumber(DEFAULT[name])
                assert(math.abs(tonumber(g.saved[name])-want)<.001,("earlier pack, level %d: %s is %s, not %s"):format(level,name,g.saved[name],want))
            end
            assert(g.saved[MARK]==WRITES,"the mark is "..tostring(g.saved[MARK]))
        end
        -- Afterwards his own choice stays.
        later=g.saved
        for _,n in ipairs(LATER) do later[n]=DEFAULT[n] end
        g=start(later) g.world()
        for _,n in ipairs(LATER) do assert(g.saved[n]==DEFAULT[n] and g.applies()==0,"the next start touched "..n) end
        -- The distance of the fog goes to the script of the fog, at the start or as soon as it is known.
        assert(start(player(2,{[FOG]="2.35"})).shared[FOG]==2.35,"the fog has not heard the number")
        -- The switch of the blur is a row of the game, no start of ours writes it.
        for _,x in ipairs({"0.00","0.35","1.00"}) do
            assert(start(player(2,{["r.MotionBlur.Scale"]=x})).shared["r.MotionBlurQuality"]==nil,"we have touched the game's switch of the blur")
        end
        local unknown=player(2) unknown[FOG]=nil
        g=start(unknown) clean(g,"no fog yet")
        assert(g.shared[FOG]==nil)
        g.world({[FOG]="0.50"})
        assert(g.shared[FOG]==.5,"the first world did not tell the fog")
    end
    if #LATER>1 then
        -- A row that is not on the page, WAITING in graphics_sliders.py: nobody waits for its number, the others are set and the mark is written.
        local kept
        for _,gone in ipairs(LATER) do
            kept,DEFAULT[gone]=DEFAULT[gone],nil
            local before=player(3,{[MARK]="1"}) before[gone]=nil
            g=start(before)
            clean(g,"without "..gone)
            assert(g.saved[gone]==nil and g.saved[MARK]==WRITES,"a row that is not there holds the others up: "..gone)
            for i,name in ipairs(ORDER) do
                local new=false
                for _,n in ipairs(LATER) do new=new or n==name end
                if new and name~=gone then assert(math.abs(tonumber(g.saved[name])-GAME[4][i])<.001,"without "..gone.." "..name.." is "..g.saved[name]) end
            end
            DEFAULT[gone]=kept
        end
        -- A player of 0.4.6, mark 2, on every level: he gets what came after it, and what he has chosen for the lamps stays, the default too.
        for level=0,3 do
            g=start(player(level,{[MARK]="2"}))
            clean(g,"0.4.6, level "..level)
            for i,name in ipairs(ORDER) do
                local want=(SINCE[name] or 1)>2 and GAME[level+1][i] or tonumber(DEFAULT[name])
                assert(math.abs(tonumber(g.saved[name])-want)<.001,("0.4.6, level %d: %s is %s, not %s"):format(level,name,g.saved[name],want))
            end
            assert(g.saved[MARK]==WRITES)
        end
    end
    -- An unknown level and a missing object change nothing and raise nothing.
    g=start(player(7)) clean(g,"level 7")
    assert(g.saved["r.ViewDistanceScale"]=="0.80","level 7")
    clean(start(player(0),false),"no object")
end

run(source)
if broken then
    local function cut(old,new) local a,b=source:find(old,1,true) assert(a,"not found: "..old) return source:sub(1,a-1)..new..source:sub(b+1) end
    local function has(text) return source:find(text,1,true)~=nil end
    local copies={
        ["no step"]=cut("adopt() bind()","bind()"),
        ["forgets the mark"]=cut('s:AddOrUpdateSettingsToSave({ConsoleCommand=mark.." '..WRITES..'"})',""),
        ["overwrites own numbers"]=cut("and now==read(default,name)",""),
        ["does not apply"]=cut("if #changes>0 then s:ApplyAltarCVARSettings(false) end",""),
        ["wrong level column"]=cut("(tonumber(level) or 9)+2","(tonumber(level) or 9)+1"),
        ["no second chance"]=has("OnFadeToGameBeginEventReceived\",adopt)") and cut("OnFadeToGameBeginEventReceived\",adopt)","OnFadeToGameBeginEventReceived\",function() end)")
            or cut("OnFadeToGameBeginEventReceived\",function()\n    adopt()\n","OnFadeToGameBeginEventReceived\",function()\n"),
        ["decides without levels"]=cut("if not level or not now then return end","if not now then return end"),
        ["the earlier mark is enough"]=#LATER>0 and cut("if done>="..WRITES.." then","if done>=1 then") or nil,
        ["the mark of 0.4.6 is enough"]=WRITES=="3" and cut("if done>=3 then","if done>=2 then") or nil,
        ["an earlier pack gets all once more"]=#LATER>0 and (WRITES=="2" and cut("if done==0 or row.later then","if true then") or cut("if done<(row.since or 1) and","if true and")) or nil,
        ["the lamps of 0.4.6 are set again"]=WRITES=="3" and cut('"8",since=2}','"8",since=3}') or nil,
        ["a row that is not there is waited for"]=WRITES=="3" and cut(' and (default:Contains(name) or not default:Contains("grass.DensityScale"))',"") or nil,
        ["the fog is not told"]=#LATER>0 and cut("adoptLevels() startOwn()","adoptLevels()") or nil,

        ["a number swapped"]=cut('"0.60","0.70","0.85","1.00"','"0.60","0.70","1.00","1.00"'),
    }
    for name,code in pairs(copies) do
        local ok,err=pcall(run,code)
        assert(not ok,"broken copy passed: "..name)
        print("red as it should be:",name,(tostring(err):gsub("^.-:%d+: ","")))
    end
end
print("komp_first272 passed")
