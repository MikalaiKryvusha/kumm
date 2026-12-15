-- Exercise the archived fixture on a stand-in. No game, DLL or save access.
local handlers,objects,records={},{},{}
KompNoAI=true
function FText(v)return {ToString=function()return v end}end
local map={
    Add=function(_,k,v)records[k]=v end,
    Contains=function(_,k)return records[k]~=nil end,
    Find=function(_,k)return {get=function()return records[k]end}end
}
function FindFirstOf()return {UserInputTextSaveData={UserInputTextsMap=map}}end
function FindAllOf()return objects end
function RegisterHook(path,callback)handlers[path]=callback end
local function place(cmd)
    local a=assert(Oop.pending)
    assert(a.health==a.maxHealth and a.uid and not a.ref and cmd:find("0006e912",1,true))
    local id=0xff000800+a.uid
    local av={
        ObjectRefComponent={TESForm={m_formID=0x6e912},FormIDInstance=id},
        GetIntModifiedActorValue=function()return 20 end,
        GetClass=function()return {GetFName=function()return FText("VActorValuesPairingComponent")end}end
    }
    objects[#objects+1]={ActorValuesPairingComponent=av}
    handlers["/Script/Altar.VActorPairingComponent:InitializeFeaturePairing"]({get=function()return av end})
end
local init=dofile("testcases/tools/komp-scene/actor216/fixture.lua")
local actions=init({},function(x)return x~=nil end,nil,place,"../OblivionRemastered/github/mods/","unused",1)
actions.observe()
actions.birth("first")
actions.birth("second")
assert(#Oop.slots==2)
local data=actions.recheck()
assert(data:find("1=84/84",1,true) and data:find("2=308/308",1,true))
print("PASS: construction before placement and separate bindings")
