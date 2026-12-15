-- Isolated two-wolf test only. Pass the development paths and the existing
-- scene functions. The caller deliberately places one subject at a time.
return function(actions,valid,controller,engineCommand,modRoot,probePath,aimSlot)
local dir=modRoot
local growth=assert(loadfile(dir.."KrinikOblivionLevelingSystem/growth.lua"))()
local Manager=assert(loadfile(dir.."KrinikOblivionNPCManager/actors.lua"))()
local wolf={id=0x6e912,anchor=1,health=20,magicka=0,fatigue=100,combat=25,magic=5,stealth=25,automatic=true}
local function saveMap()
 return FindFirstOf("UVAltarUserInputTextSubsystem").UserInputTextSaveData.UserInputTextsMap
end
local world={
 read=function(k)
  local m=saveMap()
  if m:Contains(k) then return m:Find(k):get():ToString() end
 end,
 save=function(k,v)saveMap():Add(k,FText(v))end,
 remove=function(k)saveMap():Remove(k)end
}
local function note(text)
 if #Oop.events<90 then Oop.events[#Oop.events+1]=text end
end
local function actorId(o)
 if not valid(o) or not valid(o.ActorValuesPairingComponent) then return end
 local av=o.ActorValuesPairingComponent
 local ref=av.ObjectRefComponent
 if not valid(ref) or not valid(ref.TESForm) or ref.TESForm.m_formID~=wolf.id then return end
 return ref.FormIDInstance,av
