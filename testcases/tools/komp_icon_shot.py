"""A picture of one thing from its model in the running game: the thing alone, transparent around it, for an icon of the inventory. Question of Nikolai, 24 December 2026 17:09, bug 293.
[NOT-TESTED in the game]

  komp_icon_shot.py step <lock name> <run folder> <label> <model> [yaw,yaw,... [pitch [hour]]]   in the open hidden game of a seat that holds that lock, komp_sliders8.py open makes one.
                                                       <model> is a path below /Game, for instance Art/armor/ImperialPalace/SK_ImperialPalace_Cuirass_m
  komp_icon_shot.py list <lock name> <run folder> <file>       the same for many things in one go, a line of the file is: label model yaw,yaw,... pitch. About ten seconds a thing
  komp_icon_shot.py cut <run folder> <label> <yaw> <exposure> [turn [lower]]   without the game: colour and mask become <label>.png of 1024 and <label>_256.png
  komp_icon_shot.py beside <run folder> <label>,... <out.webp>      without the game: the cut icons beside two new ones of OblivionUI in the size of the inventory

The model stands sixty metres above the hero with five lamps of its own, a camera of the engine (SceneCapture2D) sees nothing but it. Each view is taken in three exposures, the
right one is chosen by the eye. The mask is a picture of its own, the scene colour of the engine carries the reversed opacity in its alpha. Everything is taken away afterwards.
"""
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]

