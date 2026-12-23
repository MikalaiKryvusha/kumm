"""Effects of the game that could be breath in the cold or drops from wet clothes, each before the camera: show(g, out). Card nexus-5868. [NOT-TESTED]

run.py calls it at the end of a run with `effects` as the last word, in Bruma, third person. Three stills of each effect, half a second apart, and what the effect lets
us set. The colour, the size and the rate of NS_Static_GasCloud_01 are those the foreign mod found. Nothing is written into the game.
"""
import time

FX = "/Game/Art/FX/"
BREATH = {
    "gas": (FX + "Environment/NS_Static_GasCloud_01", {"SystemSize": .12, "SystemSpawnRate": 6.0}),
    "bottle": (FX + "Environment/NS_Static_BreathBottle_01", {}),
    "breathnet": ("/Game/ArtOriginal/meshes/Architecture/quests/NS_se09breathactivate_vfx_Idle", {}),
    "snowdust": (FX + "Environment/NS_Static_BlowingSnow_01", {}),
}
DROPS = {
    "dripping": (FX + "Environment/NS_Static_DrippingWater_01", {}),
    "step_water": (FX + "Character/NS_CharStep_Water_01", {}),
    "disintegrate": (FX + "Character/NS_CharacterEffect_DisintegrateArmor", {}),
}
# Spawned at the face for breath and at the shoulders for drops, attached to the mesh of the hero, gone with the next one.
SPAWN = """
 local path,bone,values=arg:match("^(%S+) (%S+) ?(.*)$")
 local lib=StaticFindObject("/Script/Niagara.Default__NiagaraFunctionLibrary")
 local system=LoadAsset(path.."."..path:match("[^/]+$")) if not valid(system) then system=StaticFindObject(path.."."..path:match("[^/]+$")) end
 if not valid(system) then return "no asset" end
 local p=controller():K2_GetPawn()
 if KompEffect and KompEffect:IsValid() then KompEffect:K2_DestroyComponent(KompEffect) end
 local c=lib:SpawnSystemAttached(system,p.Mesh,FName(bone),{X=0,Y=0,Z=0},{Pitch=0,Yaw=0,Roll=0},2,false,true,0,true)
 KompEffect=c
 if not valid(c) then return "no component" end
 for name,value in values:gmatch("(%w+)=([%d.]+)") do c:SetVariableFloat(FName("User."..name),tonumber(value)) end
 local box=c.Bounds
 return ("spawned active=%s bounds %.0f"):format(tostring(c:IsActive()),box.SphereRadius)
"""
PARAMETERS = """
 local out={} if not (KompEffect and KompEffect:IsValid()) then return "none" end
 local list=KompEffect.OverrideParameters and KompEffect.OverrideParameters.SortedParameterOffsets
 if not list then return "no list" end
 list:ForEach(function(_,e) out[#out+1]=e:get().Name:ToString() end) return table.concat(out," ")
"""
CLEAR = 'if KompEffect and KompEffect:IsValid() then KompEffect:K2_DestroyComponent(KompEffect) end KompEffect=nil return "clear"'


def show(g, say):
    for kind, bone, table in (("breath", "head", BREATH), ("drops", "spine_04", DROPS)):
        for name, (path, values) in table.items():
            try:
                answer = g.ask(SPAWN, f"{path} {bone} " + " ".join(f"{k}={v}" for k, v in values.items()))
                say(kind, name, answer)
                if not answer.startswith("spawned"):
                    continue
                for n in range(3):
                    time.sleep(.5)
                    g.still(f"fx_{kind}_{name}_{n}", 3840)
                say("   can be set:", g.ask(PARAMETERS)[:300])
            except (RuntimeError, AssertionError) as error:
                say("FAIL", name, str(error)[:200])
    g.ask(CLEAR)
