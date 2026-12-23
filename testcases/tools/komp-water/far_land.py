"""Do the far copies of the land make the water brown under rays? Hides them from the rays only, on the running game. Plan 143.

    far_land.py <run folder> <picture name> [Lua pattern of the mesh name, default ^StaticMesh_%d+$, the land]

The far land is a StaticMeshComponent of a WorldPartitionHLOD actor with a mesh called StaticMesh_<number>. The flag is read
when the model enters the scene, so each one is taken out of the scene and put back. Buildings keep their flag. Only in the
mode of the simplified meshes (r.RayTracing.Nanite.Mode 0): in Mode 1 such changes hung the video driver twice.
"""
from pathlib import Path
import sys
import time

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
from rays import Water  # noqa: E402

STEP = """local ok,x=pcall(function()
 KompFar=KompFar or {} local n=0
 if arg=="find" then
  KompFar={}
  for _,c in ipairs(FindAllOf("StaticMeshComponent") or {}) do
   if valid(c) and valid(c.StaticMesh) then
    local o=c:GetOwner()
    if valid(o) and o:GetClass():GetFName():ToString()=="WorldPartitionHLOD" and c.StaticMesh:GetFName():ToString():match("PATTERN") and c:IsVisible() then KompFar[#KompFar+1]=c end
   end
  end
  return #KompFar.." far lands"
 end
 for _,c in ipairs(KompFar) do
  if valid(c) then
   if arg=="out" then c.bVisibleInRayTracing=false c:SetVisibility(false,false) else c:SetVisibility(true,false) end
   n=n+1
  end
 end
 return arg.." "..n end) return tostring(x)"""


def main(folder, name, pattern="^StaticMesh_%d+$"):
    w = Water(folder)
    w.use("base")
    assert w.have["r.RayTracing.Nanite.Mode"] == 0, "never in Mode 1"
    for step in ("find", "out", "in"):
        w.lua(STEP.replace("PATTERN", pattern), step)
        time.sleep(.7)
    time.sleep(6)
    w.values()
    w.picture(name)


if __name__ == "__main__":
    main(*sys.argv[1:])