SIDE, EXPOSURES = 2048, tuple(int(x) for x in os.environ.get("KOMP_ICON_EXPOSURES", "-8 -6 -4").split())
# The model comes into the world and asks for its fine textures. They need some seconds, so the pictures are a call of their own.
PLACE = """
 local pc=controller() local h=pc:K2_GetPawn():K2_GetActorLocation() local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics")
 local path="/Game/"..arg.."."..arg:match("[^/]+$")
 local mesh=StaticFindObject(path) if not valid(mesh) then LoadAsset(path) mesh=StaticFindObject(path) end
 if not valid(mesh) then return "no model "..path end
 if KompIcon and valid(KompIcon.actor) then KompIcon.actor:K2_DestroyActor() end
 local bones=mesh:GetClass():GetFName():ToString()=="SkeletalMesh"
 local xf={Rotation={X=0,Y=0,Z=0,W=1},Translation={X=h.X,Y=h.Y,Z=h.Z+6000},Scale3D={X=1,Y=1,Z=1}}
 local a=gs:BeginDeferredActorSpawnFromClass(pc,StaticFindObject(bones and "/Script/Engine.SkeletalMeshActor" or "/Script/Engine.StaticMeshActor"),xf,1,nil,1)
 local c=bones and a.SkeletalMeshComponent or a.StaticMeshComponent
 c:SetMobility(2)
 KompIcon={actor=a}
 if bones then c:SetSkinnedAssetAndUpdate(mesh,true) else c:SetStaticMesh(mesh) end
 a=gs:FinishSpawningActor(a,xf,1)
 a:SetActorEnableCollision(false)
 c=bones and a.SkeletalMeshComponent or a.StaticMeshComponent
 c:PrestreamTextures(60,true,0)
 local b=mesh:GetBounds() local o,e=b.Origin,b.BoxExtent
 KompIcon={actor=a,part=c,x=h.X+o.X,y=h.Y+o.Y,z=h.Z+6000+o.Z,r=math.sqrt(e.X^2+e.Y^2+e.Z^2)}
 return ("%s, half sizes %.1f %.1f %.1f, %d materials"):format(bones and "worn" or "lying",e.X,e.Y,e.Z,c:GetNumMaterials())
"""
# arg: folder, label, side, yaw, pitch, then the exposures. The camera stands at the angle yaw around the thing and looks at its middle.
SHOOT = """
 local w={} for x in arg:gmatch("%S+") do w[#w+1]=x end
 local folder,label,side,yaw,pitch=w[1],w[2],tonumber(w[3]),math.rad(w[4]),math.rad(w[5])
 local k=KompIcon if not k or not valid(k.actor) then return "nothing stands there" end
 local pc=controller() local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics") local lib=StaticFindObject("/Script/Engine.Default__KismetRenderingLibrary")
 local dx,dy=math.cos(yaw),math.sin(yaw) local rx,ry=dy,-dx     -- towards the camera, and to its right
 local fov=20 local far=k.r/math.sin(math.rad(fov/2))*1.02
 local made,targets={},{}
 local function spawn(class,x,y,z,prepare)
  local xf={Rotation={X=0,Y=0,Z=0,W=1},Translation={X=x,Y=y,Z=z},Scale3D={X=1,Y=1,Z=1}}
  local a=gs:BeginDeferredActorSpawnFromClass(pc,StaticFindObject(class),xf,1,nil,1)
  if prepare then prepare(a) end
  a=gs:FinishSpawningActor(a,xf,1) made[#made+1]=a return a
 end
 local ok,answer=pcall(function()
  -- towards the camera, to the right, up, how bright. In half sizes of the thing.
  for _,l in ipairs({{2.4,-2.0,2.2,1},{2.8,2.2,1.0,0.45},{3.2,0,-0.6,0.25},{-1.8,-1.8,2.4,0.8},{-1.8,1.8,2.4,0.8}}) do
   local d=k.r*3
   spawn("/Script/Engine.PointLight",k.x+(dx*l[1]+rx*l[2])*k.r,k.y+(dy*l[1]+ry*l[2])*k.r,k.z+l[3]*k.r,function(a)
    local c=a.LightComponent c:SetMobility(2) c:SetIntensityUnits(1) c:SetIntensity(8*l[4]*(d/100)^2) c:SetAttenuationRadius(k.r*20) c:SetSourceRadius(k.r*0.7) c:SetCastShadows(l[4]==1)
   end)
  end
  local eye={X=k.x+dx*math.cos(pitch)*far,Y=k.y+dy*math.cos(pitch)*far,Z=k.z+math.sin(pitch)*far}
  local camera=spawn("/Script/Engine.SceneCapture2D",eye.X,eye.Y,eye.Z,function(a) a.CaptureComponent2D.bCaptureEveryFrame=false a.CaptureComponent2D.bCaptureOnMovement=false end)
  camera:K2_TeleportTo(eye,{Pitch=-math.deg(pitch),Yaw=math.deg(yaw)+180,Roll=0})
  local pass=camera.CaptureComponent2D
  pass.FOVAngle=fov pass.PrimitiveRenderMode=2 pass:ShowOnlyComponent(k.part) pass.bAlwaysPersistRenderingState=true
  local s=pass.PostProcessSettings
  s.bOverride_AutoExposureMethod=true s.AutoExposureMethod=2 s.bOverride_AutoExposureApplyPhysicalCameraExposure=true s.AutoExposureApplyPhysicalCameraExposure=false
  s.bOverride_AutoExposureBias=true s.bOverride_BloomIntensity=true s.BloomIntensity=0 s.bOverride_VignetteIntensity=true s.VignetteIntensity=0
  s.bOverride_MotionBlurAmount=true s.MotionBlurAmount=0 s.bOverride_FilmGrainIntensity=true s.FilmGrainIntensity=0
  pass.PostProcessBlendWeight=1
  local function take(source,format,name)
   local rt=lib:CreateRenderTarget2D(pc,side,side,format,{R=0,G=0,B=0,A=1},false,false) targets[#targets+1]=rt
   pass.CaptureSource=source pass.TextureTarget=rt
   for _=1,3 do pass:CaptureScene() end      -- the history of the smoothing has to be this view
   lib:ExportRenderTarget(pc,rt,folder,name)
  end
  for i=6,#w do s.AutoExposureBias=tonumber(w[i]) take(2,3,label.."_"..w[4].."_e"..w[i]..".png") end
  take(0,2,label.."_"..w[4].."_mask.png")
  take(7,2,label.."_"..w[4].."_base.png")
  return "taken from "..math.floor(far).." units"
 end)
 for _,a in ipairs(made) do if valid(a) then a:K2_DestroyActor() end end
 for _,t in ipairs(targets) do if valid(t) then lib:ReleaseRenderTarget2D(t) end end
 return ok and answer or "failed: "..tostring(answer)
"""
CLEAR = "if KompIcon and valid(KompIcon.actor) then KompIcon.actor:K2_DestroyActor() end KompIcon=nil return 'cleared'"


