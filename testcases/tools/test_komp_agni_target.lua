-- Offline controls for the read-only dialogue target observation.
local function object(id)
    return {GetAddress=function() return id end}
end
function valid(o) return type(o) == "table" end
local function yes() return true end
local function no() return false end
local scene,pc,pawn,ref,actor,wall=object(11),object(12),object(13),object(14),object(15),object(16)
function controller() return pc end
function pc:K2_GetPawn() return pawn end
pc.HostileAIs={}
pc.IsLocalPlayerController=yes
pc.IsMoveInputIgnored=no
pc.IsLookInputIgnored=no
pc.PlayerCameraManager={GetCameraLocation=function() return {X=0,Y=0,Z=0} end,
                         GetCameraRotation=function() return {Yaw=0,Pitch=0} end}
pawn.ActorValuesPairingComponent={ObjectRefComponent={FormIDInstance=20}}
pawn.IsDead=no
function pawn:GetWorld() return scene end
function pawn:GetLastHitObjectRefComponent() return ref end
function actor:GetWorld() return scene end
function ref:GetOwner() return actor end
function wall:GetFName() return {ToString=function() return "wall" end} end
actor.GetFName=wall.GetFName
ref.FormIDInstance=0x6F0020DC
ref.TESForm={m_formID=0x234B7}
local depth,blocker,owner=225,420,wall
actor.Mesh={GetOwner=ref.GetOwner}
function actor.Mesh:K2_LineTraceComponent(eye,finish,a,b,c,p,n,bone,hit)
    assert(eye.X==0 and finish.X==600)
    hit.Distance=depth
    return depth>0
end
UnrealVersion={IsBelow=yes}
local system={IsGamePaused=no}
function system:LineTraceSingle(hero,eye,finish,channel,a,b,c,hit)
    assert(hero==pawn and eye.X==0 and finish.X==600 and channel==0)
    hit.HitObjectHandle={Actor={Get=function() return owner end}}
    hit.Distance=blocker
    return true
end
function StaticFindObject() return system end
function FindFirstOf() return {IsFreezing=no} end
actions={widgets=function(text)
    if text=="Поговорить" then return ".BoundAction.WidgetTree_51.Text_ActionName\t"..text end
    return ".InfoText.WidgetTree_32.text_block\t"..text
end}
local probe=assert(loadfile("testcases/tools/komp_agni_target.lua"))
local function check(kind) assert(probe():match("^"..kind.." ")) end
check("clear")
blocker=220
check("blocked")
blocker=225
check("blocked")
owner=actor
check("clear")
depth=0
check("blocked")
depth,owner,blocker=225,wall,420
ref.FormIDInstance=0x1234
assert(not pcall(probe))
ref.FormIDInstance=0x6F0020DC
ref.TESForm.m_formID=0x6F0011E4
assert(not pcall(probe))
ref.TESForm.m_formID=0x234B7
check("clear")
print("Agni: foreground, equality, background, body, wrong identity, appearance and retry passed")