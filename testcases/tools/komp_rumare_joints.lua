-- One passive sample in the coordinator's Lua action context. No callbacks.
-- [TESTED: 2026-12-29 · d1537slope 010/011 and 015/016, testcases/reports/2026-12-29_coord37.md]
-- Input: "000C4A64 0001E798 lake". See komp_rumare_joints.py and bug 319.
local function joints37(line)
    local id,base=line:match("^(%x%x%x%x%x%x%x%x) (%x%x%x%x%x%x%x%x) lake$")
    local expect={["000C49BA"]="0001E58D",["000C4A64"]="0001E798",["000C46A5"]="0001E798"}
    assert(id and expect[id]==base,"selector")
    local function addr(v)
        local p=v:GetAddress()
        assert(p and p>0,"handle")
        return tostring(p)
    end
    local function fid(n) return n and ("%08X"):format(n & 0xFFFFFFFF) end
    local pc=controller()
    assert(valid(pc) and pc:IsLocalPlayerController(),"controller")
    local hero=pc:K2_GetPawn()
    assert(valid(hero),"hero")
    local w=hero:GetWorld()
    assert(valid(w) and w:GetFName():ToString()=="L_Tamriel","world")
    local actors=FindAllOf("BP_Skeleton_C")
    assert(type(actors)=="table","enumeration")
    local actor,ref
    for _,a in pairs(actors) do
        if valid(a) and valid(a.ActorValuesPairingComponent) then
            local c=a.ActorValuesPairingComponent.ObjectRefComponent
            if valid(c) and fid(c.FormIDInstance)==id then
                assert(not actor and valid(a:GetWorld()) and addr(a:GetWorld())==addr(w),"duplicate or stale")
                actor,ref=a,c
            end
        end
    end
    assert(valid(actor) and actor:IsDead() and valid(ref.TESForm) and fid(ref.TESForm.m_formID)==base,"identity")
    local mesh=actor.Mesh
    assert(valid(mesh) and not valid(mesh.PhysicsAssetOverride),"mesh")
    local skin=mesh.SkinnedAsset
    assert(valid(skin) and skin:GetFullName()=="SkeletalMesh /Game/Art/Creatures/Skeleton/SK_Skeleton.SK_Skeleton","skin")
    local pa=skin.PhysicsAsset
    assert(valid(pa) and pa:GetFullName()=="PhysicsAsset /Game/Art/Creatures/Skeleton/PA_Skeleton.PA_Skeleton","physics")
    assert(not actor.bHidden and mesh:IsVisible() and actor:GetActorEnableCollision(),"presence")
    local function unit(v)
        return v and math.abs(v.X-1)<0.0001 and math.abs(v.Y-1)<0.0001 and math.abs(v.Z-1)<0.0001
    end
    assert(unit(actor:GetActorScale3D()) and unit(mesh:K2_GetComponentScale()) and unit(mesh.RelativeScale3D),"scale")
    local function vec(v) return ("%.3f,%.3f,%.3f"):format(v.X,v.Y,v.Z) end
    local pivot=actor:K2_GetActorLocation()
    local out={"J37",id,base,table.concat({addr(w),addr(pc),addr(hero)},":"),
        table.concat({addr(actor),addr(ref),addr(mesh),addr(skin),addr(pa)},":"),
        vec(pivot),vec(hero:K2_GetActorLocation()),vec(mesh:K2_GetComponentLocation())}
    -- Ordered by PA_Skeleton.SkeletalBodySetups. Skip only the kinematic GAME_Root.
    local names={"Root_M","Spine1_M","Chest_M","Head_M","Elbow_L","Hip_L","Knee_L",
        "Spine2_M","Neck_M","Scapula_L","Shoulder_L","Wrist_L","ThumbFinger1_L",
        "IndexFinger1_L","IndexFinger2_L","MiddleFinger1_L","MiddleFinger2_L",
        "RingFinger1_L","RingFinger2_L","PinkyFinger1_L","PinkyFinger2_L",
        "Scapula_R","Shoulder_R","Elbow_R","Wrist_R","IndexFinger1_R","IndexFinger2_R",
        "MiddleFinger1_R","MiddleFinger2_R","PinkyFinger1_R","PinkyFinger2_R",
        "RingFinger1_R","RingFinger2_R","ThumbFinger1_R","Ankle_L","Knee_R","Hip_R",
        "Ankle_R","Jaw_M"}
    local function q(v)
        assert(v==v and math.abs(v)<1e7,"invalid number")
        return math.floor(v*100+0.5)
    end
    for i,name in ipairs(names) do
        local b=FName(name)
        assert(mesh:DoesSocketExist(b),"missing "..name)
        local p=mesh:GetSocketLocation(b)
        local r=mesh:GetSocketRotation(b)
        local c=mesh:GetCenterOfMass(b)
        local moving=mesh:IsSimulatingPhysics(b) and 1 or 0
        out[#out+1]=("%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d"):format(
            i==39 and 39 or i-1,moving,q(p.X-pivot.X),q(p.Y-pivot.Y),q(p.Z-pivot.Z),
            q(r.Pitch),q(r.Yaw),q(r.Roll),q(c.X-p.X),q(c.Y-p.Y),q(c.Z-p.Z))
    end
    return table.concat(out,"|")
end
local ok,value=pcall(joints37,arg)
if not ok then return "HOLD J37 "..tostring(value) end
return value
