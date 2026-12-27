-- Append to the ordinary KompScene actions before its return. No generator
-- or pairing hook is registered here. Read only the installed mod's records.
local bin="D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/"
local function get(k)
 local storage=assert(package.loadlib(bin.."MSPR/mods/KompPopulation.dll","storage"))
 return storage(0,k) or "error"
end
actions.sequence=function()return get("KOMP:lastUID")end
actions.monsters=function(arg)
 local roles=assert(loadfile(bin.."ue4ss/Mods/KrinikOblivionNPCManager/Scripts/roles.lua"))()
 local lines={}
 for _,o in ipairs(FindAllOf("Character") or {}) do
  if valid(o) and valid(o.ActorValuesPairingComponent) then
   local av=o.ActorValuesPairingComponent
   local ref=av.ObjectRefComponent
   if valid(ref) and valid(ref.TESForm) and roles[ref.TESForm.m_formID] then
    local id=ref.FormIDInstance
    local values={}
    for i=8,32 do if i~=11 then values[#values+1]=av:GetIntModifiedActorValue(i) end end
    local row=get(("KOMP:actor:%08x"):format(id))
    local pos=o:K2_GetActorLocation()
    local pc=controller()
    local src=pc.PlayerCameraManager:GetCameraLocation()
    local dx,dy,dz=pos.X-src.X,pos.Y-src.Y,pos.Z-src.Z
    local d=math.sqrt(dx*dx+dy*dy)
    if arg==("%08x"):format(id) then
     pc:ExitVanityCamera()
     pc.PlayerCameraManager:StopVanityCameraTimer()
     pc:SetControlRotation({Pitch=math.deg(math.atan(dz,d)),Yaw=math.deg(math.atan(dy,dx)),Roll=0})
    end
    lines[#lines+1]=("%08x %08x %s %s %.0f"):format(id,ref.TESForm.m_formID,row,table.concat(values,","),d)
   end
  end
 end
 table.sort(lines)
 return table.concat(lines,"\n")
end
actions.impden=function()assert(KompNoAI);engineCommand("coc RobbersGlenCave",true)end
actions.ogreden=function()assert(KompNoAI);engineCommand("coc WindCave",true)end
actions.ratden=function()assert(KompNoAI);engineCommand("coc CrackedWoodCave",true)end
actions.herolevel=function(arg)
 assert(KompNoAI and (arg=="15" or arg=="40" or arg=="300"))
 engineCommand("player.setlevel "..arg)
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
