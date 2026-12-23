-- Reads and view changes of the living game for komp_live.py, appended to the actions of the remote for one call. The mode names the branch.
actions.cameratest=function(mode)
 local pc=controller()
 local function find(n) return StaticFindObject("/Script/Engine."..n) end
 local function id(c) return c:GetFName():ToString() end
 local report={}
 local function add(s) report[#report+1]=s end
 if mode=="detail" or mode=="native" then
  local p=pc:K2_GetPawn()
  local gear=p.WeaponsPairingComponent
  local effect=p.HighestPriorityStatusEffect
  for _,slot in ipairs({"WeaponActor","ShieldActor"}) do
   local a=gear[slot]
   if valid(a) then
    if mode=="native" and valid(effect) then
     local old=gear.WantedStatusEffect
     gear.WantedStatusEffect=effect
     if slot=="WeaponActor" then gear:CallTextureEffectBroadcastStartOnWeapon(a)
     else gear:CallTextureEffectBroadcastStartOnShield(a,true) end
     gear.WantedStatusEffect=old
    end
    local b=a:GetComponentByClass(p.StatusEffectComponent:GetClass())
    add(id(a).." "..(valid(b) and valid(b.Form) and id(b.Form) or "-"))
    for _,entry in ipairs(a:K2_GetComponentsByClass(find("MeshComponent"))) do
     local c=entry:get()
     local mat=c.OverlayMaterial
     local s=id(c).." overlay="..(valid(mat) and id(mat) or "-").." worn="..(valid(c:GetMaterial(0)) and id(c:GetMaterial(0)) or "-")
     for _,n in ipairs({"OverlayMaterialMaxDrawDistance","bDoDither","DitherScale","bRenderCustomDepth","bRenderInMainPass","bVisible","bHiddenInGame","bOwnerNoSee","bOnlyOwnerSee"}) do
      s=s.." "..n.."="..tostring(c[n])
     end
     add(s)
    end
   end
  end
  return table.concat(report,"\n")
 end
 if mode=="trace" then
  local path=(pc:GetFullName():gsub("^%S+ ",""))
  local prev=""
  local function frame(i)
   local player=StaticFindObject(path)
   if not valid(player) then return end
   local p=player:K2_GetPawn()
   if not valid(p) then return end
   local result={}
   for _,slot in ipairs({"WeaponActor","ShieldActor"}) do
    local a=p.WeaponsPairingComponent[slot]
    if valid(a) then
     local parent=a:GetAttachParentActor()
     for _,entry in ipairs(a:K2_GetComponentsByClass(find("MeshComponent"))) do
      local c=entry:get()
      local m=c.OverlayMaterial
      result[#result+1]=id(a)..":"..id(c)..":"..(valid(parent) and id(parent) or "-")..":"..tostring(c:IsVisible())..":"..tostring(c.bHiddenInGame)..":"..(valid(m) and id(m) or "-")
     end
    end
   end
   local message=table.concat(result,",")
   if prev~=message then print("[Trace263] "..i.." "..message.."\n") prev=message end
   if i<440 then ExecuteInGameThreadAfterFrames(2,function() frame(i+2) end) end
  end
  frame(0)
  return "tracing"
 end
 if mode=="jewels" then
  local p=pc:K2_GetPawn()
  local all={}
  p:GetAttachedActors(all,true,true)
  for _,entry in ipairs(all) do
   local actor=entry:get()
   if valid(actor) then add(id(actor)) end
  end
  return table.concat(report," | ")
 end
 if mode=="litoff" then
  local a=KLitPath and StaticFindObject(KLitPath)
  if not valid(a) then return "not found" end
  local rt=a.CaptureComponent2D.TextureTarget
  a.CaptureComponent2D.bCaptureEveryFrame=false
  a:K2_DestroyActor()
  if valid(rt) then find("Default__KismetRenderingLibrary"):ReleaseRenderTarget2D(rt) end
  KLitPath=nil
  return "off"
 end
 if mode=="events" then
  local p=pc:K2_GetPawn()
  local s=p.WeaponsPairingComponent
  for _,obj in ipairs({s,s.ShieldActor,p}) do
   if valid(obj) then
    local cls=obj:GetClass()
    for n=1,7 do
     if not valid(cls) then break end
     add(id(cls))
     cls:ForEachFunction(function(f)
      if id(f):lower():find("equip") or id(f):lower():find("shield") or id(f):lower():find("attach") then add(f:GetFullName()) end
     end)
     cls=cls:GetSuperStruct()
    end
   end
  end
  return table.concat(report," ")
 end
 if mode=="methods" then
  for _,name in ipairs({"PrimitiveComponent","SceneCaptureComponent","SceneCaptureComponent2D","SceneCapture2D","KismetRenderingLibrary","SceneComponent"}) do
   local cls=find(name)
   add(name)
   if valid(cls) then
    cls:ForEachFunction(function(f)
     local n=id(f)
     if n:find("Render") or n:find("Scene") or n:find("Captur") or n:find("Shadow") or n:find("Hide") or n:find("Show") or n:find("Visib") then add(" "..n) end
    end)
    cls:ForEachProperty(function(f)
     local n=id(f)
     if n:find("FirstPerson") or n:find("Captur") or n:find("DepthPass") or n:find("MainPass") or n:find("Occluder") or n=="TextureTarget" then add(" ."..n) end
    end)
   end
  end
  return table.concat(report," ")
 end
 if mode=="geometry" then
  local player=pc:K2_GetPawn()
  local bow=weaponComponent(pc):GetEquippedWeaponActor()
  local prim=find("PrimitiveComponent")
  for _,o in ipairs({player,bow}) do
   if valid(o) then
    for _,e in ipairs(o:K2_GetComponentsByClass(prim)) do
     local c=e:get()
     if valid(c) and c:IsVisible() and not c.bHiddenInGame and c.bRenderInMainPass then
      local a=c:GetAttachParent()
      local s=id(o).." / "..id(c).." parent="..(valid(a) and id(a) or "none")
      for _,k in ipairs({"bRenderInDepthPass","bVisibleInSceneCaptureOnly","bHiddenInSceneCapture","bUseAsOccluder","bRenderCustomDepth","CustomDepthStencilValue","bVisibleInReflectionCaptures","bVisibleInRayTracing","CastShadow","bCastContactShadow"}) do s=s.." "..k.."="..tostring(c[k]) end
      add(s)
     end
    end
   end
  end
  return table.concat(report,"\n")
 end
 if mode=="restart" then
  RestartMod("StatusEffectFix")
  return "queued"
 end
 if mode=="audit" or mode=="third" or mode=="first" then
  if mode~="audit" then
   local pov=mode=="third" and 1 or 0
   pc:ExitVanityCamera()
   pc.PlayerCameraManager:StopVanityCameraTimer()
   if pc.POV~=pov then pc:SwitchPOV(pov,true) end
   return "requested "..pov
  end
  local p=pc:K2_GetPawn()
  local comp=p.StatusEffectComponent
  local actorClass=comp:GetClass()
  local meshClass=find("MeshComponent")
  local function name(x) return valid(x) and id(x) or "-" end
  local pairing=p.WeaponsPairingComponent
  local av=p.ActorValuesPairingComponent
  add("pov="..pc.POV.." strength="..av:GetIntModifiedActorValue(46).." top="..name(p.HighestPriorityStatusEffect))
  local function each(o,source)
   if not valid(o) then return end
   local b=o:GetComponentByClass(actorClass)
   add(source.." "..id(o).." attached="..name(o:GetAttachParentActor()))
   local marked={}
   if valid(b) then
    add("status "..name(b.Form).." parts="..#b.PrimitiveData.." effects="..#b.ComponentInvisibilityData.." fading="..tostring(b.MaterialSwitchIsFading).." rebuilding="..tostring(b.MaterialSwitch_EffectIsStarting))
    for j=1,math.min(128,#b.PrimitiveData) do
     local c=b.PrimitiveData[j].Primitive_6_227053014800D8A1E6F7BE99328BE691
     if valid(c) then marked[c:GetAddress()]=true end
    end
   end
   for _,e in ipairs(o:K2_GetComponentsByClass(meshClass)) do
    local c=e:get()
    if valid(c) then
     add(("%s | %s | visible=%s | status=%s | overlay=%s"):format(id(c),name(c:GetAttachParent()),tostring(c:IsVisible() and not c.bHiddenInGame),tostring(marked[c:GetAddress()] or false),name(c.OverlayMaterial)))
    end
   end
  end
  each(p,"pawn")
  for _,k in ipairs({"WeaponActor","ShieldActor","QuiverActor"}) do each(pairing[k],k) end
  return table.concat(report,"\n")
 end
 if mode=="foreground" or mode=="priority" or mode=="priorityreset" or mode:match("^lit%d+$") or mode=="owned" or mode=="depth" or mode=="capture" or mode=="restore" then
  local collect=(function()
-- Local-player geometry, independent of effect material creation.
-- Resolve at ownership and POV events. Never retain UObject wrappers across frames.
local function currentMeshes(pawn, firstOnly)
    local function live(o) return o and o:IsValid() end
    if not live(pawn) or not pawn:IsPlayerControlled() then return nil, "no player" end
    local pairing=pawn.WeaponsPairingComponent
    if not live(pairing) then return nil, "no equipment" end
    local mesh=StaticFindObject("/Script/Engine.MeshComponent")
    if not live(mesh) then return nil, "no mesh class" end
    local result,seen,added={},{},{}
    local owner=pawn:GetAddress()
    local function inView(c)
        if not firstOnly then return true end
        -- Match the camera root on the player, not any item or its material.
        for _=1,32 do
            if not live(c) then return false end
            if c:GetFName():ToString()=="First Person Root" then
                local actor=c:GetOwner()
                return live(actor) and actor:GetAddress()==owner
            end
            c=c:GetAttachParent()
        end
        return false
    end
    local function include(c)
        if not live(c) or added[c:GetAddress()] then return end
        if c:IsVisible() and not c.bHiddenInGame and c.bRenderInMainPass and inView(c) then
            added[c:GetAddress()]=true
            result[#result+1]=c
        end
    end
    local function collect(actor)
        if not live(actor) or seen[actor:GetAddress()] then return end
        if actor:GetAddress()~=owner then
            local holder=actor:GetAttachParentActor()
            if not live(holder) or holder:GetAddress()~=owner then return end
        end
        seen[actor:GetAddress()]=true
        for _,entry in ipairs(actor:K2_GetComponentsByClass(mesh)) do
            include(entry:get())
        end
    end
    collect(pawn)
    -- The native body list includes modular clothing actors but omits the
    -- first-person arms on 1.512.105.0. Walk the player's own attached
    -- modular actors for those pieces. Never include unrelated attachments.
    for _,entry in ipairs(pawn:GetAllVisibleMeshComponents(false)) do
        local c=entry:get()
        if live(c) then
            local actor=c:GetOwner()
            if live(actor) then
                local parent=actor:GetAttachParentActor()
                if actor:GetAddress()==owner or (live(parent) and parent:GetAddress()==owner) then include(c) end
            end
        end
    end
    if firstOnly then
        local body=StaticFindObject("/Script/Altar.VModularBodyPartBase")
        if live(body) then
            local children={}
            pawn:GetAttachedActors(children,true,false)
            for _,entry in ipairs(children) do
                local actor=entry:get()
                if live(actor) and actor:IsA(body) then collect(actor) end
            end
        end
    end
    -- StatusEffectFix gear.actors uses these native slot references. Armor
    -- and the drawn arrow are pawn components, not separate inventory scans.
    for _,slot in ipairs({"WeaponActor","ShieldActor","QuiverActor"}) do collect(pairing[slot]) end
    if #result==0 then return nil, "no visible player meshes" end
    return result
end
return currentMeshes
  end)()
  local p=pc:K2_GetPawn()
  local success,list,err=pcall(collect,p,pc.POV==0)
  if not success then return "lookup error "..tostring(list) end
  if not list then return "declined: "..err end
  if mode:match("^lit%d+$") then
   local capture=(function()
-- Stand only. Collect the selected first-person geometry before calling this module.
-- Do not retain UObject wrappers. The readback is for stills, never for the running game.
return function(pc, meshes, folder, filename)
    local function live(o) return o and o:IsValid() end
    assert(pc.POV==0 and #meshes>0 and #meshes<=64)
    local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics")
    local lib=StaticFindObject("/Script/Engine.Default__KismetRenderingLibrary")
    local cm=pc.PlayerCameraManager
    local eye,angle=cm:GetCameraLocation(),cm:GetCameraRotation()
    local pos={X=eye.X,Y=eye.Y,Z=eye.Z}
    local rot={Pitch=angle.Pitch,Yaw=angle.Yaw,Roll=angle.Roll}
    local xf={Rotation={X=0,Y=0,Z=0,W=1},Translation=pos,Scale3D={X=1,Y=1,Z=1}}
    local cls=StaticFindObject("/Script/Engine.SceneCapture2D")
    local actor=gs:BeginDeferredActorSpawnFromClass(pc,cls,xf,1,nil,1)
    assert(live(actor))
    local rt
    local ok,result=pcall(function()
        local pass=actor.CaptureComponent2D
        pass.bCaptureEveryFrame=false
        pass.bCaptureOnMovement=false
        actor=gs:FinishSpawningActor(actor,xf,1)
        actor:K2_TeleportTo(pos,rot)
        pass=actor.CaptureComponent2D
        pass.FOVAngle=cm:GetFOVAngle()
        pass.PrimitiveRenderMode=2
        pass.CaptureSource=8
        local settings=pass.PostProcessSettings
        settings.bOverride_AutoExposureMethod=true
        settings.AutoExposureMethod=2
        settings.bOverride_AutoExposureApplyPhysicalCameraExposure=true
        settings.AutoExposureApplyPhysicalCameraExposure=false
        settings.bOverride_AutoExposureBias=true
        settings.AutoExposureBias=-5
        settings.bOverride_BloomIntensity=true
        settings.BloomIntensity=0
        pass.PostProcessBlendWeight=1
        pass.bAlwaysPersistRenderingState=true
        for _,c in ipairs(meshes) do pass:ShowOnlyComponent(c) end
        rt=lib:CreateRenderTarget2D(pc,1280,720,3,{R=0,G=0,B=0,A=1},false,false)
        assert(live(rt))
        pass.TextureTarget=rt
        if mode=="lit99" then
            pass.bCaptureEveryFrame=true
            return (actor:GetFullName():gsub("^%S+ ",""))
        end
        pass:CaptureScene()
        lib:ExportRenderTarget(pc,rt,folder,filename)
        return ("lit count=%d fov=%.2f yaw=%.2f pitch=%.2f"):format(#meshes,pass.FOVAngle,rot.Yaw,rot.Pitch)
    end)
    if ok and mode=="lit99" then
        KLitPath=result
        return result
    end
    if live(actor) then actor:K2_DestroyActor() end
    if live(rt) then lib:ReleaseRenderTarget2D(rt) end
    assert(ok,result)
    return result
end

   end)()
   local ok,res=pcall(capture,pc,list,"D:/work/ai_sandbox/KUMM/.work/effect263/",mode..".png")
   return tostring(ok).." "..tostring(res)
  end
  if mode=="foreground" or mode=="priority" or mode=="priorityreset" then
   local fn=(function()
-- Scope: first-person priority experiment in a still shot. Reacquire on restore.
return function(pc, meshes, mode)
    assert(pc.POV==0 and #meshes>0 and #meshes<=64)
    local function key(c) return c:GetFullName().."@"..c:GetAddress() end
    local function get(c)
        return {c.DepthPriorityGroup,c.ViewOwnerDepthPriorityGroup,c.bUseViewOwnerDepthPriorityGroup,c.bRenderInMainPass}
    end
    local function set(c,values)
        c.DepthPriorityGroup=values[1]
        c.ViewOwnerDepthPriorityGroup=values[2]
        c.bUseViewOwnerDepthPriorityGroup=values[3]
        -- Rebuild the primitive render state once after updating the reflected properties.
        c:SetRenderInMainPass(false)
        c:SetRenderInMainPass(values[4])
    end
    if mode=="foreground" then
        assert(not Priority264)
        local snapshot={}
        for _,c in ipairs(meshes) do
            local v=get(c)
            assert(type(v[1])=="number" and type(v[2])=="number" and type(v[3])=="boolean" and v[4]==true)
            snapshot[key(c)]=v
        end
        Priority264=snapshot
        for _,c in ipairs(meshes) do set(c,{1,1,true,true}) end
    elseif mode=="priorityreset" and Priority264 then
        for _,c in ipairs(meshes) do
            local old=Priority264[key(c)]
            if old then
                set(c,old)
                local v=get(c)
                for i=1,4 do assert(v[i]==old[i]) end
                Priority264[key(c)]=nil
            end
        end
        assert(not next(Priority264))
        Priority264=nil
    end
    local rows={}
    for _,c in ipairs(meshes) do
        local v=get(c)
        rows[#rows+1]=table.concat({tostring(v[1]),tostring(v[2]),tostring(v[3]),tostring(v[4])},"/")
    end
    return #rows.." "..table.concat(rows," ")
end

   end)()
   local ok,info=pcall(fn,pc,list,mode)
   return tostring(ok).." "..tostring(info)
  end
  local function key(c) return c:GetFullName().."@"..tostring(c:GetAddress()) end
  if mode=="restore" then
   if not KLayer143 then return "idle" end
   for _,c in ipairs(list) do
    local saved=KLayer143[key(c)]
    if saved then
     if c.bVisibleInSceneCaptureOnly~=saved.capture then c:SetVisibleInSceneCaptureOnly(saved.capture) end
     if c.bRenderInDepthPass~=saved.depth then c:SetRenderInDepthPass(saved.depth) end
     if c.bRenderInDepthPass==saved.depth and c.bVisibleInSceneCaptureOnly==saved.capture then KLayer143[key(c)]=nil end
    end
   end
   if next(KLayer143) then return "unresolved" end
   KLayer143=nil
   return "restored"
  end
  if mode~="owned" then
   if KLayer143 or pc.POV~=0 then return "declined" end
   KLayer143={}
   for _,c in ipairs(list) do
    KLayer143[key(c)]={depth=c.bRenderInDepthPass,capture=c.bVisibleInSceneCaptureOnly}
   end
   for _,c in ipairs(list) do
    if mode=="depth" then c:SetRenderInDepthPass(false) else c:SetVisibleInSceneCaptureOnly(true) end
   end
  end
  for _,c in ipairs(list) do add(id(c)..":"..tostring(c.bRenderInDepthPass)..":"..tostring(c.bVisibleInSceneCaptureOnly)) end
  return tostring(#list).." "..table.concat(report," | ")
 end
 if mode=="neck" or mode=="backshot" or mode=="frontshot" or mode=="side" then
  local p=pc:K2_GetPawn()
  local a=KompPhotoCam
  if not valid(a) then a=CamSpawn(pc) KompPhotoCam=a end
  pc:ExitVanityCamera()
  pc.PlayerCameraManager:StopVanityCameraTimer()
  local loc=p:K2_GetActorLocation()
  local yaw=p:K2_GetActorRotation().Yaw+(mode=="backshot" and 20 or mode=="side" and 85 or 155)
  local rad=math.rad(yaw)
  CamCopyLook(a)
  a.CameraComponent.FieldOfView=mode=="neck" and 24 or 57
  MoveCam(a,{X=loc.X-385*math.cos(rad),Y=loc.Y-385*math.sin(rad),Z=loc.Z+155},{Pitch=mode=="neck" and -18 or -21,Yaw=yaw,Roll=0})
  pc:SetViewTargetWithBlend(a,0,0,0,false)
  SetHud(false)
  return "portrait "..yaw
 end
 if mode=="strong" or mode=="normal" or mode=="check" or mode=="redraw" or mode=="swap" then
  local pawn=pc:K2_GetPawn()
  local collect=(function()
-- Local-player geometry, independent of effect material creation.
-- Resolve at ownership and POV events. Never retain UObject wrappers across frames.
local function currentMeshes(pawn, firstOnly)
    local function live(o) return o and o:IsValid() end
    if not live(pawn) or not pawn:IsPlayerControlled() then return nil, "no player" end
    local pairing=pawn.WeaponsPairingComponent
    if not live(pairing) then return nil, "no equipment" end
    local mesh=StaticFindObject("/Script/Engine.MeshComponent")
    if not live(mesh) then return nil, "no mesh class" end
    local result,seen,added={},{},{}
    local owner=pawn:GetAddress()
    local function inView(c)
        if not firstOnly then return true end
        -- Match the camera root on the player, not any item or its material.
        for _=1,32 do
            if not live(c) then return false end
            if c:GetFName():ToString()=="First Person Root" then
                local actor=c:GetOwner()
                return live(actor) and actor:GetAddress()==owner
            end
            c=c:GetAttachParent()
        end
        return false
    end
    local function include(c)
        if not live(c) or added[c:GetAddress()] then return end
        if c:IsVisible() and not c.bHiddenInGame and c.bRenderInMainPass and inView(c) then
            added[c:GetAddress()]=true
            result[#result+1]=c
        end
    end
    local function collect(actor)
        if not live(actor) or seen[actor:GetAddress()] then return end
        if actor:GetAddress()~=owner then
            local holder=actor:GetAttachParentActor()
            if not live(holder) or holder:GetAddress()~=owner then return end
        end
        seen[actor:GetAddress()]=true
        for _,entry in ipairs(actor:K2_GetComponentsByClass(mesh)) do
            include(entry:get())
        end
    end
    collect(pawn)
    -- The native body list includes modular clothing actors but omits the
    -- first-person arms on 1.512.105.0. Walk the player's own attached
    -- modular actors for those pieces. Never include unrelated attachments.
    for _,entry in ipairs(pawn:GetAllVisibleMeshComponents(false)) do
        local c=entry:get()
        if live(c) then
            local actor=c:GetOwner()
            if live(actor) then
                local parent=actor:GetAttachParentActor()
                if actor:GetAddress()==owner or (live(parent) and parent:GetAddress()==owner) then include(c) end
            end
        end
    end
    if firstOnly then
        local body=StaticFindObject("/Script/Altar.VModularBodyPartBase")
        if live(body) then
            local children={}
            pawn:GetAttachedActors(children,true,false)
            for _,entry in ipairs(children) do
                local actor=entry:get()
                if live(actor) and actor:IsA(body) then collect(actor) end
            end
        end
    end
    -- Use the native slot references. Armor
    -- and the drawn arrow are pawn components, not separate inventory scans.
    for _,slot in ipairs({"WeaponActor","ShieldActor","QuiverActor"}) do collect(pairing[slot]) end
    if #result==0 then return nil, "no visible player meshes" end
    return result
end
return currentMeshes


  end)()
  local strength=pawn.ActorValuesPairingComponent:GetIntModifiedActorValue(46)
  local meshes=assert(collect(pawn,false))
  local seen={}
  add("strength="..strength.." meshes="..#meshes)
  for _,c in ipairs(meshes) do
   local o=c.OverlayMaterial
   local value="-"
   if valid(o) and id(o):match("^KOMPChameleon_%d+$") and valid(o.Parent) and id(o.Parent)=="MIC_StatusEffect_Chameleon_PlayerOnly" then
    if mode=="redraw" then
     if c.bRenderInMainPass then c:SetRenderInMainPass(false) c:SetRenderInMainPass(true) end
    elseif mode=="swap" then
     c:SetOverlayMaterial(nil)
     c:SetOverlayMaterial(o)
    elseif mode~="check" and strength>0 and not seen[o:GetAddress()] then
     local x=math.sqrt(math.min(strength,100)/100)
     o:SetScalarParameterValue(FName("Blend Value"),mode=="strong" and 0 or 1)
     o:SetScalarParameterValue(FName("SpellStrength"),mode=="strong" and 0 or 1-0.55*x)
     o:SetScalarParameterValue(FName("MaxRefraction"),mode=="strong" and 1.1 or 1+0.035*x)
     seen[o:GetAddress()]=true
    end
    value=("%.4f/%.4f"):format(o:K2_GetScalarParameterValue(FName("SpellStrength")),o:K2_GetScalarParameterValue(FName("MaxRefraction")))
   end
   add(id(c:GetOwner()).." "..id(c).." "..value)
  end
  return table.concat(report,"\n")
 end
 if mode=="parts" then
  local p=pc:K2_GetPawn()
  local pawnComp=p.StatusEffectComponent
  local function name(o) return valid(o) and id(o) or "-" end
  local function view(actor)
   if not valid(actor) then return end
   local b=actor:GetComponentByClass(pawnComp:GetClass())
   if not valid(b) then return end
   add(name(actor).." parts="..#b.PrimitiveData.." status="..name(b.Form))
   for i=1,math.min(#b.PrimitiveData,40) do
    local c=b.PrimitiveData[i].Primitive_6_227053014800D8A1E6F7BE99328BE691
    if valid(c) and c:IsVisible() and not c.bHiddenInGame then
     local o=c.OverlayMaterial
     local m=c:GetMaterial(0)
     local odata=valid(o) and name(o.Parent)=="MIC_StatusEffect_Chameleon_PlayerOnly" and (" %.4f/%.4f"):format(o:K2_GetScalarParameterValue(FName("SpellStrength")),o:K2_GetScalarParameterValue(FName("MaxRefraction"))) or ""
     add(name(c:GetOwner()).." "..id(c).." "..name(o)..odata.." base="..name(m))
    end
   end
  end
  local first=pawnComp.ComponentInvisibilityData
  if #first>0 then
   local mats=first[1].InvisibilityMID_26_5C082F41464FA354245263A3F8E9BF2D
   if #mats>0 and valid(mats[1]) and valid(mats[1].Parent) then add(mats[1].Parent:GetFullName()) end
  end
  view(p)
  for _,k in ipairs({"WeaponActor","ShieldActor","QuiverActor"}) do view(p.WeaponsPairingComponent[k]) end
  return table.concat(report,"\n")
 end
 if mode=="classes" or mode=="povlist" then
  local p=pc:K2_GetPawn()
  local cls=p:GetClass()
  for j=1,12 do
   if not valid(cls) then break end
   add(cls:GetFullName())
   cls:ForEachFunction(function(f)
    local n=id(f)
    if n:find("POV") or n:find("BodyPart") or n:find("VisibleMesh") or n:find("Equip") then add(n) end
   end)
   cls=cls:GetSuperStruct()
  end
  local items={}
  p:GetAttachedActors(items,true,false)
  for j=1,math.min(24,#items) do
   local a=items[j]:get()
   if valid(a) then
    local x=a:GetClass():GetSuperStruct()
    if valid(x) then add(id(a).." "..x:GetFullName()) end
   end
  end
  return table.concat(report,"\n")
 end
 if mode=="api" then
  local f=StaticFindObject("/Script/Altar.VPairedPawn:GetAllVisibleMeshComponents")
  f:ForEachProperty(function(v) add(v:GetFName():ToString().." "..v:GetClass():GetFName():ToString()) end)
  return table.concat(report," ")
 end
 if mode=="visible" then
  local p=pc:K2_GetPawn()
  for _,v in ipairs({true,false}) do
   local meshes=p:GetAllVisibleMeshComponents(v)
   add("visible="..tostring(v).." n="..#meshes)
   for i=1,math.min(80,#meshes) do
    local entry=meshes[i]; local ok,c=pcall(function() return entry:get() end); if not ok then c=entry end
    if c and c.IsValid and valid(c) then add(id(c:GetOwner()).." "..id(c).." "..tostring(c:IsVisible()).." "..tostring(c.bHiddenInGame)) end
   end
  end
  return table.concat(report,"\n")
 end
 if mode=="lock" then
  pc:ExitVanityCamera()
  pc.PlayerCameraManager:StopVanityCameraTimer()
  pc:SetControlRotation({Pitch=-5.83,Yaw=61.99,Roll=0})
 end
 local k=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
 local out={}
 for _,v in ipairs({"r.Water.SingleLayer","r.Water.SingleLayer.Reflection","r.Water.SingleLayer.TiledComposite","r.Water.SingleLayer.DepthPrepass","r.EarlyZPass","r.EarlyZPassMovable","r.HZB.BuildUseCompute","r.Lumen.Visualize","r.SSR.Quality","r.Water.SingleLayer.SSR","r.Lumen.Reflections.ScreenTraces","r.Lumen.Reflections.DistantScreenTraces","r.Lumen.Reflections.SampleSceneColorAtHit","r.Lumen.ScreenProbeGather.ScreenTraces","r.Lumen.HardwareRayTracing","r.ReflectionMethod","r.ContactShadows","r.Shadow.Virtual.Enable","r.AmbientOcclusionLevels","r.CustomDepth","r.SkylightIntensityMultiplier","r.Color.Mid","r.EyeAdaptation.LensAttenuation"}) do
  out[#out+1]=("%s=%g"):format(v,k:GetConsoleVariableFloatValue(v))
 end
 return table.concat(out," ")
end
