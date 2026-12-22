-- Offline check of KrinikStatus.lua: what the effect repair does and how many calls into the game it needs.
--
-- Usage: lua komp_status_cost.lua <KrinikStatus.lua under test> [<reference KrinikStatus.lua>] [--no-budget]
-- With a reference both files walk the same cases and must leave the same materials, the same weapon
-- broadcasts and the same Chameleon requests. The budget is checked for the first file only, and not at all
-- for the measuring copy of komp_status_probe.py: --no-budget.
--
-- Prices. A read: the scan of the hero's 40 slots and his bow and quiver took 0.58 ms in the median of 17 calls for
-- about 480 reads, that is 1.2 us, the check takes 2 (run e6 of 22 December, komp_status_probe_read.py). A reflected
-- call: 25-42 us in EXP-0544, about 16 us in the same game run, the check takes 42. It prices our script only. What a
-- native function does inside and the collector of Lua, up to 2.5 ms about once per 900 KB of garbage, are not
-- modelled. A green result is no measurement of the game.
--
-- @guard komp_status_cost
-- THREAT:         one repair of a creature takes more than 1 ms of a combat frame, or a cheaper repair leaves
--                 a creature or the hero in the wrong materials
-- PROVED-AGAINST: KrinikStatus.lua of commit 1f25007 (the budget cases) and the broken variants in
--                 komp_status_cost_mutants.py (the result cases)
-- GAP:            native cost, garbage collection, waiting for other threads, real Unreal objects
-- ON-REAL-PATH:   runs e5 (old code) and e6 (new code) on 22 December: creatures 1.23 ms before, 0.85 ms after
local BASE="/Game/Dev/PairingActors/BPC_StatusEffect.BPC_StatusEffect_C:"
local PRIM="Primitive_6_227053014800D8A1E6F7BE99328BE691"
local INDEX="DataIndex_5_6B9AA00A499B4E4B25F30E833F308E55"
local MIDS="InvisibilityMID_26_5C082F41464FA354245263A3F8E9BF2D"
local SAVED="SavedMaterialInterface_24_FDE583B44997A6594DC4F48B6C28DD33"
local CALL_US,READ_US,BUDGET_US=42,2,1000
local BUILTIN={IsValid=true,GetAddress=true,GetFullName=true,GetFName=true,IsA=true,GetClass=true}

