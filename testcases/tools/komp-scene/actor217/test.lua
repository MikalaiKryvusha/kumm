local root="../OblivionRemastered/github/mods/"
local dir=root.."KrinikOblivionNPCManager/"
local make=dofile(dir.."population.lua")
local Manager=dofile(dir.."actors.lua")
local growth=dofile(root.."KrinikOblivionLevelingSystem/growth.lua")
local wolf={id=0x6e912,anchor=1,health=20,magicka=0,fatigue=100,combat=25,magic=5,stealth=25,automatic=true}
local data,jobs,results={},{},{}
local pending,answer
local population=make(Manager,growth,{read=function(k)return data[k] end,save=function(k,v)data[k]=v end,
    remove=function(k)data[k]=nil end},
    function(...)jobs[#jobs+1]={...} return "queued" end,function()return answer end,
    function(fn)pending=fn end,function(ok,line)results[#results+1]={ok,line} end,
    function(id,base,level)
        assert(id==0xff000830 and base==wolf.id and level==9)
        return "released"
    end)
local function finish(line)
    answer=line
    pending()
    answer=nil
end
local a=population:place(wolf,40,18,125)
local b=population:place(wolf,40,74,-125)
assert(not a.ref and not b.ref and #jobs==1 and jobs[1][5]==84)
pending()
assert(not population:idle() and #jobs==1)
assert(not pcall(population.retire,population,a))
-- The native save edge may finish this row before collection.
assert(table.concat(jobs[1],",",5,10)=="84,0,220,43,23,43")
data["KOMP:actor:ff000830"]=jobs[1][11]:gsub("@",tostring(0xff000830))
finish("ff000830 level=9 hp=84/84 scripts=64")
assert(#jobs==2 and jobs[2][5]==308 and jobs[2][4]==-125)
finish("ff000829 level=37 hp=308/308 scripts=288")
assert(a.ref==0xff000830 and b.ref==0xff000829 and population:idle())
population:inspect(a.ref,a.species)
finish("ff000830 level=9 hp=78/84 scripts=64")
assert(a.health==78 and b.health==308)
population:loading()
assert(not population:restore(0xff000812,wolf.id))
local saved=population:restore(a.ref,a.species)
assert(jobs[4][1]==a.ref and table.concat(jobs[4],",",4,10)=="0,0,0,0,0,0,0")
finish("ff000830 level=9 hp=78/84 scripts=64")
assert(saved~=a and saved.health==78 and saved.uid==a.uid and saved.level==9)
population:inspect(a.ref,a.species)
finish("ff000829 level=9 hp=72/84 scripts=64")
assert(not results[5][1] and saved.health==78)
population:inspect(a.ref,a.species)
population:inspect(b.ref,b.species)
population:loading()
finish("ff000830 level=9 hp=84/84 scripts=64")
assert(saved.health==78 and #jobs==6 and #results==5 and population:idle())
print("PASS: delayed pair, reverse IDs, load without bonus, wrong ID, stale reply and queue invalidation")
for _,sample in ipairs({{77.5,84},{90,96},{42.75,60},{78,84}}) do
    local current,max=table.unpack(sample)
    local x=population:restore(a.ref,a.species)
    finish(("ff000830 level=9 hp=%s/%s scripts=64"):format(current,max))
    assert(results[#results][1] and x.health==current and x.effectiveMaxHealth==max and x.maxHealth==84)
    population:loading()
    local restored=population.manager:restore(a.ref,a.species)
    assert(restored.health==current and restored.effectiveMaxHealth==max and restored.maxHealth==84)
end
print("PASS: fractional damage, Fortify, Drain and return to baseline across manager recreation")
local last=population.manager.live[a.ref]
local remove=population.manager.store.remove
population.manager.store.remove=function() error("temporary remove failure") end
assert(not pcall(population.retire,population,last))
assert(population.manager.live[last.ref]==last and data["KOMP:actor:ff000830"])
population.manager.store.remove=remove
assert(not pcall(population.manager.retire,population.manager,last,function()return false end))
assert(population.manager.live[last.ref]==last and data["KOMP:actor:ff000830"])
population:retire(last)
assert(not population:restore(a.ref,a.species))
local nextLife=population:place(wolf,40,74,125)
finish("ff000830 level=37 hp=308/308 scripts=288")
assert(nextLife.uid~=last.uid and nextLife.ref==a.ref and nextLife.level==37)
print("PASS: interrupted birth record, retirement and same-species reuse")
local store=dofile(dir.."store.lua")
local failed=store(function()end)
assert(not pcall(failed.read,"KOMP:lastUID"))
assert(not pcall(failed.save,"KOMP:lastUID","1"))
assert(not pcall(failed.remove,"KOMP:lastUID"))
assert(store(function()return "absent" end).read("KOMP:lastUID")==nil)
print("PASS: removal failure, release failure, failed storage versus missing data")
local held=population:place(wolf,40,18,125)
local completed=#results
finish("blocked")
finish("blocked")
assert(not population:idle() and not held.ref and #results==completed+1)
assert(not results[#results][1] and results[#results][2]=="birth waiting for storage")
finish("ff000840 level=9 hp=84/84 scripts=64")
assert(population:idle() and held.ref==0xff000840 and #results==completed+2)
print("PASS: two blocked collections, one notification and one final attachment")
local rolls=0
local function roll()
    rolls=rolls+1
    return 74
end
local id=0xff000900
population:encounter(id,wolf,roll)
population:encounter(id,wolf,roll)
assert(jobs[#jobs][1]==id and jobs[#jobs][3]==0 and rolls==0)
finish("ff000900 level=1 hp=20/20 scripts=0 parent=40")
assert(jobs[#jobs][1]==id and jobs[#jobs][3]==37 and jobs[#jobs][5]==308 and rolls==1)
population:encounter(id,wolf,roll)
finish("ff000900 level=37 hp=308/308 scripts=288")
assert(population:idle() and population.manager.live[id].health==308)
population:loading()
population:encounter(id,wolf,roll)
assert(jobs[#jobs][5]==0)
finish("ff000900 level=37 hp=302/308 scripts=288")
assert(population:idle() and population.manager.live[id].health==302 and rolls==1)
print("PASS: world reference, repeated pair, one roll, restored wound")
local placed=0x18005017
assert(not pcall(population.encounter,population,0,wolf,roll))
assert(not pcall(population.encounter,population,0x14,wolf,roll))
population:encounter(placed,wolf,roll)
finish("18005017 level=1 hp=20/20 scripts=0 parent=40")
assert(jobs[#jobs][1]==placed and jobs[#jobs][3]==37)
finish("18005017 level=37 hp=308/308 scripts=288")
population:loading()
population:encounter(placed,wolf,roll)
finish("18005017 level=37 hp=302/308 scripts=288")
assert(population.manager.live[placed].health==302 and rolls==2)
print("PASS: direct world reference, refuse player and zero, no new placement")
