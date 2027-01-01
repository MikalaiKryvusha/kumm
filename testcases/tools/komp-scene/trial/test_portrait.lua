-- Regression for the camera hiding the player and stopping nearby breath.
-- Run from KUMM with lua testcases/tools/komp-scene/trial/test_portrait.lua.
local portrait = assert(loadfile("testcases/tools/komp-scene/trial/portrait.lua"))
local function actor(x, horse)
    local a = {bHidden=false, Mesh={}}
    function a:GetAddress() return x end
    function a:K2_GetActorLocation() return {X=x,Y=0,Z=0} end
    function a:GetActorForwardVector() return {X=1,Y=0,Z=0} end
    function a:IsHorse() return horse end
    function a:IsA() return not horse end
    function a:IsDead() return false end
    function a:SetActorHiddenInGame(v) self.bHidden=v end
    function a:GetClass() return self end
    function a:GetFName() return self end
    function a:ToString() return horse and "horse" or "person" end
    function a.Mesh:DoesSocketExist() return not self.missing end
    function a.Mesh:GetSocketLocation() return {X=x+40,Y=0,Z=20} end
    return a
end
local hero, man, mount=actor(0,false), actor(75,false), actor(180,true)
function controller() return {POV=0,K2_GetPawn=function() return hero end} end
function valid(obj) return obj~=nil end
function FindAllOf() return {mount,hero,man} end
function FName(v) return v end
local calls=0
actions={wcam=function() calls=calls+1 hero.bHidden=true return "moved" end}
arg="15 72 71 68"
assert(portrait():find("person 75 cm") and hero.bHidden)
hero.bHidden=false
arg=arg.." breath"
assert(portrait():find("after hidden=false") and not hero.bHidden)
arg="115 -137 -21 -12 breath horse"
mount.bHidden=true
assert(portrait()=="nobody" and calls==2)
mount.bHidden=false
mount.Mesh.missing=true
assert(portrait()=="no mouth" and calls==2)
mount.Mesh.missing=false
assert(portrait():find("horse 180 cm | 335 -137 -1",1,true) and not hero.bHidden)
arg="-95 122 22 17 breath hero"
assert(portrait():find("person 0 cm") and not hero.bHidden)
hero.bHidden=true
assert(portrait():find("after hidden=true") and hero.bHidden)
print("portrait: default, person, missing subject/socket, horse retry and hero visibility passed")