-- One world per case and per tested file.
local function world(file)
    local w={now=0,queue={},hooks={},registry={},seq=0,calls={},frames={},casts={},wear={},requests={},errors={}}
    local function price(us,name)
        w.frames[w.now]=(w.frames[w.now] or 0)+us
        if name then w.calls[name]=(w.calls[name] or 0)+1 end
    end
    function w.object(name,class,props,methods)
        w.seq=w.seq+1
        local o={name=name,class=class,props=props or {},methods=methods or {},valid=true,address=0x1000+w.seq*16}
        local builtin={
            IsValid=function() return o.valid end,
            GetAddress=function() assert(o.valid,"address of a dead object: "..name) return o.address end,
            GetFullName=function() return class.." "..name end,
            GetFName=function() return {ToString=function() return name end} end,
            GetClass=function() return w.registry["class:"..class] or w.object("class:"..class,"Class") end,
            IsA=function(_,c) return o.isa and o.isa[c.__raw.name] or false end}
        o.proxy=setmetatable({},{__index=function(_,k)
            if k=="__raw" then return o end
            price(READ_US)
            if BUILTIN[k] then return builtin[k] end
            assert(o.valid,"read of "..tostring(k).." on a dead object "..name)
            if o.methods[k] then return function(...) price(CALL_US,k) return o.methods[k](...) end end
            local v=o.props[k]
            assert(v~=nil,"unknown member "..tostring(k).." of "..name)
            return v
        end,__newindex=function(_,k,v) price(READ_US) assert(o.props[k]~=nil,"write of unknown "..k) o.props[k]=v end})
        w.registry[name]=o.proxy
        return o.proxy
    end
    function w.array(list)
        return setmetatable({},{__len=function() price(READ_US) return #list end,
            __index=function(_,i) if i=="__raw" then return list end price(READ_US)
                assert(math.type(i)=="integer" and i>=1 and i<=#list,"array index "..tostring(i).." of "..#list) return list[i] end,
            __newindex=function(_,i,v) price(READ_US) assert(i>=1 and i<=#list) list[i]=v end})
    end
    w.null=w.object("null","Null") w.null.__raw.valid=false
    function w.material(name) return w.object(name,"Material") end
    for _,c in ipairs({"/Script/Engine.SkinnedMeshComponent","/Script/Altar.VPairedPawn"}) do w.object(c,"Class") end
    for _,f in ipairs({"OnStatusEffectStart","OnStatusEffectEnd","MaterialSwitchFadeFinished","SetDitherScaleOnAllComponents",
                       "Create Invisibility Data For Component","Apply All MID Data"}) do w.object(BASE..f,"Function") end

    -- A mesh keeps its own materials like UMeshComponent: an override per slot, else the asset's one.
    function w.mesh(name,slots,skinned)
        local asset={}
        for j=1,slots do asset[j]={MaterialInterface=w.material(name.."_asset"..j)} end
        local over={}
        local list=w.array(asset)
        local body=w.object(name.."_model","Model",skinned and {Materials=list} or {StaticMaterials=list})
        local m
        m=w.object(name,"Mesh",{OverrideMaterials=w.array(over),StaticMesh=body},{
            GetNumMaterials=function() return slots end,
            GetSkinnedAsset=function() return body end,
            GetMaterial=function(_,i) local o=over[i+1]
                if o and o.__raw.name~="null" then return o end return asset[i+1].MaterialInterface end,
            SetMaterial=function(_,i,v) for k=#over+1,i do over[k]=w.null end over[i+1]=v end})
        m.__raw.isa=skinned and {["/Script/Engine.SkinnedMeshComponent"]=true} or {}
        m.__raw.over,m.__raw.asset,m.__raw.slots=over,asset,slots
        w.wear[#w.wear+1]=m
        return m
    end
    function w.fire(label,c,...)
        local args={...}
        for i,v in ipairs(args) do args[i]={get=function() return v end} end
        local h=w.hooks[BASE..label]
        if h then h({get=function() return c end},table.unpack(args)) end
    end
    -- The native effect component with the state the repair reads.
    function w.component(name,actor,pawn)
        local rows,data={},{}
        local c
        c=w.object(name,"BPC_StatusEffect_C",{PawnOwner=pawn or w.null,PrimitiveData=w.array(rows),
            ComponentInvisibilityData=w.array(data),MaterialSwitchIsFading=false,MaterialSwitch_EffectIsStarting=false,
            ApplyMaterialSwitch=false,Form=w.null,["Status Effect Value"]=0,
            IsPlayerCharacter=pawn and pawn.__raw.player or false},{
            GetOwner=function() return actor end,
            SetDitherScaleOnAllComponents=function(_,v) w.fire("SetDitherScaleOnAllComponents",c,v) end,
            ["Set Fade Value On All Material Switch MIDs"]=function() end,
            ["Apply All MID Data"]=function() c.__raw.swap() w.fire("Apply All MID Data",c) end})
        local raw=c.__raw
        raw.rows,raw.data=rows,data
        function raw.swap()
            for _,row in ipairs(rows) do local d=data[row[INDEX]+1][MIDS].__raw local mesh=row[PRIM].__raw
                for j=1,#d do mesh.methods.SetMaterial(mesh.proxy,j-1,d[j]) end end
        end
        function raw.create(mesh)
            local saved,mids={},{}
            for j=1,mesh.__raw.slots do
                saved[j]=mesh.__raw.methods.GetMaterial(mesh,j-1)
                mids[j]=w.material(mesh.__raw.name.."_mid"..j.."_"..#data)
            end
            data[#data+1]={[SAVED]=w.array(saved),[MIDS]=w.array(mids)}
            rows[#rows+1]={[PRIM]=mesh,[INDEX]=#data-1}
            w.fire("Create Invisibility Data For Component",c)
        end
        return c
    end
    function w.pawn(name,player,meshes)
        local p
        p=w.object(name,"Pawn",{HighestPriorityStatusEffect=w.null,StatusEffectComponent=w.null,WeaponsPairingComponent=w.null,
            ActorValuesPairingComponent=w.object(name.."_values","Values",{},{GetIntModifiedActorValue=function() return p.__raw.strength or 0 end})},
            {IsPlayerControlled=function() return player end})
        p.__raw.isa={["/Script/Altar.VPairedPawn"]=true}
        p.__raw.meshes,p.__raw.player=meshes,player
        p.__raw.props.StatusEffectComponent=w.component(name.."_effect",p,p)
        local gear
        local function cast(slot) return function(_,actor)
            w.casts[#w.casts+1]=name..":"..slot..":"..actor.__raw.name
            local c,top=actor.__raw.component,gear.__raw.props.WantedStatusEffect
            c.__raw.props.Form=top.__raw.props.StatusEffectForm
            c.__raw.props.ApplyMaterialSwitch=c.__raw.props.Form.__raw.props.bCanSwitchMaterial
            c.__raw.props["Status Effect Value"]=top.__raw.props.StatusEffectValue
            w.fire("OnStatusEffectStart",c)
        end end
        gear=w.object(name.."_gear","Gear",{WeaponActor=w.null,ShieldActor=w.null,QuiverActor=w.null,WantedStatusEffect=w.null},
            {CallTextureEffectBroadcastStartOnWeapon=cast("weapon"),CallTextureEffectBroadcastStartOnShield=cast("shield"),
             CallTextureEffectBroadcastStartOnQuiver=cast("quiver")})
        p.__raw.props.WeaponsPairingComponent=gear
        return p
    end
    function w.equip(p,slot,name,slots)
        local actor
        actor=w.object(name,"Item",{},{GetAttachParentActor=function() return p end,
            GetComponentByClass=function() return actor.__raw.component end})
        actor.__raw.component=w.component(name.."_effect",actor)
        actor.__raw.mesh=w.mesh(name.."_mesh",slots or 1,false)
        p.__raw.props.WeaponsPairingComponent.__raw.props[slot]=actor
        return actor
    end
    function w.effect(p,name,swaps,value,onWeapons)
        local form=w.registry[name] or w.object(name,"Form",{bCanSwitchMaterial=swaps})
        w.seq=w.seq+1
        p.__raw.props.HighestPriorityStatusEffect=w.object(name.."_top"..w.seq,"Top",
            {StatusEffectForm=form,StatusEffectValue=value or 1,bIsPresentOnWeapons=onWeapons and 1 or 0})
        return form
    end
    -- The game's own order for one carrier: start, data per mesh, the swap, the end of the fade.
    function w.start(c,form,meshes,value)
        local s=c.__raw.props
        s.Form,s.ApplyMaterialSwitch,s["Status Effect Value"]=form,form.__raw.props.bCanSwitchMaterial,value or 1
        s.MaterialSwitch_EffectIsStarting=s.ApplyMaterialSwitch
        w.fire("OnStatusEffectStart",c)
        w.atStart=w.atStart or w.requests[#w.requests]
        if not s.ApplyMaterialSwitch then return end
        w.step(16)
        if #c.__raw.rows==0 then for _,m in ipairs(meshes) do c.__raw.create(m) end end
        s.MaterialSwitch_EffectIsStarting,s.MaterialSwitchIsFading=false,true
        w.step(300)
        c.__raw.swap() w.fire("Apply All MID Data",c)
        w.step(300)
        s.MaterialSwitchIsFading=false
        w.fire("MaterialSwitchFadeFinished",c)
    end
    function w.finish(p,c,stuck)
        p.__raw.props.HighestPriorityStatusEffect=w.null
        w.fire("OnStatusEffectEnd",c)
        w.atEnd=w.atEnd or w.requests[#w.requests]
        if not c.__raw.props.ApplyMaterialSwitch then return end
        c.__raw.props.MaterialSwitchIsFading=true
        w.step(300)
        for i,row in ipairs(c.__raw.rows) do local saved=c.__raw.data[row[INDEX]+1][SAVED].__raw
            for j=1,#saved do if not (stuck and stuck(i,j)) then row[PRIM].__raw.methods.SetMaterial(row[PRIM],j-1,saved[j]) end end end
        c.__raw.props.MaterialSwitchIsFading=false
        w.fire("MaterialSwitchFadeFinished",c)
    end
    function w.step(ms)
        local stop=w.now+ms
        while true do
            table.sort(w.queue,function(a,b) if a.at~=b.at then return a.at<b.at end return a.n<b.n end)
            local e=w.queue[1]
            if not e or e.at>stop then break end
            table.remove(w.queue,1)
            w.now=math.max(w.now,e.at)
            e.fn()
        end
        w.now=stop
    end
    function w.look()
        local out={}
        for _,m in ipairs(w.wear) do for j=1,m.__raw.slots do
            local v=m.__raw.methods.GetMaterial(m,j-1)
            out[#out+1]=m.__raw.name..j.."="..(v.__raw.valid and v.__raw.name or "DEAD")
        end end
        return table.concat(out," ")
    end
    function w.worst() local at,top=0,0 for t,us in pairs(w.frames) do if us>top then at,top=t,us end end return top,at end
    function w.forget() w.frames,w.calls={},{} end

    local env=setmetatable({
        require=function(n)
            -- Only files since 0.5.0 ask for the marks of the reflections, see komp_ssr_marks.lua.
            if n=="KrinikFirstPersonMarks" then w.marks=0 return function(p)
                assert(p:IsPlayerControlled(),"marks for a stranger") w.marks=w.marks+1 end end
            assert(n=="KrinikOblivionChameleon",n) return function(p,s)
            local line=p.__raw.name..":"..s
            if w.requests[#w.requests]~=line then w.requests[#w.requests+1]=line end end end,
        print=function(s) if s:find(" error ",1,true) then w.errors[#w.errors+1]=s end end,
        StaticFindObject=function(n) price(READ_US) return w.registry[n] or w.null end,
        FindFirstOf=function() return w.object("engine","Engine",{GameViewport={World=w.object("map","World")}}) end,
        ExecuteInGameThread=function(f) f() end,
        ExecuteInGameThreadAfterFrames=function(n,f) w.seq=w.seq+1 w.queue[#w.queue+1]={at=w.now+16*n,n=w.seq,fn=f} end,
        ExecuteInGameThreadWithDelay=function(ms,f) w.seq=w.seq+1 w.queue[#w.queue+1]={at=w.now+ms,n=w.seq,fn=f} end,
        RegisterHook=function(n,f) w.hooks[n]=f end},{__index=_G})
    w.object("/Script/Engine.Default__GameplayStatics","Library",{},{
        GetAccurateRealTime=function(_,a,b) a.Seconds,b.PartialSeconds=1,os.clock() end,GetAllActorsOfClass=function(_,_,_,out)
        for _,p in ipairs(w.pawns or {}) do out[#out+1]=p end end})
    assert(loadfile(file,"t",env))()
    return w
end

-- A dressed person as measured on 22 December in run e5 (komp_status_probe.py, KUMM .work/komp042/_work/runs/e5):
-- 13 parts with 40 slots on the body. Sword 2 parts, shield 1, quiver 7 come from run a3. How the 40 slots spread
-- over the parts was not recorded.
local function human(w,name,player)
    local list={}
    for i=1,13 do list[i]=w.mesh(name.."_part"..i,i==1 and 6 or i==2 and 7 or i<8 and 3 or 2,i%5~=0) end
    return w.pawn(name,player,list)
end
local CHAMELEON="Default__BP_effectChameleon_C"

-- Every case returns the pawn's worst frame to check, in microseconds, or nothing when only the result counts.
local cases={
    {"weakness on a creature without gear",function(w)
        local g=w.pawn("ghost",false,{w.mesh("ghost_body",3,true)})
        local body=g.StatusEffectComponent
        w.forget()
        for i=1,4 do w.start(body,w.effect(g,"effectWeakness",false,i),{}) w.step(400) w.finish(g,body) w.step(400) end
        local n=0 for _,v in pairs(w.calls) do n=n+v end
        assert(w.calls.GetMaterial==nil,"asks for materials that no effect has touched")
        return true,n
    end},
    {"invisibility of a creature, two slots stay behind",function(w)
        local g=w.pawn("ghost",false,{w.mesh("ghost_body",3,true)})
        local body,first=g.StatusEffectComponent,w.look()
        w.start(body,w.effect(g,"effectInvisibility",true),g.__raw.meshes) w.step(400)
        assert(w.look():find("_mid1_",1,true),"the invisibility is gone")
        w.finish(g,body,function(_,j) return j>1 end) w.step(400)
        assert(w.look()==first,"the creature keeps effect materials: "..w.look())
        return true
    end},
    {"weakness on a creature that was invisible before",function(w)
        local g=w.pawn("ghost",false,{w.mesh("ghost_body",3,true)})
        local body=g.StatusEffectComponent
        w.start(body,w.effect(g,"effectInvisibility",true),g.__raw.meshes) w.step(400)
        w.finish(g,body) w.step(400)
        local first=w.look()
        w.start(body,w.effect(g,"effectWeakness",false),{}) w.step(400) w.finish(g,body) w.step(400)
        assert(w.look()==first)
        return true
    end},
    {"invisibility of a dressed and armed person",function(w)
        local p=human(w,"bandit",false)
        local sword=w.equip(p,"WeaponActor","sword",2)
        w.equip(p,"ShieldActor","shield",1)
        w.equip(p,"QuiverActor","quiver",7)
        local body,first=p.StatusEffectComponent,w.look()
        w.start(body,w.effect(p,"effectInvisibility",true,1,true),p.__raw.meshes) w.step(3000)
        assert(#w.casts==3,"gear without the effect: "..#w.casts)
        assert(sword.__raw.component.__raw.props.ApplyMaterialSwitch)
        w.finish(p,body,function(i,j) return i==2 and j==3 end) w.step(3000)
        assert(w.look()==first,"the person keeps effect materials")
        return true
    end},
    {"an effect material that died is replaced, also from the model",function(w)
        local g=w.pawn("ghost",false,{w.mesh("ghost_body",3,true),w.mesh("ghost_static",2,false)})
        local body=g.StatusEffectComponent
        w.start(body,w.effect(g,"effectInvisibility",true),g.__raw.meshes) w.step(400)
        g.__raw.props.HighestPriorityStatusEffect=w.null
        local over=g.__raw.meshes[1].__raw.over
        local mid=body.__raw.data[1][MIDS].__raw
        over[1].__raw.valid=false
        body.__raw.data[1][SAVED].__raw[2]=mid[2]
        body.__raw.data[2][SAVED].__raw[1]=w.null
        w.fire("MaterialSwitchFadeFinished",body) w.step(400)
        assert(not w.look():find("_mid",1,true) and not w.look():find("DEAD",1,true),w.look())
    end},
    {"a material of the game itself is left alone",function(w)
        local g=w.pawn("ghost",false,{w.mesh("ghost_body",3,true)})
        local body=g.StatusEffectComponent
        w.start(body,w.effect(g,"effectInvisibility",true),g.__raw.meshes) w.step(400)
        local death=w.material("death_look")
        g.__raw.meshes[1].__raw.over[2]=death
        g.__raw.props.HighestPriorityStatusEffect=w.null
        w.fire("OnStatusEffectEnd",body) w.step(400)
        assert(w.look():find("ghost_body2=death_look",1,true),w.look())
        return true
    end},
    {"weakness on a person whose weapon came late",function(w)
        local p=human(w,"guard",false)
        w.equip(p,"WeaponActor","axe",2)
        w.start(p.StatusEffectComponent,w.effect(p,"effectWeakness",false,1,true),{}) w.step(3000)
        assert(#w.casts==1,"broadcasts "..#w.casts)
        return true
    end},
    {"Chameleon on the hero with a helmet, a bow and a camera change",function(w)
        local p=human(w,"hero",true)
        p.__raw.strength=22
        local bow=w.equip(p,"WeaponActor","bow",1)
        local body,first=p.StatusEffectComponent,w.look()
        local form=w.effect(p,CHAMELEON,true,22,true)
        w.start(body,form,p.__raw.meshes,22) w.step(3000)
        assert(w.look()==first,"the hero wears effect materials under the Chameleon")
        assert(#w.casts==1 and w.atStart=="hero:22","the Chameleon does not start with its event")
        -- A new shield, the camera, then the natural end.
        w.equip(p,"ShieldActor","buckler",1)
        w.hooks["/Script/Altar.VPairedPawn:OnShieldChanged"]({get=function() return p end}) w.step(3000)
        assert(#w.casts==2,"the new shield has no effect")
        local pc=w.object("controller","Controller",{},{IsLocalPlayerController=function() return true end,K2_GetPawn=function() return p end})
        w.hooks["/Script/Altar.VAltarPlayerController:SwitchPOV"]({get=function() return pc end}) w.step(400)
        p.__raw.strength=0
        w.finish(p,body,function(i) return i==1 end)
        w.finish(p,bow.__raw.component) w.step(3000)
        assert(w.atEnd=="hero:0" and w.requests[#w.requests]=="hero:0","the Chameleon does not end with its event")
        for i=1,13 do assert(not w.look():find("hero_part"..i.."_mid",1,true),w.look()) end
    end},
    {"weakness on the hero",function(w)
        local p=human(w,"hero",true)
        w.start(p.StatusEffectComponent,w.effect(p,"effectWeakness",false,1,false),{}) w.step(400)
        assert(w.requests[#w.requests]=="hero:0","the overlay of the hero is not checked")
        w.finish(p,p.StatusEffectComponent) w.step(400)
        return true
    end},
    {"the marks of the reflections are checked after the start and after the end of an effect",function(w)
        -- A reference from before 0.5.0 walks the same way and has no marks to check.
        local asks=w.marks
        local p=human(w,"hero",true)
        local body=p.StatusEffectComponent
        w.start(body,w.effect(p,"effectInvisibility",true),p.__raw.meshes) w.step(400)
        assert(not asks or w.marks>0,"not after the start") w.marks=0
        w.finish(p,body) w.step(400)
        assert(not asks or w.marks>0,"not after the end")
        local g=w.pawn("ghost",false,{w.mesh("ghost_body",3,true)})
        w.start(g.StatusEffectComponent,w.effect(g,"effectInvisibility",true),g.__raw.meshes) w.step(400)
    end},
    {"a save made under an effect",function(w)
        local g=w.pawn("ghost",false,{w.mesh("ghost_body",3,true)})
        local body=g.StatusEffectComponent
        w.start(body,w.effect(g,"effectInvisibility",true),g.__raw.meshes) w.step(400)
        g.__raw.meshes[1].__raw.over[3]=g.__raw.meshes[1].__raw.asset[3].MaterialInterface
        w.pawns={g,human(w,"hero",true)}
        w.hooks["/Script/Altar.VLevelChangeData:OnFadeToGameBeginEventReceived"]() w.step(4000)
        assert(w.look():find("ghost_body3=ghost_body_mid3",1,true),"a slot misses the effect after the load")
        assert(w.requests[#w.requests]=="hero:0")
    end}}

local function run(file)
    local results,failed={},0
    for _,case in ipairs(cases) do
        local w=world(file)
        local ok,budget,calls=pcall(case[2],w)
        local us,at=w.worst()
        if ok and #w.errors>0 then ok,budget=false,w.errors[1] end
        local text=ok and ("%4d us"):format(us) or tostring(budget)
        if ok and budget==true and us>BUDGET_US and arg[3]~="--no-budget" then ok,text=false,("%d us in one frame at %d ms, budget %d"):format(us,at,BUDGET_US) end
        if not ok then failed=failed+1 end
        results[#results+1]={ok=ok,text=text,calls=calls,look=w.look(),casts=table.concat(w.casts," "),requests=table.concat(w.requests," ")}
    end
    return results,failed
end

local tested,failed=run(assert(arg[1],"which KrinikStatus.lua?"))
local reference=arg[2] and run(arg[2])
for i,r in ipairs(tested) do
    local note=""
    if reference then
        for _,field in ipairs({"look","casts","requests"}) do
            if r[field]~=reference[i][field] then failed=failed+1 r.ok=false note=note.." DIFFERS in "..field end
        end
        note=note.." | reference "..reference[i].text
    end
    print((r.ok and "pass " or "FAIL ")..cases[i][1].." | "..r.text..note)
end
print(failed==0 and "OK" or failed.." FAILED")
os.exit(failed==0 and 0 or 1)