def inside(folder, label, model, yaws="0,90,180,270", pitch="0", hour=""):
    """On the hidden desktop."""
    from komp_session import say
    from run import Run
    run = Run(Path(folder))
    out = Path(folder) / "icons"
    out.mkdir(exist_ok=True)
    try:
        if hour:
            run.con(f"set gamehour to {hour}")
        say("model", label, run.g.ask(PLACE, model))
        time.sleep(6)
        for yaw in yaws.split(","):
            say("view", yaw, run.g.ask(SHOOT, f"{out.as_posix()}/ {label} {SIDE} {yaw} {pitch} " + " ".join(map(str, EXPOSURES))))
            time.sleep(1)
    finally:
        say(run.g.ask(CLEAR))
    for p in sorted(out.glob(label + "_*")):
        say("SEE", p.name, p.stat().st_size)


def many(folder, rows):
    """On the hidden desktop: one start of this program for a whole list, a line is label, model, yaws, pitch. A model that is missing does not stop the others."""
    from komp_session import say
    from run import Run
    run = Run(Path(folder))
    out = Path(folder) / "icons"
    out.mkdir(exist_ok=True)
    run.con("set gamehour to 12", "fw 00038EF0")      # clouds: a clear sky paints every metal blue
    time.sleep(12)
    try:
        for label, model, yaws, pitch in (x.split() for x in Path(rows).read_text("utf8").splitlines() if x.strip()):
            answer = run.g.ask(PLACE, model)
            say("model", label, answer)
            if not answer.startswith(("worn", "lying")):
                continue
            time.sleep(5)
            for yaw in yaws.split(","):
                say("view", label, yaw, run.g.ask(SHOOT, f"{out.as_posix()}/ {label} {SIDE} {yaw} {pitch} " + " ".join(map(str, EXPOSURES))))
    finally:
        say(run.g.ask(CLEAR))


def contact(folder, label):
    """All views of a thing in one sheet: exposures, mask, base colour."""
    from PIL import Image, ImageDraw
    files = sorted((Path(folder) / "icons").glob(label + "_*_*.png"), key=lambda p: (int(p.stem.split("_")[-2]), p.stem))
    assert files, "no picture was taken"
    yaws = sorted({p.stem.split("_")[-2] for p in files}, key=int)
    kinds = [f"e{e}" for e in EXPOSURES] + ["mask", "base"]
    page = Image.new("RGB", (400 * len(kinds), 400 * len(yaws)), (90, 90, 90))
    for p in files:
        yaw, kind = p.stem.split("_")[-2:]
        image = Image.open(p)
        cell = image.convert("RGBA").getchannel("A").convert("RGB") if kind == "mask" else image.convert("RGB")
        cell = cell.resize((396, 396))
        ImageDraw.Draw(cell).text((8, 8), f"{yaw} {kind}", fill=(255, 210, 90))
        page.paste(cell, (400 * kinds.index(kind), 400 * yaws.index(yaw)))
    name = Path(folder) / "icons" / f"{label}_contact.webp"
    page.save(name, quality=90)
    print("SEE", name)


