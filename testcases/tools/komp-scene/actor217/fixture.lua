-- Append to the guarded scene with the supplied test store and wolf role.
local path="D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/MSPR/mods/KompPopulation.dll"
local world=assert(loadfile(dir.."KrinikOblivionNPCManager/store.lua"))()(assert(package.loadlib(path,"storage")))
actions.sequence=function()return world.read("KOMP:lastUID") or "empty" end
actions.deliver=function()
 assert(PopTest.hold and PopTest.resume)
 local callback=PopTest.resume
 PopTest.hold,PopTest.resume=false,nil
 callback()
 return "delivered"
end
-- Fault injection only in the isolated lake trial, while collection is held.
actions.conflict=function(arg)
 assert(KompNoAI and (PopTest.hold or not PopTest.pop:idle()))
 local k=assert(actions.savedrow():match("^(KOMP:actor:ff%x%x%x%x%x%x)=[^,]*$"))
 if arg=="inject" and not world.read(k) and actions.savedrow()==k.."=missing" then
  world.save(k,"occupied")
 elseif arg=="remove" and world.read(k)=="occupied" then
  world.remove(k)
 else return "refused" end
 return actions.savedrow()
end
local function note(s) table.insert(PopTest.log,s) end
actions.observe=function()
 if PopTest then return "busy" end
 local create=assert(loadfile(dir.."KrinikOblivionNPCManager/population.lua"))()
 local route=assert(loadfile(dir.."KrinikOblivionLevelingSystem/pairing.lua"))()
 PopTest={log={},seen={}}
 local submit=assert(package.loadlib(path,"submit"))
 local collect=assert(package.loadlib(path,"collect"))
 local function report(ok,s,a)
  note(("%s uid=%s %s"):format(ok and "done" or "failed",a and a.uid or "-",s))
 end
 local function later(f,frames)
  if PopTest.hold then PopTest.resume=f else ExecuteInGameThreadAfterFrames(frames or 2,f) end
 end
 local pop=create(Manager,growth,world,submit,collect,later,report,assert(package.loadlib(path,"release")))
 PopTest.pop=pop
 local pair,loading,ready=route(function(id,base)
  local a=pop:restore(id,base)
  note(("pair %08x %s"):format(id,a and a.uid or "-"))
 end,function() pop:loading() end)
 local function watch(h,f)
  RegisterHook("/Script/Altar."..h,function(ctx)
   local ok,msg=pcall(f,ctx)
   if not ok then note("failed "..tostring(msg)) end
  end)
 end
 watch("VLevelChangeData:OnFadeToBlackBegin",function()
  note("loading")
  loading()
  if PopTest.resume then
   PopTest.hold=false
   local f=PopTest.resume
   PopTest.resume=nil
   later(f)
  end
 end)
 watch("VLevelChangeData:OnFadeToGameBegin",function()note("begin");ready()end)
 watch("VLevelChangeData:OnFadeToGameEnd",function()note("visible")end)
 watch("VActorPairingComponent:InitializeFeaturePairing",function(ctx)
  local av=ctx:get()
  if not valid(av) or av:GetClass():GetFName():ToString()~="VActorValuesPairingComponent" then return end
  local ref=av.ObjectRefComponent
  if not valid(ref) or not valid(ref.TESForm) or ref.TESForm.m_formID~=wolf.id then return end
  if ref.FormIDInstance>=0xff000000 then pair(ref.FormIDInstance,wolf.id) end
 end)
 return "registered"
end
actions.freshslot=function()
 if not KompNoAI or not PopTest.pop:idle() or world.read("KOMP:lastUID") or actions.pairview("")~="" then
  return "refused"
 end
 PopTest.born,PopTest.control=false,false
 return "fresh"
