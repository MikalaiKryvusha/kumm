-- Replay of bug 272 away from the game: komp_first272.lua <KrinikOblivionGraphics/Scripts/main.lua> [broken]
-- A player comes from a pack without the sliders. The game has put the table default, the number of the High level, on
-- every slider. The first start has to give each slider the number of the player's own quality level, once.
-- With "broken" copies of the script with one part changed are loaded, every copy has to fail.
-- 🔴 Since bug 301 a start drops every saved name without a row, as the game does. A script that keeps its mark there is red, the released ones of 0.4.2 to 0.4.5 too.
-- Since pack 0.4.7 the file holds the numbers too, case L5 of bug 301: the settings of the game are lost and the numbers come back.
-- Since build 41 the file is written beside and renamed, and a file that broke off is known as such, judge_old.md of life21 3, point 1.
-- Optional: disk <empty scratch directory> <copy of levels.txt>. Real files and renames, injected short write.
-- GAP: the maps and the two calls of AltarGameUserSetting are modelled. Only a game run proves the visible settings.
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
local FURTHER={{"r.Shadow.Virtual.SMRT.RayCountLocal","4",{4,4,4,8}},{"r.VolumetricFog.GridPixelSize","16",{8,8,16,8}},{"fx.Niagara.QualityLevel","2",{0,1,2,3}}}
local FOG,MARK="KrinikOblivionGraphics.FogDistance","KrinikOblivionGraphics.Levels"
local SHRUBS,TEXTURES="KrinikOblivionGraphics.ShrubDistance","KrinikOblivionGraphics.TextureSharpness"      -- no group, a default like the fog
local FILE=source:match('local mark = "([^"]+%.txt)"') or "none"
local LATER={}
local WRITES=source:match('local MARK = (%d)') or source:match('f:write%("(%d)"%)') or source:match('mark%.%." (%d)"')      -- the mark this script leaves: 1 before 0.4.6, 2 in 0.4.6, 3 after it
local SINCE={}                                    -- the mark with which a further slider came
if WRITES~="1" then
    if source:find('{"TextureQuality"',1,true) then GROUPS[#GROUPS+1]="TextureQuality" end
    DEFAULT[FOG]="1.00"
    DEFAULT["r.MotionBlur.Scale"]="1.00"
    if WRITES=="3" then DEFAULT[SHRUBS],DEFAULT[TEXTURES]="1.00","1.00" end
    for _,row in ipairs(FURTHER) do
        if source:find('["'..row[1]..'"]={',1,true) then
            LATER[#LATER+1]=row[1] ORDER[#ORDER+1]=row[1] DEFAULT[row[1]]=row[2]
            SINCE[row[1]]=tonumber(source:match('%["'..row[1]:gsub("%.","%%.")..'"%]={[^}]-since=(%d)')) or 2
            for i=1,4 do GAME[i][#ORDER]=row[3][i] end
        end
    end
    assert(#LATER>0)
end

local TABLE=DEFAULT
-- The mark in a file: its first four bytes, read as the script of 0.4.6 does.
local function markOf(g) local text=g.files[FILE] return text and tostring(math.tointeger(tonumber(text:sub(1,4)) or -1)) end

local function run(code)
    -- A table of its own for every copy: a copy that fails while a row is taken out would leave it out, and all copies after it were red for that and not for their own fault.
    local DEFAULT={} for k,v in pairs(TABLE) do DEFAULT[k]=v end
    local function start(saved,ready,files,disk)
        files=files or {}
        for k in pairs(saved) do if not DEFAULT[k] and not k:find("^Altar%.") then saved[k]=nil end end      -- the load of the game
        local log,hooks,applies,shared,writes={},{},0,{},0
        local function map(t) return {Contains=function(_,k) return t[k]~=nil end,
            Find=function(_,k) return {get=function() return {ToString=function() return t[k] end} end} end} end
        local object={IsValid=function() return ready~=false end,SavedSettings=map(saved),DefaultSavedSettings=map(DEFAULT),
            AddOrUpdateSettingsToSave=function(_,c) local k,v=c.ConsoleCommand:match("^(%S+) (%S+)$"); saved[k]=v end,
            ApplyAltarCVARSettings=function(_,force) assert(force==false); applies=applies+1 end}
        local env=setmetatable({
        io={open=function(name,mode)
            if mode=="wb" then files[name]="" writes=writes+1 return {write=function(self,s) if files.full then return nil,"No space left" end files[name]=files[name]..s return self end,close=function() return true end} end
            return files[name] and {read=function(_,n) if n=="a" then return files[name] end return files[name]~="" and files[name]:sub(1,n) or nil end,close=function() end} or nil end},
        os=setmetatable({remove=function(name) if files[name]==nil then return nil,"No such file",2 end files[name]=nil return true end,
            rename=function(old,new) if files.locked then return nil,"Access denied" end if files[old]==nil or files[new]~=nil then return nil,"File exists" end files[new],files[old]=files[old],nil return true end},{__index=os}),
        require=function() return setmetatable({key="KrinikOblivionGraphics.WaterRays"},{__index=function() return function() end end}) end, -- menu.lua and WaterRays.lua have models of their own
            ModRef={SetSharedVariable=function(_,k,v) shared[k]=v end,GetSharedVariable=function(_,k) return shared[k] end},
            FindFirstOf=function(c) return c=="AltarGameUserSetting" and object or nil end,
            RegisterHook=function(p,f) hooks[p:match("[^:]+$")]=f end,NotifyOnNewObject=function() end,
            ExecuteInGameThread=function(f) f() end,ExecuteInGameThreadAfterFrames=function() end,
            StaticFindObject=function(p) return {IsValid=function() return p:find("WBP_Modern_SettingsMenu",1,true)~=nil end,GetAddress=function() return 1 end,GetConsoleVariableFloatValue=function(_,k) return shared[k] or 0 end,
                ExecuteConsoleCommand=function(_,_,line) local k,v=line:match("^(%S+) (%S+)$") shared[k]=tonumber(v) end} end,print=function(s) log[#log+1]=s end},{__index=_G})
        if disk then env.io,env.os=disk.io,disk.os end
        assert(load(code,"main.lua","t",env))()
        return {saved=saved,log=log,shared=shared,files=files,world=function(now) if now then for k,v in pairs(now) do saved[k]=v end end hooks.OnFadeToGameBeginEventReceived({get=function() end}) end,
            left=function(now) for k,v in pairs(now) do saved[k]=v end hooks.BP_OnDeactivated({get=function() end}) end,
            applies=function() return applies end,writes=function() return writes end}
    end
    local function player(level,own)
        local t={}
        for k,v in pairs(DEFAULT) do t[k]=v end
        for _,g in ipairs(GROUPS) do t["Altar.GraphicsOptions."..g]=tostring(level) end
        for k,v in pairs(own or {}) do t[k]=v end
        return t
    end
    local function clean(g,what) for _,s in ipairs(g.log) do assert(not s:find("main.lua",1,true),what..": "..s) end end
    if arg[2]=="disk" then
        local main=assert(arg[3]).."/levels.txt"
        local new=main..".new"
        local function read(p)
            local f=io.open(p,"rb")
            if not f then return end
            local s=assert(f:read("a")) assert(f:close()) return s
        end
        local function seed(p,s)
            local f=assert(io.open(p,"wb")) assert(f:write(s)) assert(f:close())
        end
        assert(not read(main) and not read(new),"use a fresh scratch directory")
        local paths={[FILE]=main,[FILE..".new"]=new}
        local fail,writes=false,0
        local disk={io={open=function(name,mode)
            local f=io.open(assert(paths[name]),mode)
            if not f or mode~="wb" then return f end
            writes=writes+1
            if not fail then return f end
            return {write=function(_,s) assert(f:write(s:sub(1,5))) return nil,"short write" end,
                    close=function() return f:close() end}
        end},os={clock=os.clock,remove=function(p) return os.remove(assert(paths[p])) end,
                 rename=function(a,b) return os.rename(assert(paths[a]),assert(paths[b])) end}}
        local function boot(level)
            local g=start(player(level),nil,nil,disk)
            clean(g,"disk") return g
        end
        local grass="grass.DensityScale"
        local original=assert(read(assert(arg[4])))
        local prefix=original:match("^(.-\ngrass%.DensityScale [^\n]+\n)")
        seed(main,assert(prefix).."r.ViewDistanceScale 0.")
        local g=boot(0)
        assert(tonumber(g.saved["r.ViewDistanceScale"])==.2 and read(main):sub(-1)=="\n")
        g.left({[grass]="1.15"})
        local complete=assert(read(main))
        assert(complete:find(grass.." 1.15 ",1,true) and not read(new))
        assert(os.rename(main,new))
        writes=0
        g=boot(0)
        assert(tonumber(g.saved[grass])==1.15 and writes==0)
        fail=true g.left({[grass]="0.55"})
        assert(writes==1 and read(main)==complete and not read(new),"lost the recovered file")
        fail=false g.left({})
        assert(writes==2 and read(main):find(grass.." 0.55 ",1,true) and not read(new))
        assert(tonumber(boot(0).saved[grass])==.55 and writes==2 and read(arg[4])==original)
        print("PASS disk: truncated row, interrupted replacement, short write, retry, cold read")
        return
    end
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
    g.left({["r.ViewDistanceScale"]="0.80"})      -- on the page, there is no other place
    g=start(later,nil,g.files)
    g.world()
    assert(g.saved["r.ViewDistanceScale"]=="0.80" and g.applies()==0,"the second start touched his choice")
    -- The very first start of the game: no levels yet, they are known in the world.
    local fresh=player(0)
    for _,n in ipairs(GROUPS) do fresh["Altar.GraphicsOptions."..n]=nil end
    g=start(fresh)
    assert(g.saved["r.ViewDistanceScale"]=="0.80" and g.files[FILE]==nil,"decided without the levels")
    g.world({["Altar.GraphicsOptions.ViewDistanceQuality"]="0",["Altar.GraphicsOptions.EffectsQuality"]="0",
        ["Altar.GraphicsOptions.FoliageQuality"]="0",["Altar.GraphicsOptions.ShadowQuality"]="0",["Altar.GraphicsOptions.TextureQuality"]="0"})
    assert(g.saved["r.ViewDistanceScale"]=="0.20","the first world did not decide")
    clean(g,"first start")
    if #LATER>0 then
        -- A player of an earlier pack on every level. The game has thrown his mark away, so he is set once more, for the last time.
        for level=0,3 do
            local before=player(level,{[MARK]="1"})
            g=start(before)
            clean(g,"earlier pack, level "..level)
            for i,name in ipairs(ORDER) do
                local want,track=GAME[level+1][i],TRACK[name]
                if track then want=math.max(track[1],math.min(track[2],want)) end
                assert(math.abs(tonumber(g.saved[name])-want)<.001,("earlier pack, level %d: %s is %s, not %s"):format(level,name,g.saved[name],want))
            end
            assert(markOf(g)==WRITES,"the mark is "..tostring(g.files[FILE]))
        end
        -- Afterwards his own choice stays.
        later=g.saved
        local all={} for _,n in ipairs(ORDER) do all[n]=DEFAULT[n] end g.left(all)                       -- R on every slider
        for _=1,3 do
            g=start(later,nil,g.files) g.world()
            for _,n in ipairs(ORDER) do assert(g.saved[n]==DEFAULT[n] and g.applies()==0,"the next start touched "..n) end
        end
        -- An empty or foreign file is no mark and raises nothing.
        for _,text in ipairs({"","x"}) do
            g=start(player(0),nil,{[FILE]=text}) clean(g,"a file with "..text)
            assert(markOf(g)==WRITES and g.saved["r.ViewDistanceScale"]=="0.20","a file with '"..text.."'")
        end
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
            assert(g.saved[gone]==nil and markOf(g)==WRITES,"a row that is not there holds the others up: "..gone)
            for i,name in ipairs(ORDER) do
                local new=false
                for _,n in ipairs(LATER) do new=new or n==name end
                if new and name~=gone then assert(math.abs(tonumber(g.saved[name])-GAME[4][i])<.001,"without "..gone.." "..name.." is "..g.saved[name]) end
            end
            DEFAULT[gone]=kept
        end
        -- A player of 0.4.6, mark 2, on every level: he gets what came after it, and what he has chosen for the lamps stays, the default too.
        for level=0,3 do
            g=start(player(level),nil,{[FILE]="2"})
            clean(g,"0.4.6, level "..level)
            for i,name in ipairs(ORDER) do
                local want=(SINCE[name] or 1)>2 and GAME[level+1][i] or tonumber(DEFAULT[name])
                assert(math.abs(tonumber(g.saved[name])-want)<.001,("0.4.6, level %d: %s is %s, not %s"):format(level,name,g.saved[name],want))
            end
            assert(markOf(g)==WRITES)
        end
    end
    if WRITES=="3" then
        -- Case L5 of bug 301. What the game has lost stands on its default at the next start, what the file knows comes back.
        local function numbers(g,want,what) for name,v in pairs(want) do assert(math.abs(tonumber(g.saved[name])-tonumber(v))<.001,what..": "..name.." is "..g.saved[name]..", not "..v) end end
        local function level(n) local t={} for i,name in ipairs(ORDER) do local want,track=GAME[n+1][i],TRACK[name] t[name]=track and math.max(track[1],math.min(track[2],want)) or want end return t end
        -- The first game ends in a crash before the settings are written, a new player and one of 0.4.6 with numbers of his own.
        for n=0,3 do
            g=start(player(n))
            g=start(player(n),nil,g.files) clean(g,"a first game that broke off") numbers(g,level(n),"a first game that broke off, level "..n)
            g=start(player(n,{["grass.DensityScale"]="1.15"}),nil,{[FILE]="2"})
            local new={} for name,v in pairs(level(n)) do if (SINCE[name] or 1)>2 then new[name]=v end end
            g=start(player(n,{["grass.DensityScale"]="1.15"}),nil,g.files) numbers(g,new,"0.4.7 broke off, level "..n) numbers(g,{["grass.DensityScale"]=1.15},"0.4.7 broke off")
        end
        -- Own numbers, the page is left, the pack goes, the player plays without it and has it back.
        local mine={["grass.DensityScale"]="1.15",["r.ViewDistanceScale"]="0.80",[FOG]="2.35",[SHRUBS]="1.50",[TEXTURES]="0.40",["r.Color.Mid"]="0.55"}
        g=start(player(3)) g.left(mine) clean(g,"the page is left")
        local files=g.files
        local before=g.writes() g.left({}) assert(g.writes()==before,"the file is written though nothing has changed")
        g=start(player(3),nil,files) clean(g,"the pack is back") numbers(g,mine,"the pack is back") numbers(g,{["r.Shadow.Distance".."Scale"]=1,["r.LightMaxDrawDistanceScale"]=3},"the pack is back")
        assert(g.applies()==1 and g.shared[FOG]==2.35,"the numbers have not reached the engine")
        if source:find("local function put(",1,true) then
            local NEW=FILE..".new"
            assert(g.files[NEW]==nil,"the file beside is left behind")
            -- Nothing but the mark, or the mark and its line: the numbers of his level, not those of High for ever, on this start and on the next one.
            for _,rest in ipairs({"3   ","3   \n"}) do for n=0,3 do
                g=start(player(n),nil,{[FILE]=rest}) numbers(g,level(n),"only the mark, level "..n)
                g=start(g.saved,nil,g.files) clean(g,"only the mark") numbers(g,level(n),"only the mark, the next start, level "..n) assert(g.applies()==0,"only the mark, set again")
            end end
            -- It broke off in the middle of a row: the whole rows come back, the rest takes his level.
            local at=files[FILE]:find("\nr.ViewDistanceScale ",1,true)
            g=start(player(3),nil,{[FILE]=files[FILE]:sub(1,at+20)}) numbers(g,{["grass.DensityScale"]=1.15,[FOG]=2.35},"cut in a row") numbers(g,{["r.ViewDistanceScale"]=level(3)["r.ViewDistanceScale"]},"cut in a row")
            -- The disk is full: the file of before stands, nothing lies beside it, and the next visit writes.
            g=start(player(3),nil,{[FILE]=files[FILE]}) g.files.full=true g.left({["grass.DensityScale"]="0.55"})
            assert(g.files[FILE]==files[FILE] and g.files[NEW]==nil,"a failed write has touched the numbers")
            g.files.full=nil g.left({}) assert(g.files[FILE]~=files[FILE],"the visit behind a failed write writes nothing")
            -- The game went down behind the first of the two steps: the file beside is the whole one.
            g=start(player(3),nil,{[NEW]=files[FILE]}) numbers(g,mine,"between the two steps")
            local grass="grass.DensityScale"
            g.files.full=true g.left({[grass]="0.55"})
            assert(g.files[FILE]==files[FILE] and not g.files[NEW],"failed write lost the recovered file")
            g.files.full=nil g.left({})
            g=start(player(3),nil,g.files) numbers(g,{[grass]=.55},"retry after recovery")
            -- Refuse the rename on startup and again on a page visit. The only copy must stay intact.
            g=start(player(3),nil,{[NEW]=files[FILE],locked=true})
            g.left({[grass]="0.65"})
            assert(g.files[NEW]==files[FILE] and g.writes()==0,"overwrote a blocked recovery")
            g.files.locked=nil g.left({})
            g=start(player(3),nil,g.files) numbers(g,{[grass]=.65},"retry after blocked recovery")
            -- A rename can fail in this session too. Save A, then fail to write B, then retry B.
            g.files.locked=true g.left({[grass]="0.75"})
            local a=assert(g.files[NEW])
            assert(not g.files[FILE] and a:find(grass.." 0.75 ",1,true))
            g.files.locked=nil g.files.full=true g.left({[grass]="0.95"})
            assert(g.files[FILE]==a and not g.files[NEW],"retry destroyed the unpublished file")
            g.files.full=nil g.left({})
            g=start(player(3),nil,g.files) numbers(g,{[grass]=.95},"retry in one session")
            g=start(player(3)) g.left(mine)
        end
        g=start(g.saved,nil,g.files) assert(g.applies()==0 and g.writes()==0,"a start without a loss works")
        -- With another level of the shadows meanwhile the sliders of that group take its numbers, the others are his.
        g=start(player(3,{["Altar.GraphicsOptions.ShadowQuality"]="0"}),nil,files) numbers(g,mine,"another level") numbers(g,{["r.Shadow.Virtual.SMRT.RayCountLocal"]=4,["r.Shadow.DistanceScale"]=.6},"another level")
        -- R on all of them, the page is left: the default is his choice and stays.
        g=start(player(3)) local reset={} for name,v in pairs(DEFAULT) do reset[name]=v end g.left(reset)
        for _=1,3 do g=start(g.saved,nil,g.files) g.world() assert(g.applies()==0,"R is taken back") numbers(g,DEFAULT,"R") end
        -- The page is left before anything is known: nothing is written over the numbers of the file.
        local early=player(3) for _,n in ipairs(GROUPS) do early["Altar.GraphicsOptions."..n]=nil end
        g=start(early,nil,{[FILE]=files[FILE]}) local kept=g.files[FILE] g.left({}) assert(g.files[FILE]==kept,"an early page has written over the numbers")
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
        ["forgets the mark"]=has("local function put(") and cut("local good=f:write(text)","local good=true") or WRITES=="3" and cut("    f:write(text)\n","") or cut('f:write("'..WRITES..'")',""),
        ["the mark lies among the saved settings"]=has("marked()>=") and cut("marked()>=",'(tonumber(read(saved,"'..MARK..'")) or 0)>=')
            or has("local done,kept=marked()") and cut("local done,kept=marked()",'local done,kept=tonumber(read(saved,"'..MARK..'") or "") or 0,{}')
            or cut("local done=marked()",'local done=tonumber(read(saved,"'..MARK..'")) or 0'),
        ["overwrites own numbers"]=has("and now==read(default,name)") and cut("and now==read(default,name)","") or cut(" and same(now,read(default,name))",""),
        ["does not apply"]=cut("if #changes>0 then s:ApplyAltarCVARSettings(false) end",""),
        ["wrong level column"]=cut("(tonumber(level) or 9)+2","(tonumber(level) or 9)+1"),
        ["the page is left and nobody writes"]=WRITES=="3" and cut("pcall(remember)","true") or nil,
        ["the numbers of the first start are not written"]=WRITES=="3" and cut("    adopted=true\n    remember()\n",'    adopted=true\n    local f=io.open(mark,"wb") f:write("3") f:close()\n') or nil,
        ["the level is not looked at"]=WRITES=="3" and cut("(not row or was.level==level)","true") or nil,
        ["a slider without a group is forgotten"]=WRITES=="3" and cut("(was or row and done","(row and was or row and done") or nil,
        ["a file that broke off is taken for a whole one"]=has("local function put(") and cut("done=0 end","end") or nil,
        ["written over the old file"]=has("local function put(") and cut('local fresh=mark..".new"','local fresh=mark') or nil,
        ["the file beside is not read"]=has("local function put(") and cut('io.open(mark..".new","rb")',"nil") or nil,
        ["written at every visit"]=WRITES=="3" and cut("    if text==written then return end\n","") or nil,
        ["an early page writes"]=WRITES=="3" and cut("    if not adopted then return end\n","") or nil,
        ["forget the only file"]=has("local unpublished") and cut("if not primary then unpublished=written end","") or nil,
        ["do not retry a blocked rename"]=has("local unpublished") and cut("if unpublished and not publish() then","if unpublished then") or nil,
        ["the script of 0.4.6 cannot read the mark"]=WRITES=="3" and cut('("%-4d\\n")','("%d\\n")') or nil,
        ["no second chance"]=has("OnFadeToGameBeginEventReceived\",adopt)") and cut("OnFadeToGameBeginEventReceived\",adopt)","OnFadeToGameBeginEventReceived\",function() end)")
            or has("OnFadeToGameBeginEventReceived\",guarded(") and cut("OnFadeToGameBeginEventReceived\",guarded(function()\n    adopt()\n","OnFadeToGameBeginEventReceived\",guarded(function()\n")
            or cut("OnFadeToGameBeginEventReceived\",function()\n    adopt()\n","OnFadeToGameBeginEventReceived\",function()\n"),
        ["decides without levels"]=has("if not level or not now then return end") and cut("if not level or not now then return end","if not now then return end") or cut("if row and not level or not now then return end","if not now then return end"),
        ["the mark of 0.4.6 is enough"]=WRITES=="3" and cut("and done<(row.since or 1))","and done<2)") or nil,
        ["an earlier pack gets all once more"]=WRITES=="3" and cut("row and done<(row.since or 1)","row") or nil,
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
