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
        pass:CaptureScene()
        lib:ExportRenderTarget(pc,rt,folder,filename)
        return ("lit count=%d fov=%.2f yaw=%.2f pitch=%.2f"):format(#meshes,pass.FOVAngle,rot.Yaw,rot.Pitch)
    end)
    if live(actor) then actor:K2_DestroyActor() end
    if live(rt) then lib:ReleaseRenderTarget2D(rt) end
    assert(ok,result)
    return result
end
