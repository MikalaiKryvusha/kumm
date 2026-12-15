-- Lua 5.4. Run from KUMM via lua testcases/tools/komp040_spawn212.lua.
local dir="../OblivionRemastered/github/mods/KrinikOblivionLevelingSystem/"
local growth=dofile(dir.."growth.lua")
local create=dofile(dir.."spawn.lua")
local role={id=0x6e912,anchor=1,health=20,magicka=0,fatigue=100,combat=25,magic=5,stealth=25,automatic=true}
local store,levels={},{}
local rolls=0
local function roll()
    rolls=rolls+1
    return ({18,74,99,80})[rolls]
end
local function noRoll() error("duplicate roll") end
local function client(fail)
    return create(growth,{
        read=function(k)return store[k] end,
        save=function(k,n)
            assert(not store[k])
            if fail~="save" then store[k]=n end
        end,
        bind=function(id,base,n)
            assert(base==role.id)
            if fail=="bind" then return false,"unavailable" end
            levels[id]=n
            return true
        end
    })
end
local gen=client()
local a,state=gen(1,role,40,roll)
assert(a.level=="9" and a.health=="84" and state=="level assigned")
local b=gen(2,role,40,roll)
assert(b.level=="37" and b.health=="308")
local missing,reason=client("bind")(3,role,"1000000000",roll)
assert(not missing and reason=="unavailable" and not levels[3])
local c=gen(3,role,200,noRoll)
assert(c.level=="1237500000" and c.health=="9900000012")
levels={}
gen=client()
for id,original in ipairs({a,b,c}) do
    local v,kind=gen(id,role,200,noRoll)
    assert(kind=="level restored" and levels[id]==original.level and v.health==original.health)
end
assert(rolls==3)
local failed,why=client("save")(4,role,40,roll)
assert(not failed and why=="level not saved" and not levels[4])
print("PASS: one roll per reference, retry without reroll, reload and failed save")
local handle=dofile(dir.."pairing.lua")
local observed={}
local paired,loading,ready=handle(function(id,base)
    assert(base==role.id)
    observed[id]=(observed[id] or 0)+1
end,function()observed={}end)
paired(1,role.id)
paired(1,role.id)
assert(next(observed)==nil)
ready()
ready()
assert(observed[1]==1)
paired(2,role.id)
assert(observed[2]==1)
loading()
paired(1,role.id)
loading()
paired(3,role.id)
ready()
assert(not observed[1] and not observed[2] and observed[3]==1)
print("PASS: delayed pair, duplicate notification, already loaded, interrupted load")
local attempts={}
local queue,reset,flush
local interrupt=false
local fail=true
queue,reset,flush=handle(function(id,base)
    attempts[#attempts+1]=id
    if fail then fail=false;error("first actor rejected") end
    if interrupt then interrupt=false;reset() end
end,function()end)
for i=1,3 do queue(i,1) end
assert(not pcall(flush))
flush()
assert(#attempts==4,"failed batch lost remaining actors")
reset()
interrupt=true
for i=4,6 do queue(i,1) end
flush()
assert(#attempts==5,"old load continued after reset")
queue(7,1)
flush()
assert(#attempts==6 and attempts[6]==7)
print("PASS: failed batch and reentrant interruption")
local again,_,finish=handle(function(id)
    assert(gen(id,role,200,noRoll).level==levels[id])
end,function()end)
finish()
again(1,role.id)
again(1,role.id)
assert(rolls==4)
print("PASS: live re-pair reuses the saved level")