def cut(folder, label, yaw, exposure, turn="0", lower="1"):
    """The thing alone. The mask is hard at 2048 and becomes soft on the way down, the colour is weighted by it, so no black edge comes in.
    turn: degrees against the clock, a weapon lies aslant in the inventory. lower: the part of its height that is shown, from the top."""
    import numpy as np
    from PIL import Image
    base = Path(folder) / "icons"
    colour = np.asarray(Image.open(base / f"{label}_{yaw}_e{exposure}.png").convert("RGB"), dtype=np.float32) / 255
    alpha = Image.open(base / f"{label}_{yaw}_mask.png").convert("RGBA").getchannel("A")
    if float(turn):
        aslant = lambda image, fill: image.rotate(float(turn), Image.Resampling.BICUBIC, expand=True, fillcolor=fill)
        colour = np.asarray(aslant(Image.open(base / f"{label}_{yaw}_e{exposure}.png").convert("RGB"), (0, 0, 0)), dtype=np.float32) / 255
        alpha = aslant(alpha, 255)
    seen = 1 - np.asarray(alpha, dtype=np.float32) / 255
    assert 0.002 < float((seen > .5).mean()) < 0.98, "the mask shows nothing, or everything"
    rows, cols = np.where((seen > .5).any(1))[0], np.where((seen > .5).any(0))[0]
    top, bottom, left, right = rows[0], rows[-1] + 1, cols[0], cols[-1] + 1
    if float(lower) < 1:
        bottom = top + int((bottom - top) * float(lower))
        seen[bottom:] = 0
        cols = np.where((seen > .5).any(0))[0]
        left, right = cols[0], cols[-1] + 1
    side = int(max(bottom - top, right - left) * 1.08)
    y, x = (top + bottom - side) // 2, (left + right - side) // 2

    def window(plane):
        out = np.zeros((side, side), np.float32)
        a, b, c, d = max(y, 0), min(y + side, plane.shape[0]), max(x, 0), min(x + side, plane.shape[1])
        out[a - y:b - y, c - x:d - x] = plane[a:b, c:d]
        return out
    alpha = window(seen)
    for size, name in ((1024, label + ".png"), (256, label + "_256.png")):
        def small(plane):
            return np.asarray(Image.fromarray(plane).resize((size, size), Image.Resampling.BOX if side > size else Image.Resampling.BICUBIC), dtype=np.float32)
        a = small(alpha).clip(0, 1)
        planes = [(small(window(colour[..., n]) * alpha) / np.maximum(a, 1e-3)).clip(0, 1) for n in range(3)]
        Image.fromarray((np.dstack([*planes, a]) * 255 + .5).astype(np.uint8), "RGBA").save(base / name)
        print("SEE", base / name)


def beside(folder, labels, out):
    """In the size of the inventory, on the paper of the inventory, between two new icons of OblivionUI."""
    import runpy
    from PIL import Image
    step = runpy.run_path(str(KUMM / ".work/ft_lua_thread/tools/pack050/oblivion_ui.py"))
    new = step["assets"](os.environ.get("KOMP_ICONS_NEW", KUMM / ".work/icons293/oui/new"))

    def theirs(path):
        _, w, h, body = step["mips"](new["menus/icons/armor/" + path + ".uasset"].with_suffix(".uexp").read_bytes())[0]
        return step["image"](w, h, body).resize((256, 256))
    row = [theirs("legion/m/t_cuirass"), *(Image.open(Path(folder) / "icons" / f"{x}_256.png") for x in labels.split(",")), theirs("iron/m/t_cuirass")]
    page = Image.new("RGBA", (296 * len(row) + 40, 336), (214, 206, 196, 255))
    for i, picture in enumerate(row):
        page.alpha_composite(picture.convert("RGBA"), (40 + 296 * i, 40))
    page.convert("RGB").save(out, quality=95)
    print("SEE", out)


def list_of(who, folder, rows):
    import turn
    turn.WHO = who
    turn.mine()
    output = Path(folder) / f"icons_{Path(rows).stem}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), "--join", who, str(output), sys.executable, "-B", "-X", "utf8", __file__, "many",
                           folder, rows]).returncode
    print("\n".join(x[:200] for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (model|view|cleared) ?|Traceback|Error", x)), "\nexit", code, flush=True)


def step(who, folder, label, *rest):
    import turn
    turn.WHO = who
    turn.mine()
    output = Path(folder) / f"icon_{label}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), "--join", who, str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside",
                           folder, label, *rest]).returncode
    print("\n".join(x[:300] for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (SEE|model|view|cleared) ?|Traceback|Error", x)), "\nexit", code, flush=True)
    contact(folder, label)


if __name__ == "__main__":
    word, *rest = sys.argv[1:] or [""]
    steps = {"step": step, "list": list_of, "many": many, "inside": inside, "contact": contact, "cut": cut, "beside": beside}
    if word not in steps:
        raise SystemExit(__doc__)
    steps[word](*rest)
