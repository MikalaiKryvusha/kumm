"""The Lua of komp_icon_shot.py without the game: a stand-in for the few calls of the engine it makes, run by lua.exe. Hygiene, no picture is made. test_komp_icon_shot.py"""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import komp_icon_shot as shot  # noqa: E402

ENGINE = r"""
local world,exported,captured={},{},{}
function valid(o) return type(o)=="table" and not o.dead end
local function object(kind,extra)
 local o=extra or {} o.kind=kind o.dead=false
 return setmetatable(o,{__index=function(t,k) return function(...) return nil end end})
end
local meshes={
 ["Art/Clothes/Ring/SM_gold_Ring"]={kind="StaticMesh",slots=1,o={X=0,Y=0,Z=0.7},e={X=1.2,Y=0.7,Z=0.7}},
 ["Art/Clothes/Robe/SK_Robe"]={kind="SkeletalMesh",slots=3,o={X=0,Y=0,Z=80},e={X=60,Y=20,Z=70}},
 ["Art/Clothes/Robe/SK_Cowl"]={kind="SkeletalMesh",slots=1,o={X=0,Y=0,Z=160},e={X=20,Y=20,Z=20}},
}
local loaded={}
function LoadAsset(path) loaded[path]=true end
local gs,lib
function StaticFindObject(path)
 if path:find("GameplayStatics") then return gs elseif path:find("KismetRenderingLibrary") then return lib
 elseif path:sub(1,8)=="/Script/" then return object(path) end
 local short=path:match("^/Game/([^.]+)") if not loaded[path] or short:find("Missing") then return nil end
 local m=meshes[short]
 if not m then return object("Material",{name=short}) end
 return object(m.kind,{slots=m.slots,GetClass=function() return {GetFName=function() return {ToString=function() return m.kind end} end} end,GetBounds=function() return {Origin=m.o,BoxExtent=m.e} end})
end
function controller() return {K2_GetPawn=function() return {K2_GetActorLocation=function() return {X=100,Y=200,Z=300} end} end} end
gs=object("gs",{
 BeginDeferredActorSpawnFromClass=function(_,_,class,xf)
  local a=object(class.kind,{xf=xf}) world[#world+1]=a
  local c=object("component",{over={},shown={}}) c.SetSkinnedAssetAndUpdate=function(_,m) c.mesh=m end c.SetStaticMesh=function(_,m) c.mesh=m end
  c.GetNumMaterials=function() return c.mesh.slots end c.SetMaterial=function(_,i,m) c.over[i]=m.name end c.ShowOnlyComponent=function(_,p) c.shown[#c.shown+1]=p end
  c.CaptureScene=function() captured[#captured+1]=c.CaptureSource end c.PostProcessSettings={}
  a.SkeletalMeshComponent,a.StaticMeshComponent,a.LightComponent,a.CaptureComponent2D=c,c,c,c
  a.K2_DestroyActor=function() a.dead=true end a.K2_TeleportTo=function(_,at,turn) a.at,a.turn=at,turn end
  return a
 end,
 FinishSpawningActor=function(_,a) return a end})
lib=object("lib",{CreateRenderTarget2D=function() return object("target") end,ExportRenderTarget=function(_,_,_,folder,name) exported[#exported+1]=name end})
local function ask(code,text) return assert(load("local arg=... "..code))(text) end
local function alive(kind) local n=0 for _,a in ipairs(world) do if not a.dead and (not kind or a.kind:find(kind)) then n=n+1 end end return n end
"""


def lua(body):
    text = "\n".join((ENGINE, f"local PLACE=[====[{shot.PLACE}]====]", f"local SHOOT=[====[{shot.SHOOT}]====]", f"local CLEAR=[====[{shot.CLEAR}]====]", body))
    with tempfile.TemporaryDirectory() as t:
        file = Path(t) / "case.lua"
        file.write_text(text, "utf8")
        done = subprocess.run(["lua", str(file)], capture_output=True, text=True, encoding="utf8")
    if done.returncode:
        raise AssertionError(done.stderr[-600:])
    return done.stdout.strip().splitlines()


