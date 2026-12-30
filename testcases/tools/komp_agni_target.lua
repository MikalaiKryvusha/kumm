-- Full RU SynthVoiceRu d17. The operator separately verifies the native ACHR base
-- and SyncMap digest. This probe never starts dialogue. Repeat it at activation.
local pc = controller()
local hero = pc:K2_GetPawn()
local ref = hero:GetLastHitObjectRefComponent()
assert(valid(ref) and ref.FormIDInstance == 0x6F0020DC, "focus")
local actor = ref:GetOwner()
assert(valid(actor) and actor:GetWorld():GetAddress() == hero:GetWorld():GetAddress())
assert(valid(ref.TESForm) and ref.TESForm.m_formID == 0x234B7, "mapped Emfrid appearance")
assert(pc:IsLocalPlayerController() and not pc:IsMoveInputIgnored() and not pc:IsLookInputIgnored())
assert(not hero:IsDead() and not actor.bHidden and #pc.HostileAIs == 0)
assert(not FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing())
assert(not StaticFindObject("/Script/Engine.Default__GameplayStatics"):IsGamePaused(hero))
assert(hero.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance == 20)
local name = actions.widgets("Агни Крепкая Рука")
local prompt = actions.widgets("Поговорить")
assert(name:match("%.InfoText%.WidgetTree_%d+%.text_block\tАгни Крепкая Рука$"))
assert(prompt:match("%.BoundAction%.WidgetTree_%d+%.Text_ActionName\tПоговорить$"))
local cam = pc.PlayerCameraManager
local eye, rot = cam:GetCameraLocation(), cam:GetCameraRotation()
local yaw, pitch = math.rad(rot.Yaw), math.rad(rot.Pitch)
local reach = 600 * math.cos(pitch)
local finish = {X=eye.X+reach*math.cos(yaw),Y=eye.Y+reach*math.sin(yaw),Z=eye.Z+600*math.sin(pitch)}
local sys = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary")
local color = {R=0,G=0,B=0,A=0}
local hit, point, normal, bone, body = {}, {}, {}, {}, {}
local floorHit = sys:LineTraceSingle(hero,eye,finish,0,false,{},0,hit,true,color,color,0.0)
local address, distance, obstacle = "-", 600, "none"
if floorHit then
    local handle = assert(hit.HitObjectHandle)
    local weak
    if UnrealVersion:IsBelow(5,4) then weak=handle.Actor else weak=handle.ReferenceObject end
    local owner=weak:Get()
    assert(valid(owner))
    address, distance, obstacle=tostring(owner:GetAddress()), hit.Distance, owner:GetFName():ToString()
    assert(distance>0 and distance<=600)
end
-- A visibility ray may continue through a pawn. Require direct body contact
-- along the very same segment and reject nearer geometry owned by anyone else.
local mesh=actor.Mesh
assert(valid(mesh) and mesh:GetOwner():GetAddress()==actor:GetAddress())
local met=mesh:K2_LineTraceComponent(eye,finish,false,false,false,point,normal,bone,body)
local depth=met and body.Distance or -1
local key=tostring(actor:GetAddress())
local clear=met and depth>0 and depth<600 and (address==key or depth<distance)
assert(hero:GetLastHitObjectRefComponent():GetAddress()==ref:GetAddress())
return ("%s %s %s %s %s %.2f %.2f %s %s"):format(clear and "clear" or "blocked",
    tostring(hero:GetWorld():GetAddress()),tostring(hero:GetAddress()),tostring(ref:GetAddress()),
    key,depth,distance,address,obstacle)