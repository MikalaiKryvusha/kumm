local root="../OblivionRemastered/github/mods/"
local growth=dofile(root.."KrinikOblivionLevelingSystem/growth.lua")
local manager=dofile(root.."KrinikOblivionNPCManager/birth.lua")
local function profile()return dofile(".work/komp112/actor232/rat.lua")end
local id=0x25314
local source=dofile(".work/komp112/actor232/source.lua")
assert(source.id==id and source.combatStyle==0x2f47e)
local function factory(g,profiles,allocate,roll,create,place)
    return manager(g,profiles,allocate,roll,create,place,{[id]=source})
end
local function request(point,generation,member)
    return {species=id,point=point or 0x65060,generation=generation or 1,
        member=member or 1,parent=15,ordinary=true}
end
local uid,rolls,calls,insertions=0,0,0,0
local function nextUID()uid=uid+1;return uid end
local function draw(n)rolls=rolls+1;return 1 end
local function construct(init) calls=calls+1;return {init=init} end
local function insert(a,key) assert(a.init.uid==key);insertions=insertions+1;return true end
local rejected=0
local function reject(change)
    local r,p=request(),profile()
    change(r,p)
    local make=factory(growth,{[id]=p},nextUID,draw,construct,insert)
    assert(not pcall(make,r))
    assert(calls==0 and insertions==0 and uid==0 and rolls==0)
    rejected=rejected+1
end
reject(function(r)r.ordinary=false end)
reject(function(r)r.species=0x14 end)
reject(function(r)r.parent=0 end)
reject(function(_,p)p.attack=nil end)
reject(function(_,p)p.script=nil end)
reject(function(_,p)p.inventory[1].id=p.id end)
reject(function(_,p)p.spells[1].choices[1].value.id=0xffffffff end)
reject(function(_,p)p.behavior=nil end)
reject(function(_,p)p.packages[1]=p.factions[1] end)
reject(function(_,p)p.ranks[1]=nil end)
reject(function(_,p)p.attributes[1]=nil end)
reject(function(_,p)p.inventory=nil end)
reject(function(_,p)p.inventory[2].choices[1].value.kind="unresolved" end)
reject(function(_,p)p.spells[1].choices[1].value.count=0 end)
reject(function(_,p)p.spells[1].choices={} end)
reject(function(_,p)p.equipment="unknown" end)
reject(function(_,p)p.inventory[2].choices[1].value=p.inventory[2] end)
reject(function(_,p)p.combatStyle=nil end)
reject(function(_,p)p.catalog[p.combatStyle]="FACT" end)
reject(function(_,p)table.remove(p.inventory) end)
reject(function(_,p)p.inventory[3]=p.inventory[1] end)
reject(function(_,p)p.packages={} end)
reject(function(_,p)p.packages[1],p.packages[2]=p.packages[2],p.packages[1] end)
reject(function(_,p)p.spells={} end)
reject(function(_,p)p.ranks[1]=1 end)
reject(function(_,p)table.remove(p.factions);table.remove(p.ranks) end)
reject(function(_,p)table.remove(p.inventory[2].choices) end)
reject(function(_,p)p.inventory[2].none=86 end)
reject(function(_,p)p.inventory[2].choices[1].value.count=1 end)
reject(function(_,p)p.inventory[2].choices[1].minimum=2 end)
reject(function(_,p)p.behavior[2]=69 end)
reject(function(_,p)p.script=false end)
reject(function(_,p)p.attack=p.attack+1 end)
reject(function(_,p)p.inventory[1].tag="MISC" end)
reject(function(_,p)p.inventory[2].id=nil end)
reject(function(_,p)p.inventory[2].flags=1 end)
reject(function(_,p)p.spells[1].count=2 end)
reject(function(_,p)
    p.combatStyle=nil
    setmetatable(p,{__metatable=false,__index=source})
end)
reject(function(_,p)setmetatable(p.packages,{__metatable=false}) end)
print("PASS: "..rejected.." invalid requests; zero draws, zero constructors and zero insertions")

local dice={33,86,1,76,1}
local function controlled(n)
    rolls=rolls+1
    local v=dice[rolls]
    assert(v and v<=n)
    return v
