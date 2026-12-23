"""Which model do the rays hit at one place of the water? Lists and switches single models of the running game. Plan 143.

    who_reflects.py <run folder> list <x,y of the 4K frame> [water height, default 0]   every plain model above or below that point
    who_reflects.py <run folder> hide|show <number>...       takes models of the last list out of the whole picture, puts them back
    who_reflects.py <run folder> norays <number>...          the same model stays on the screen, only the rays lose it
    who_reflects.py <run folder> shot <name> [x,y,w,h]       a crop of the 4K frame, <run>/who/<name>.webp

The list goes to <run>/who.tsv: number, seen on the screen, hidden in game, for rays, far field, class of the owner, mesh, details,
triangles, two-sided, bounds. Hidden models are listed too: a far copy that the screen does not draw may still stand in the ray
world, and the trial of 23 December 02:54 had touched the visible ones only. The numbers live until the next list or loading.
Use it with the simplified meshes (r.RayTracing.Nanite.Mode 0), in Mode 1 such changes hung the video driver twice.
"""
import math
from pathlib import Path
import sys
import time

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
from komp_live import Live  # noqa: E402

VIEW = """local m=controller().PlayerCameraManager local c,r=m:GetCameraLocation(),m:GetCameraRotation()
 return ("%.1f %.1f %.1f %.4f %.4f %.4f"):format(c.X,c.Y,c.Z,r.Yaw,r.Pitch,m:GetFOVAngle())"""
LIST = """local px,py=arg:match("(%S+) (%S+)") px,py=tonumber(px),tonumber(py)
 local file=assert(io.open("OUTPUT","w")) KompWho={} local all,far=0,0
 local function get(o,name) local ok,v=pcall(function() return o[name] end) if ok then return tostring(v) end return "?" end
 local function call(f) local ok,v=pcall(f) if ok then return v end return "?" end
 for _,c in ipairs(FindAllOf("StaticMeshComponent") or {}) do
  if valid(c) and valid(c.StaticMesh) and not c:GetClass():GetFName():ToString():find("Instanced") then
   all=all+1
   local m,p,s=c.StaticMesh,c:K2_GetComponentLocation(),c:K2_GetComponentScale() local b=m:GetBounds()
   local x,y,z=p.X+b.Origin.X*s.X,p.Y+b.Origin.Y*s.Y,p.Z+b.Origin.Z*s.Z
   local ex,ey,ez=b.BoxExtent.X*math.abs(s.X),b.BoxExtent.Y*math.abs(s.Y),b.BoxExtent.Z*math.abs(s.Z)
   if get(c,"bRayTracingFarField")=="true" then far=far+1 end
   if math.abs(px-x)<=ex and math.abs(py-y)<=ey then
    KompWho[#KompWho+1]=c local o=c:GetOwner() local mat=call(function() return c:GetMaterial(0) end)
    local row={#KompWho,tostring(c:IsVisible()),get(c,"bHiddenInGame"),get(c,"bVisibleInRayTracing"),get(c,"bRayTracingFarField"),
     valid(o) and o:GetClass():GetFName():ToString() or "-",valid(o) and o:GetFName():ToString() or "-",m:GetFName():ToString(),
     call(function() return m:GetNumLODs() end),call(function() return m:GetNumTriangles(0) end),
     type(mat)=="userdata" and valid(mat) and mat:GetFName():ToString() or "-",
     ("%.0f %.0f %.0f"):format(x,y,z),("%.0f %.0f %.0f"):format(ex,ey,ez)}
    for i,v in ipairs(row) do row[i]=tostring(v) end
    file:write(table.concat(row,"\\t"),"\\n")
   end
  end
 end
 file:close() return #KompWho.." of "..all.." plain models, far field "..far"""
SWITCH = """local mode,rest=arg:match("^(%S+) (.*)$") local n=0
 for i in rest:gmatch("%d+") do local c=KompWho[tonumber(i)]
  if valid(c) then
   if mode=="hide" then c:SetVisibility(false,false)
   elseif mode=="show" then c:SetVisibility(true,false)
   elseif mode=="norays1" then KompSeen=KompSeen or {} KompSeen[i]=c:IsVisible() c.bVisibleInRayTracing=false c.bRayTracingFarField=false c:SetVisibility(not KompSeen[i],false)
   elseif mode=="norays2" then c:SetVisibility(KompSeen[i],false) end
   n=n+1
  end
 end return mode.." "..n"""


def point(view, x, y, water):
    """The place of the water behind a pixel of the 3840 x 2160 frame, in units of Unreal."""
    cx, cy, cz, yaw, pitch, fov = view
    focal = 1920 / math.tan(math.radians(fov) / 2)
    right, up = (x - 1920) / focal, (1080 - y) / focal
    p, w = math.radians(pitch), math.radians(yaw)
    ahead, high = math.cos(p) - up * math.sin(p), math.sin(p) + up * math.cos(p)
    assert high < 0, "this pixel looks at the sky"
    k = (water - cz) / high
    return (cx + k * (ahead * math.cos(w) - right * math.sin(w)), cy + k * (ahead * math.sin(w) + right * math.cos(w)), k)


def main(folder, step, *more):
    g = Live(folder)
    if step == "list":
        view = [float(v) for v in g.lua(VIEW)[3:].split()]
        x, y = map(float, more[0].split(","))
        px, py, far = point(view, x, y, float(more[1]) if len(more) > 1 else 0)
        print(f"point {px:.0f} {py:.0f}, {far / 100:.0f} m from the camera")
        out = (g.run / "who.tsv").as_posix()
        answer = g.lua(LIST.replace("OUTPUT", out), f"{px:.1f} {py:.1f}")
        assert answer.startswith("OK"), answer
        print((g.run / "who.tsv").read_text("utf8", "replace"))
    elif step in ("hide", "show"):
        print(g.lua(SWITCH, step + " " + " ".join(more)))
    elif step == "norays":
        for half in ("norays1", "norays2"):
            print(g.lua(SWITCH, half + " " + " ".join(more)))
            time.sleep(.7)
    elif step == "shot":
        import subprocess as sp
        from komp_live import user
        g.focus()
        x, y, w, h = (more[1] if len(more) > 1 else "0,0,3840,2160").split(",")
        (g.run / "who").mkdir(exist_ok=True)
        sp.run(["ffmpeg", "-v", "error", "-y", "-filter_complex",
                f"gfxcapture=hwnd={user.GetForegroundWindow()}:capture_cursor=0:max_framerate=60,hwdownload,format=bgra,crop={w}:{h}:{x}:{y}",
                "-frames:v", "1", "-c:v", "libwebp", "-quality", "90", str(g.run / "who" / (more[0] + ".webp"))],
               check=True, creationflags=sp.CREATE_NO_WINDOW)
        print(g.run / "who" / (more[0] + ".webp"))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(*sys.argv[1:])
