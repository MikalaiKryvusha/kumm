-- The import of a character, offline: komp_saver_import.lua FOLDER DKJSON.LUA   FOLDER is the source of KrinikOblivionCharacterSaver.
-- A timed editor and a file in memory. The file is read twice, at the beginning and right before the hero changes, however long the editor takes to rebuild him,
-- and a file another program has changed is refused before the race is touched. The source of 0.5.0 is refused here, it read up to 33 times.
-- Made by audit79, .work/audit79/imports.lua, house rule 41. [TESTED: 2027-01-02 · both sources · testcases/reports/2027-01-02_coord75.md#import]
local function bytes(path)
 local f=assert(io.open(path,"rb"))
 local s=f:read("a")
 f:close()
 return s
end
local version,folder,dk="source",arg[1],arg[2]
local main,appearance,base64=folder.."/main.lua",folder.."/appearance.lua",folder.."/character64.lua"
local json=assert(loadfile(dk))()
local enc=assert(loadfile(base64))()
local now,raw,events,decodes,reads,volume,ready,clicks,edits,final,trace
local function obj(t)
 t=t or {}
 t.IsValid=function()return true end
 return t
end
local function race(n) return "Race /Game/Test/"..n.."."..n end
local function data(n,size)
 return json.encode({Race=race(n),Sex=0,SenescenceLevel=42,FaceMorphValuesMap={Brow=0},SkinParametersMap={},SkinColorsMapL={},PortraitPNG=("A"):rep(size)})
end
local decode=json.decode
json.decode=function(...)decodes=decodes+1;return decode(...) end
local mio={}
mio.open=function(path,mode)
 assert(mode=="rb")
 if not path:match("case%.json$") then return nil end
 return {read=function(_,n)reads=reads+1;volume=volume+#raw;return raw:sub(1,n)end,close=function()return true end}
end
local function map(nonempty)
 return {ForEach=function(_,fn)
  if nonempty then fn({get=function()return {ToString=function()return "Brow" end}end},{get=function()return 0 end}) end
 end}
end
local hero=obj({Sex=0,Race=obj({GetFullName=function()return race(now>=ready and "Orc" or "Nord") end}),
 PhenotypeData=obj({FaceMorphValuesMap=map(true),SkinParametersMap=map(),SkinColorsMapL=map(),SenescenceLevel=20}),
 RefreshAppearance=function() edits=edits+1 end})
local function defer(n,fn) events[#events+1]={at=now+n,fn=fn} end
local function item(n)return {GetName=function()return {ToString=function()return n end}end} end
local menu=obj({Header={ButtonsBox={GetChildAt=function()return setmetatable({},{__index=function()return function()end end})end}},
 PageSwitcher={RacePage={RacePortraitTileView={TileView={GetNumItems=function()return 1 end,GetItemAt=function()return item("Orc")end},
 BP_OnItemClicked=function() clicks=clicks+1 end}}}})
local s={menu=menu,info={SetText=function(_,t)final=t end}}
local deps={dkjson=json,character64=enc,created={},portrait={}}
local env=setmetatable({io=mio,require=function(name)return assert(deps[name],name)end,FindFirstOf=function()return hero end,
 ExecuteInGameThreadAfterFrames=defer,FText=function(s)return s end,print=function(t)trace=t end},{__index=_G})
deps.appearance=assert(load(bytes(appearance),"appearance","t",env))()
local src=bytes(main)
local head=assert(src:find("local function press",1,true))
local run=assert(load(src:sub(1,head-1).."\nreturn importLater","main","t",env))()
local function trial(label,frames,size,changed)
 raw=data("Orc",size)
 local accepted=changed==true and data("Nord",size) or raw
 now,events,decodes,reads,volume,ready,clicks,edits,final=0,{},0,0,0,frames,0,0,""
 local start=os.clock()
 run(s,"case",accepted)
 while #events>0 do
  local t=table.remove(events,1)
  now=t.at
  if changed=="mid" and now==3 then raw=data("Nord",size) end
  t.fn()
  assert(now<=63)
 end
 print(version,label,"frame",now,"clicks",clicks,"writes",edits,"reads",reads,"json",decodes,"bytes",volume,"ms",(os.clock()-start)*1000,final)
 assert(reads<=2 and decodes<=2,label..": the file is read "..reads.." times")
 if changed then assert(edits==0 and clicks==(changed==true and 0 or 1) and final=="Could not load the character")
 elseif frames>63 then assert(edits==0)
 else assert(edits==1 and final=="Character loaded") end
end
trial("ready",0,4096)
trial("race change",15,524288)
trial("boundary",63,524288)
trial("late",64,524288)
trial("file changed before first callback",5,4096,true)
trial("file changed during wait",5,4096,"mid")
