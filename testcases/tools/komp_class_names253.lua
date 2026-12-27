-- Replay the actual mod with independent UE4SS objects for the two editors.
local created,hooks,queue,open={},{},{},{}
local scans,writes=0,0
local hero="WBP_Modern_CharacterCreationMenu_C"
local custom="WBP_Modern_SkillsMenu_CustomClassWidget_C"
local base="/Game/UI/Modern/GameMenuLayer/"
local function path(folder,class)
    return base..folder.."/"..class:sub(1,-3).."."..class
end
local heroPath=path("CharacterCreation",hero)
local classPath=path("SkillAndClassMenus/SkillsMenu/CustomClass",custom)
local function valid() return true end
local function ref(x) return {get=function() return x end} end
local function text(x) return ref({ToString=function() return x end}) end
function FString(s) return s end
function RegisterHook(key,fn) assert(not hooks[key],key); hooks[key]=fn end
function NotifyOnNewObject(key,fn) assert(not created[key]); created[key]=fn end
function ExecuteInGameThreadAfterFrames(n,fn) assert(n==3); queue[#queue+1]=fn end
function StaticFindObject(name)
    return {IsValid=valid,GetAddress=function() return name end}
end
function FindAllOf(class)
    scans=scans+1
    return open[class] and {open[class]} or {}
end
local function tick()
    local jobs=queue
    queue={}
    for _,job in ipairs(jobs) do job() end
end
local function model(id,name)
    local m={address=id,name=name,blank=true,chars={"A"," ", "ё"},limit=8,invalid=true}
    m.IsValid=valid
    function m:GetAddress() return self.address end
    function m:GetFullName() return self.name end
    function m:ShouldCheckForWhiteSpaceOnly() return self.blank end
    function m:SetShouldCheckForWhiteSpaceOnly(value) self.blank=value end
    m.ValidCharactersStrings={ForEach=function(_,fn)
        for i,s in ipairs(m.chars) do fn(i,text(s)) end
    end}
    function m:SetValidCharacters(chars) self.chars=chars; writes=writes+1 end
    return m
end
local function edit(m,s)
    hooks["/Script/Altar.VAltarEditableTextViewModel:SetUserInputText"](ref(m),text(s))
    -- Simulate native guards independently of the mod's alphabet extension.
    assert(m.invalid and m.limit==8)
    if utf8.len(s)>m.limit or s=="" or (m.blank and not s:find("[A-Z]")) then return false end
    for _,c in utf8.codes(s) do
        if not table.concat(m.chars):find(utf8.char(c),1,true) then return false end
    end
    return true
end
local h,c=model(1,"hero"),model(2,"class")
local hm={IsValid=valid,PageSwitcher={OverviewPage={PlayerNameEditableText={VAltarEditableTextViewModel=h}}}}
local cm={IsValid=valid}
dofile(assert(arg[1]))
assert(scans==0 and #queue==0)
assert(created[classPath],"no custom class listener")
assert(created[heroPath],"no player listener")
if arg[2]=="hero-first" then open[hero]=hm;created[heroPath]();tick() end
open[custom]=cm
created[classPath]();created[classPath]()
assert(#queue==1)
tick()
assert(#queue==1)
cm.EditableText={VAltarEditableTextViewModel=c}
if not open[hero] then open[hero]=hm;created[heroPath]() end
tick()
assert(writes==2 and #queue==0 and scans==3)
local enter=assert(hooks[classPath..":SetClassOverviewLayout"])
enter(ref(cm));hooks[heroPath..":GoToPage"](ref(hm))
assert(writes==2 and #h.chars==68 and #c.chars==68)
assert(edit(c,"Криник") and edit(h,"Ёж Леса") and not c.blank and not h.blank)
assert(not edit(c,"   ") and c.blank and not h.blank)
assert(edit(h,"A") and h.blank and edit(c,"AЁё"))
assert(edit(c,"АБВГДЕЁЖ") and not edit(c,"АБВГДЕЁЖЗ") and not edit(c,"А/Б"))
assert(not edit(c,"") and c.blank)
local unrelated=model(2,"altar")
assert(not edit(unrelated,"Криник") and unrelated.blank and #unrelated.chars==3)
open[custom]=nil;created[classPath]();tick();assert(#queue==0)
open[custom]={IsValid=valid}
created[classPath]();for _=1,4 do tick() end
assert(scans==8 and #queue==0)
local replacement=model(3,"next")
open[custom].EditableText={VAltarEditableTextViewModel=replacement}
enter(ref(open[custom]))
assert(edit(replacement,"Ёж") and edit(h,"Я Я") and writes==3)
assert(not edit(c,"Я Я") and c.blank)
print("PASS",arg[2],scans,writes)