end
actions.observe=function()
 if not KompNoAI or Oop then return "wrong stage" end
 Oop={manager=Manager.new(growth,world),events={},slots={},seen={}}
 for _,o in ipairs(FindAllOf("Character") or {}) do
  local id=actorId(o)
  if id then Oop.seen[id]=true end
 end
 local result={}
 local function watch(path,fn)
  local ok,msg=pcall(RegisterHook,"/Script/"..path,function(ctx,...)
   if not Oop then return end
   local ok,v=pcall(fn,ctx,...)
   if not ok then note("error "..tostring(v)) end
  end)
  result[#result+1]=path.."="..tostring(ok or msg)
 end
 for _,name in ipairs({"SpawnActorFromFormAtLocationInBlueprint","InitializeActor"}) do
  watch("Altar.OblivionActorFactory:"..name,function() if Oop.pending then note("factory "..name) end end)
 end
 watch("Altar.VActorPairingComponent:InitializeFeaturePairing",function(ctx)
  if not Oop.pending then return end
  local av=ctx:get()
  if not valid(av) or av:GetClass():GetFName():ToString()~="VActorValuesPairingComponent" then return end
  local ref=av.ObjectRefComponent
  if not valid(ref) or not valid(ref.TESForm) or ref.TESForm.m_formID~=wolf.id then return end
  local id=ref.FormIDInstance
  if Oop.seen[id] or id<0xff000000 then return end
  local a=Oop.pending
  Oop.manager:attach(a,id)
  Oop.seen[id]=true
  Oop.slots[#Oop.slots+1]=id
  Oop.pending=nil
  note(("paired %s %08x"):format(a.uid,id))
 end)
 for _,path in ipairs({"Altar.VPairedPawn:OnHitReaction","Engine.Actor:ReceiveAnyDamage","Engine.Actor:ReceivePointDamage"}) do
  watch(path,function(ctx,damage)
   local id,av=actorId(ctx:get())
   if id and Oop.manager.live[id] then
    note(("%s %08x delta=%s hp=%d"):format(path,id,tostring(damage:get()),av:GetIntModifiedActorValue(8)))
   end
  end)
 end
 return table.concat(result,"|")
end
actions.birth=function(arg)
 if not KompNoAI or not Oop or Oop.pending or #Oop.slots>=2 then return "busy" end
 local face=({first=18,second=74})[arg]
 if not face then return "unknown" end
 local a=Oop.manager:create(wolf,40,face)
 Oop.pending=a
 note(("created uid=%s level=%s hp=%s/%s"):format(a.uid,a.level,a.health,a.maxHealth))
 engineCommand("player.placeatme 0006e912 1 125 "..(#Oop.slots==0 and "0" or "2"))
 return Oop.events[#Oop.events]
end
actions.events=function()return table.concat(Oop.events,"|")end
actions.pairview=function(arg)
 local pc=controller()
 local lines={}
 for _,o in ipairs(FindAllOf("Character") or {}) do
  local id,av=actorId(o)
  local a=id and Oop.manager.live[id]
  if a then
   local pos=o:K2_GetActorLocation()
   local src=pc.PlayerCameraManager:GetCameraLocation()
   local dx,dy,dz=pos.X-src.X,pos.Y-src.Y,pos.Z-src.Z
   local d=math.sqrt(dx*dx+dy*dy)
   if id==Oop.slots[aimSlot] and arg~="" then
    pc:ExitVanityCamera()
    pc.PlayerCameraManager:StopVanityCameraTimer()
    pc:SetControlRotation({Pitch=math.deg(math.atan(dz,d))+(tonumber(arg) or 0),Yaw=math.deg(math.atan(dy,dx)),Roll=0})
   end
   lines[#lines+1]=("%s ref=%08x level=%s manager=%s/%s game=%d/%d d=%.1f"):format(a.uid,id,a.level,a.health,a.maxHealth,av:GetIntModifiedActorValue(8),av:GetIntBaseActorValue(8),d)
  end
 end
 table.sort(lines)
 return table.concat(lines,"|")
end

local path=probePath
actions.publish=function(arg)
 local mode,num=arg:match("^(%a+)(%d)$")
 if not (KompNoAI and Oop and mode and (mode=="read" or mode=="write")) then return "wrong stage" end
 local id=Oop.slots[tonumber(num)]
 local a=id and Oop.manager.live[id]
 if not a or a.species~=wolf.id then return "unknown actor" end
 local found=false
 for _,o in ipairs(FindAllOf("Character") or {}) do
  local ref=actorId(o)
  if ref==id then found=true end
 end
 if not found then return "not paired" end
 local call,err=package.loadlib(path,"request")
 if not call then return tostring(err) end
 return call(id,mode=="read" and 0 or tonumber(a.maxHealth)) or "not queued"
end
actions.published=function()
 local call,err=package.loadlib(path,"result")
 if not call then return tostring(err) end
 return call() or "waiting"
end
actions.checkpoint=function(arg)
 local slot=tonumber(arg)
 local id=Oop.slots[slot]
 local actor=Oop.manager.live[id]
 local api=package.loadlib(path,"result")
 if not api or not actor then return "absent" end
 local raw=api()
 if not raw then return "waiting" end
 local k,cur,maximum=raw:match("^(%x+) current=(%d+)%.0 max=(%d+)%.0 ")
 if not k or tonumber(k,16)~=id or maximum~=actor.maxHealth then return raw end
 local delta=tonumber(cur)-tonumber(actor.health)
 if delta~=0 then actor:changeHealth(delta) end
 return raw.." manager="..actor.health.."/"..actor.maxHealth
end
actions.control=function()
 if not KompNoAI or not Oop or Oop.pending or Oop.control then return "refused" end
 Oop.control=true
 engineCommand("player.placeatme 0006e912 1 270 3")
 return "sent"
end
actions.recheck=function()
 local manager=Manager.new(growth,world)
 local result={}
 local order={}
 for _,o in ipairs(FindAllOf("Character") or {}) do
  local id,av=actorId(o)
  if id then
   local a=manager:restore(id,wolf.id)
   if a then order[tonumber(a.uid)]=id end
   result[#result+1]=("%08x %s cur=%d"):format(id,a and a.uid.."="..a.health.."/"..a.maxHealth or "control",av:GetIntModifiedActorValue(8))
  end
 end
 table.sort(result)
 Oop={manager=manager,slots=order,events={},control=true}
 return table.concat(result,"|")
end
return actions


end