end
actions.birth=function(arg)
 local p=PopTest.pop
 if not KompNoAI or PopTest.born or world.read("KOMP:lastUID") or not p:idle() then return "refused" end
 PopTest.born=true
 if arg=="gap" then
  PopTest.hold=true
  local a=p:place(wolf,40,18,125)
  return ("held uid=%d level=%d hp=%d"):format(a.uid,a.level,a.health)
 end
 if arg=="high" then
  local births={}
  for _,input in ipairs({{300,99,125},{255,80,-280},{256,80,330},{32767,80,-420}}) do
   local a=p:place(wolf,table.unpack(input))
   births[#births+1]=("%d=%d/%d"):format(a.uid,a.level,a.health)
  end
  return table.concat(births," ")
 end
 local first=p:place(wolf,40,18,125)
 local second=p:place(wolf,40,74,-280)
 return ("%d=%d/%d %d=%d/%d"):format(first.uid,first.level,first.health,second.uid,second.level,second.health)
end
actions.savedrow=function()
 local rows={}
 for _,o in ipairs(FindAllOf("Character") or {}) do
  if valid(o) and valid(o.ActorValuesPairingComponent) then
   local ref=o.ActorValuesPairingComponent.ObjectRefComponent
   if valid(ref) and valid(ref.TESForm) and ref.TESForm.m_formID==wolf.id then
    local k=("KOMP:actor:%08x"):format(ref.FormIDInstance)
    rows[#rows+1]=k.."="..(world.read(k) or "missing")
   end
  end
 end
 return table.concat(rows,",")
end
actions.releasebinding=function()
 local p=PopTest.pop
 assert(KompNoAI and PopTest.born and p:idle())
 local a=assert(p.manager.byUID[1])
 p:retire(a)
 return "retired"
end
actions.events=function()
 local s=(PopTest.pop:idle() and "idle " or "busy ")..table.concat(PopTest.log,"|")
 PopTest.log={}
 return s
end
actions.control=function()
 if not KompNoAI or PopTest.control or not PopTest.pop:idle() then return "refused" end
 PopTest.control=true
 engineCommand("player.placeatme 0006e912 1 270 3")
 return "sent"
end
actions.pairview=function(arg)
 local pc=controller()
 local lines={}
 local pop=PopTest.pop
 for _,o in ipairs(FindAllOf("Character") or {}) do
  if valid(o) and valid(o.ActorValuesPairingComponent) then
   local av=o.ActorValuesPairingComponent
   local ref=av.ObjectRefComponent
   if valid(ref) and valid(ref.TESForm) and ref.TESForm.m_formID==wolf.id then
    local id=ref.FormIDInstance
    local a=pop.manager.live[id]
    local pos=o:K2_GetActorLocation()
    local src=pc.PlayerCameraManager:GetCameraLocation()
    local dx,dy,dz=pos.X-src.X,pos.Y-src.Y,pos.Z-src.Z
    local d=math.sqrt(dx*dx+dy*dy)
    local uid=a and a.uid or 0
    if arg=="inspect" then pop:inspect(id,wolf.id) end
    if tonumber(arg)==uid then
     pc:ExitVanityCamera()
     pc.PlayerCameraManager:StopVanityCameraTimer()
     pc:SetControlRotation({Pitch=math.deg(math.atan(dz,d)),Yaw=math.deg(math.atan(dy,dx)),Roll=0})
    end
    lines[#lines+1]=("uid=%d ref=%08x level=%d manager=%.9g/%.9g game=%d/%d pos=%.1f,%.1f,%.1f"):format(uid,id,a and a.level or 0,a and a.health or 0,a and a.effectiveMaxHealth or 0,av:GetIntModifiedActorValue(8),av:GetIntBaseActorValue(8),pos.X,pos.Y,pos.Z)
   end
  end
 end
 table.sort(lines)
 return table.concat(lines,"|")
end
actions.shore=function(arg)
 assert(KompNoAI and PopTest and PopTest.pop:idle())
 local pc=controller()
 local p=pc:K2_GetPawn()
 local pos=p:K2_GetActorLocation()
 assert(p:IsPlayerControlled() and p:GetFullName():find("L_Tamriel"))
 assert(math.abs(pos.X-67256)<1100 and math.abs(pos.Y+118526)<1000)
 pc:ExitVanityCamera()
 pc.PlayerCameraManager:StopVanityCameraTimer()
 local yaw=tonumber(arg) or 180
 assert(yaw>=-180 and yaw<=180)
 pc:SetControlRotation({Pitch=0,Yaw=yaw,Roll=0})
 local sub=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local act=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Movement/IA_Game_Movement_MovementForward.IA_Game_Movement_MovementForward")
 assert(valid(sub) and valid(act))
 local count=45
 local function step()
  if not valid(p) or not valid(sub) or not valid(act) then return end
  sub:InjectInputVectorForAction(act,{X=1,Y=0,Z=0},{},{})
  count=count-1
  if count>0 then ExecuteInGameThreadWithDelay(16,step) end
 end
 step()
 return "walking"
end
actions.actorproof=function()
 assert(KompNoAI)
 local path="D:/work/ai_sandbox/KUMM/.work/komp112/actor217/"
 assert(package.loadlib(path.."actors.dll","scan"))()
 local f=assert(io.open(path.."read.txt"))
 local v=f:read("*a")
 f:close()
 return v
end
return actions
