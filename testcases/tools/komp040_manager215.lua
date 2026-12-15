local dir="../OblivionRemastered/github/mods/"
local growth=dofile(dir.."KrinikOblivionLevelingSystem/growth.lua")
local Manager=dofile(dir.."KrinikOblivionNPCManager/actors.lua")
local function store(t)
    return {read=function(k)return t[k] end,save=function(k,v)t[k]=v end,remove=function(k)t[k]=nil end}
end
local s={}
local m=Manager.new(growth,store(s))
local wolf={id=0x6e912,anchor=1,health=20,magicka=0,fatigue=100,combat=25,magic=5,stealth=25,automatic=true}
local a=m:create(wolf,40,18)
local b=m:create(wolf,40,74)
assert(not a.ref and not b.ref and a.uid~=b.uid)
assert(a.health==84 and a.maxHealth==84 and a.level==9)
assert(b.health==308 and b.maxHealth==308 and b.level==37)
m:attach(a,101)
m:attach(b,102)
assert(a:changeHealth(-6)==78)
assert(wolf.health==20 and b.health==308)
assert(not pcall(m.attach,m,a,103))
local fresh=m:create(wolf,1,0)
assert(not pcall(m.attach,m,fresh,101))
local clone={}
for k,v in pairs(s) do clone[k]=v end
local cold=Manager.new(growth,store(clone))
wolf.health=12
local x=cold:restore(101,wolf.id)
assert(x.uid==a.uid and x.level==9 and x.maxHealth==84 and x.health==78)
assert(cold:restore(101,wolf.id)==x)
assert(not pcall(cold.restore,cold,101,123))
assert(x:changeHealth(50)==84 and a.health==78)
assert(x:changeHealth(-84)==0 and x:changeHealth(6)==0)
cold:unload(101)
assert(not pcall(x.changeHealth,x,1))
x=cold:restore(101,wolf.id)
assert(x.health==0)
cold:retire(x)
local born=cold:create(wolf,300,99)
assert(born.uid~=x.uid and born.level==372 and born.maxHealth==1792)
cold:attach(born,101)
assert(cold:restore(102,wolf.id).health==308)
local huge=cold:create(wolf,32767,80)
cold:attach(huge,103)
local h=huge.health
assert(huge:changeHealth(-6)~=h and huge:changeHealth(6)==h)
assert(not pcall(huge.changeHealth,huge,1.5))
clone["KOMP:actor:00000068"]="1|2|3|5|4|0|0|0|0|0|104"
assert(not pcall(cold.restore,cold,104,2))
print("PASS: unique before placement, 78/84 persists, 308/308 isolated, damage, healing, death, unload and respawn")
local separate={}
local r=Manager.new(growth,store(separate))
local original=r:create(wolf,40,18)
r:attach(original,101)
separate["KOMP:actor:00000066"]=separate["KOMP:actor:00000065"]
local reopened=Manager.new(growth,store(separate))
local first=reopened:restore(101,wolf.id)
assert(not pcall(reopened.restore,reopened,102,wolf.id),"duplicate UID accepted")
reopened:unload(101)
assert(reopened:restore(101,wolf.id)==first,"same life returned a different object")
print("PASS: duplicate UID rejected, same object after sector unload")
local before=s["KOMP:lastUID"]
for _,bad in ipairs({20.0,400000}) do
    wolf.health=bad
    assert(not pcall(m.create,m,wolf,32767,80),"invalid input made an unrestorable actor")
    assert(s["KOMP:lastUID"]==before)
end
print("PASS: invalid species rejected before UID allocation")