end
local attempt,seen=0,nil
local world={}
local function create(init)
    calls=calls+1
    assert(insertions==0 and rolls==5 and uid==1)
    assert(init.uid==1 and init.point==0x65060 and init.species==id)
    assert(init.parent==15 and init.face==32 and init.level==6)
    assert(init.health==12 and init.fatigue==105 and init.magicka==0)
    assert(init.combat==30 and init.magic==60 and init.stealth==30)
    assert(init.soul==1 and init.attack==7)
    assert(table.concat(init.attributes,",")=="20,15,1,20,9,20,10,20")
    assert(init.combatStyle==0x2f47e and init.script==0x5d000800)
    assert(#init.packages==2 and init.packages[1]==0xc47be and init.packages[2]==0xc47bf and #init.factions==5)
    assert(#init.ranks==5 and table.concat(init.behavior,",")=="100,70,70,0,0,0,0,0,0,0,0,0")
    assert(#init.inventory==3 and init.inventory[1].id==0x3368f and init.inventory[2].id==15)
    assert(init.inventory[2].count==2 and init.inventory[3].id==0x5000083c)
    assert(init.inventory[1].tag=="INGR" and init.inventory[3].tag=="INGR")
    assert(#init.spells==1 and init.spells[1].id==35697)
    assert(#init.equipment==0 and #init.death==0)
    for _,v in ipairs(init.inventory) do assert(v.id and not v.choices) end
    if calls==1 then
        init.attributes[1]=0
        init.inventory[2].count=9
        error("refuse construction")
    end
    return {init=init}
end
local function publish(actor,key)
    attempt=attempt+1
    if not world[key] then
        world[key]=actor
        insertions=insertions+1
        error("reply lost")
    end
    return world[key]==actor
end
local role=profile()
local make=factory(growth,{[id]=role},nextUID,controlled,create,publish)
local req=request()
assert(not pcall(make,req) and calls==1 and insertions==0)
req.species=id+0.0
assert(not pcall(make,req) and calls==1 and insertions==0 and rolls==5 and uid==1)
req.species=id
req.parent=0
assert(not pcall(make,req) and calls==1 and insertions==0 and rolls==5 and uid==1)
role.health=55
req.parent=40
assert(not pcall(make,req) and calls==2 and insertions==1)
seen=make(req)
assert(seen and seen==world[1] and seen==make(req))
assert(attempt==2 and uid==1 and calls==2 and rolls==5 and insertions==1)
assert(seen.init.parent==15 and seen.init.health==12)
print("PASS: pre-constructor rat UID 1 L6 HP12 MP0 FT105 attack7, meat, tail, two gold and disease 35697")
print("PASS: constructor rejection, changed parent and source, lost publication acknowledgement, one insertion")

local shared=profile()
local ordinary=factory(growth,{[id]=shared},nextUID,draw,construct,insert)
local a=ordinary(request())
shared.health=999
shared.packages[1]=0
local b=ordinary(request(0x65060,2))
local c=ordinary(request(0x65060,2,2))
assert(a.init.health==4 and b.init.health==4 and c.init.packages[1]==0xc47be)
assert(a.init.uid~=b.init.uid and b.init.uid~=c.init.uid)
assert(#a.init.inventory==2 and #a.init.spells==0)
assert(a.init.attributes~=b.init.attributes and a.init.packages~=b.init.packages)
print("PASS: new generation and group member, independent inventories, empty rolls")

local n=0
local function interrupted(bound)
    n=n+1
    if n==1 then assert(bound==100); return 33 end
    if n==2 then error("temporary dice failure") end
    return 1
end
local original=profile()
local recover=factory(growth,{[id]=original},nextUID,interrupted,construct,insert)
local ticket=request()
local before=calls
assert(not pcall(recover,ticket) and calls==before)
original.health=999
ticket.parent=40
local retried=recover(ticket)
assert(retried.init.level==6 and retried.init.face==32 and retried.init.health==12 and n==4)
local reenter
local first=true
local function recursive()
    if first then
        first=false
        assert(not pcall(reenter,request()),"duplicate generation")
    end
    return 1
end
reenter=factory(growth,{[id]=profile()},nextUID,recursive,construct,insert)
before=calls
local made=reenter(request())
assert(made==reenter(request()) and calls==before+1)
print("PASS: interrupted draws retain parent and first result; recursive same-life request refused")

-- Select the last eligible row on either side of the nested level boundary.
for _,row in ipairs({{33,6,8,13,232354},{34,7,10,15,229409}}) do
    local bounds={}
    local function last(bound)
        bounds[#bounds+1]=bound
        return #bounds==1 and row[1] or bound
    end
    local pick=factory(growth,{[id]=profile()},nextUID,last,construct,insert)
    local result=pick(request()).init
    assert(result.level==row[2] and result.inventory[2].id==row[5])
    assert(table.concat(bounds,",")==table.concat({100,100,row[3],100,row[4],100,7},","))
    print("PASS: L"..result.level,table.concat(bounds,","),result.inventory[2].id)
end