ROBE = "Art/Clothes/Robe/SK_Robe|Art/A,-,Art/B;Art/Clothes/Robe/SK_Cowl|Art/C,Art/D"


class Shot(unittest.TestCase):
    def test_a_robe_of_two_parts_wears_its_materials(self):
        out = lua(f'print(ask(PLACE,"{ROBE}")) local a,b=KompIcon.parts[1],KompIcon.parts[2] print(a.over[0],a.over[1],a.over[2],b.over[0],b.over[1]) print(alive(),KompIcon.z,KompIcon.hz)')
        self.assertEqual(out[0], "worn, half sizes 60.0 20.0 85.0, scale 1.0, 3+1 materials")
        self.assertEqual(out[1].split(), ["Art/A", "nil", "Art/B", "Art/C", "nil"])        # the cowl has one place, a second material is left out
        self.assertEqual(out[2].split(), ["2", "6395.0", "85.0"])                           # both boxes together: 10 to 180 above the ground

    def test_a_ring_is_made_large_enough_for_the_camera(self):
        out = lua('print(ask(PLACE,"Art/Clothes/Ring/SM_gold_Ring|")) print(KompIcon.r) ask(SHOOT,"f/ ring 2048 90 25 1 -5") for _,a in ipairs(world) do if a.kind:find("Capture") then print(a.at.Y>6 and "in front") end end')
        self.assertTrue(out[0].startswith("lying, half sizes 1.2 0.7 0.7, scale 25."), out[0])
        self.assertAlmostEqual(float(out[1]), 40, places=3)
        self.assertEqual(out[2], "in front")

    def test_the_camera_sees_all_parts_and_takes_everything_away(self):
        out = lua(f'ask(PLACE,"{ROBE}") print(ask(SHOOT,"f/ robe 2048 90 0 1 -6 -5")) print(table.concat(exported," ")) '
                  'for _,a in ipairs(world) do if a.kind:find("Capture") then print(#a.CaptureComponent2D.shown) end end print(alive()) ask(CLEAR) print(alive(),tostring(KompIcon))')
        self.assertTrue(out[0].startswith("taken from "), out[0])
        self.assertEqual(out[1].split(), ["robe_90_e-6.png", "robe_90_e-5.png", "robe_90_mask.png", "robe_90_base.png"])
        self.assertEqual(out[2:], ["2", "2", "0\tnil"])

    def test_a_zoom_looks_at_the_lower_end_from_nearer(self):
        out = lua(f'local function far(zoom) ask(PLACE,"{ROBE}") ask(SHOOT,"f/ x 2048 90 0 "..zoom.." -5") local at for _,a in ipairs(world) do if a.kind:find("Capture") then at=a.at end end return at end '
                  'local a,b=far(1),far(2.5) print((a.Y-200)/(b.Y-200),a.Z,b.Z<a.Z and b.Z>6310)')
        near, middle, low = out[0].split()
        self.assertAlmostEqual(float(near), 2.5, places=3)
        self.assertEqual((float(middle), low), (6395.0, "true"))

    def test_what_is_missing_is_named_and_leaves_nothing(self):
        out = lua('print(ask(PLACE,"Art/Missing|")) print(ask(PLACE,"Art/Clothes/Robe/SK_Robe|Art/Missing")) print(alive()) print(ask(SHOOT,"f/ x 2048 90 0 1 -5"))')
        self.assertEqual(out, ["no model Art/Missing", "no material Art/Missing", "0", "nothing stands there"])

    def test_the_next_thing_takes_the_place_of_the_last(self):
        self.assertEqual(lua(f'ask(PLACE,"{ROBE}") ask(PLACE,"Art/Clothes/Ring/SM_gold_Ring") print(alive())'), ["1"])


if __name__ == "__main__":
    unittest.main()
