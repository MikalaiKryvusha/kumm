"""A picture of one thing from its model in the running game: the thing alone, transparent around it, for an icon of the inventory. Question of Nikolai, 24 December 2026 17:09, bug 293.
[TESTED: 2026-12-24 · twelve things of armour in the bag · testcases/reports/2026-12-24_komp_further166.md, T15 · the word plan, several parts of a thing, materials and the scale NOT-TESTED in the game]

  komp_icon_shot.py plan <lock name> <run folder> <shots.json> [label,label,...]   every shot of a plan of komp_icon_list.py, in the open hidden game. One line a thing, about eight
                                                       seconds each. What is taken already is left out, so the same command goes on after a break. <run folder>/icons holds the pictures
  komp_icon_shot.py sex <lock name> <run folder>       which picture the inventory shows, the man's or the woman's: a coat and a dress of one record, before and after the hero changes sex
  komp_icon_shot.py bags <lock name> <run folder> <bags.json>      with the new archive installed: bag after bag of komp_icon_list.py bags, every row has to show the picture its record
                                                       names, his or hers, and a still of each page. The hero gives everything away, so nothing is saved afterwards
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
 -- arg: model[|material,...[|x y z pitch yaw roll scale]][;model...], paths below /Game, - keeps the material of the model itself. All parts of a thing share the skeleton, so
 -- they stand at one place. A thing of several stiff models has a place for each of them, as its blueprint says, PARTS reads it.
 local pc=controller() local h=pc:K2_GetPawn():K2_GetActorLocation() local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics")
 local function asset(short)
  local path="/Game/"..short.."."..short:match("[^/]+$") local o=StaticFindObject(path)
  if not valid(o) then LoadAsset(path) o=StaticFindObject(path) end
  return valid(o) and o or nil
 end
 if KompIcon then for _,a in ipairs(KompIcon.actors) do if valid(a) then a:K2_DestroyActor() end end end
 KompIcon={actors={},parts={}}
 local pieces,low,high={},{X=1e9,Y=1e9,Z=1e9},{X=-1e9,Y=-1e9,Z=-1e9}
 for piece in arg:gmatch("[^;]+") do
  local short,list,spot=piece:match("^([^|]+)|?([^|]*)|?(.*)$") local mesh=asset(short)
  local at={} for n in spot:gmatch("%S+") do at[#at+1]=tonumber(n) end
  if not mesh then return "no model "..short end
  local cloth={} for m in list:gmatch("[^,]+") do
   local over=m~="-" and asset(m) or false
   if m~="-" and not over then return "no material "..m end
   cloth[#cloth+1]=over
  end
  local b=mesh:GetBounds() local o,e=b.Origin,b.BoxExtent
  if #at==7 then                   -- turned any way it stays inside of the ball around its own origin
   local far=0 for _,n in ipairs({"X","Y","Z"}) do far=far+(math.abs(o[n])+e[n])^2 end far=math.sqrt(far)*at[7]
   local flat=at[4]==0 and at[5]==0 and at[6]==0
   for i,n in ipairs({"X","Y","Z"}) do
    low[n]=math.min(low[n],at[i]+(flat and (o[n]-e[n])*at[7] or -far)) high[n]=math.max(high[n],at[i]+(flat and (o[n]+e[n])*at[7] or far))
   end
  else
   for _,n in ipairs({"X","Y","Z"}) do low[n]=math.min(low[n],o[n]-e[n]) high[n]=math.max(high[n],o[n]+e[n]) end
  end
  pieces[#pieces+1]={mesh=mesh,cloth=cloth,at=#at==7 and at or nil}
 end
 local e={X=(high.X-low.X)/2,Y=(high.Y-low.Y)/2,Z=(high.Z-low.Z)/2} local r=math.sqrt(e.X^2+e.Y^2+e.Z^2)
 local s=math.max(1,40/r)         -- a ring is smaller than the nearest thing a camera sees
 local xf={Rotation={X=0,Y=0,Z=0,W=1},Translation={X=h.X,Y=h.Y,Z=h.Z+6000},Scale3D={X=s,Y=s,Z=s}}
 local bones,count
 for _,p in ipairs(pieces) do
  bones=p.mesh:GetClass():GetFName():ToString()=="SkeletalMesh"
  local a=gs:BeginDeferredActorSpawnFromClass(pc,StaticFindObject(bones and "/Script/Engine.SkeletalMeshActor" or "/Script/Engine.StaticMeshActor"),xf,1,nil,1)
  KompIcon.actors[#KompIcon.actors+1]=a
  local c=bones and a.SkeletalMeshComponent or a.StaticMeshComponent
  c:SetMobility(2)
  if bones then c:SetSkinnedAssetAndUpdate(p.mesh,true) else c:SetStaticMesh(p.mesh) end
  a=gs:FinishSpawningActor(a,xf,1) KompIcon.actors[#KompIcon.actors]=a
  a:SetActorEnableCollision(false)
  if p.at then
   local t=p.at a:SetActorScale3D({X=s*t[7],Y=s*t[7],Z=s*t[7]})
   a:K2_SetActorLocationAndRotation({X=h.X+t[1]*s,Y=h.Y+t[2]*s,Z=h.Z+6000+t[3]*s},{Pitch=t[4],Yaw=t[5],Roll=t[6]},false,{},true)
  end
  c=bones and a.SkeletalMeshComponent or a.StaticMeshComponent
  for i,over in ipairs(p.cloth) do if over and i<=c:GetNumMaterials() then c:SetMaterial(i-1,over) end end
  c:PrestreamTextures(60,true,0)
  KompIcon.parts[#KompIcon.parts+1]=c
  count=(count and count.."+" or "")..c:GetNumMaterials()
 end
 local k=KompIcon
 k.x,k.y,k.z,k.r,k.hz=h.X+(low.X+high.X)/2*s,h.Y+(low.Y+high.Y)/2*s,h.Z+6000+(low.Z+high.Z)/2*s,r*s,e.Z*s
 return ("%s, half sizes %.1f %.1f %.1f, scale %.1f, %s materials"):format(bones and "worn" or "lying",e.X,e.Y,e.Z,s,count)
"""
# arg: a blueprint below /Game. Its models with the place of each, in the shape PLACE takes. The nodes hang in each other, so the places add up. [NOT-TESTED]
PARTS = """
 local path="/Game/"..arg.."."..arg:match("[^/]+$").."_C" local c=StaticFindObject(path)
 if not valid(c) then LoadAsset("/Game/"..arg) c=StaticFindObject(path) end
 if not valid(c) then return "no blueprint "..arg end
 local out={} local maths=StaticFindObject("/Script/Engine.Default__KismetMathLibrary")
 local function walk(node,base)
  local t=node.ComponentTemplate local mine=base
  if valid(t) and t.RelativeLocation then
   local own=maths:MakeTransform(t.RelativeLocation,t.RelativeRotation,t.RelativeScale3D)
   mine=base and maths:ComposeTransforms(own,base) or own
   local ok,mesh=pcall(function() return t.StaticMesh end)
   if ok and mesh and valid(mesh) and t.bVisible then
    local l,r,s={},{},{} maths:BreakTransform(mine,l,r,s) l,r,s=l.Location or l,r.Rotation or r,s.Scale or s
    out[#out+1]=("%s||%.3f %.3f %.3f %.2f %.2f %.2f %.4f"):format(mesh:GetFullName():match("/Game/(.-)%."),l.X,l.Y,l.Z,r.Pitch,r.Yaw,r.Roll,s.X)
   end
  end
  node.ChildNodes:ForEach(function(_,e) local n=e:get() if valid(n) then walk(n,mine) end end)
 end
 c.SimpleConstructionScript.RootNodes:ForEach(function(_,e) local n=e:get() if valid(n) then walk(n,nil) end end)
 return #out==0 and "no models" or table.concat(out,";")
"""
# arg: folder, label, side, yaw, pitch, zoom, then the exposures. The camera stands at the angle yaw around the thing and looks at its middle, with a zoom above 1 at its lower end.
SHOOT = """
 local studio=arg:match("^studio ")~=nil
 if studio then arg=arg:sub(8) end
 local w={} for x in arg:gmatch("%S+") do w[#w+1]=x end
 local folder,label,side,yaw,pitch=w[1],w[2],tonumber(w[3]),math.rad(w[4]),math.rad(w[5]) local zoom=tonumber(w[6])
 local k=KompIcon if not k or not valid(k.parts[1]) then return "nothing stands there" end
 local pc=controller() local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics") local lib=StaticFindObject("/Script/Engine.Default__KismetRenderingLibrary")
 local dx,dy=math.cos(yaw),math.sin(yaw) local rx,ry=dy,-dx     -- towards the camera, and to its right
 local fov=20 local r=k.r/zoom local z=zoom>1 and k.z-k.hz+r*0.9 or k.z local far=r/math.sin(math.rad(fov/2))*1.02
 local made,targets={},{}
 local function spawn(class,x,y,z,prepare)
  local xf={Rotation={X=0,Y=0,Z=0,W=1},Translation={X=x,Y=y,Z=z},Scale3D={X=1,Y=1,Z=1}}
  local a=gs:BeginDeferredActorSpawnFromClass(pc,StaticFindObject(class),xf,1,nil,1)
  if prepare then prepare(a) end
  a=gs:FinishSpawningActor(a,xf,1) made[#made+1]=a return a
 end
 local ok,answer=pcall(function()
  -- towards the camera, to the right, up, how bright. In half sizes of the thing.
  local lamps={{2.4,-2.0,2.2,1},{2.8,2.2,1.0,0.45},{3.2,0,-0.6,0.25},{-1.8,-1.8,2.4,0.8},{-1.8,1.8,2.4,0.8}}
  -- The camera's elevation rotates the forward and up axes about screen right.
  -- Keep the key and rim off axis to show a bevel without flooding the flat face.
  if studio then lamps={{2.6,-2.4,2.8,1},{3.4,2.4,-0.5,0.33},{3.2,0,0,0.12},{-1.6,2.5,2.3,0.68},{-1.4,-2.5,-1.2,0.32}} end
  for _,l in ipairs(lamps) do
   local d=r*3
   if studio then
    local cs,sn=math.cos(pitch),math.sin(pitch)
    l[1],l[3]=l[1]*cs-l[3]*sn,l[1]*sn+l[3]*cs
   end
   spawn("/Script/Engine.PointLight",k.x+(dx*l[1]+rx*l[2])*r,k.y+(dy*l[1]+ry*l[2])*r,z+l[3]*r,function(a)
    local c=a.LightComponent c:SetMobility(2) c:SetIntensityUnits(1) c:SetIntensity(8*l[4]*(d/100)^2) c:SetAttenuationRadius(r*20) c:SetSourceRadius(r*0.7) c:SetCastShadows(l[4]==1)
   end)
  end
  local eye={X=k.x+dx*math.cos(pitch)*far,Y=k.y+dy*math.cos(pitch)*far,Z=z+math.sin(pitch)*far}
  local camera=spawn("/Script/Engine.SceneCapture2D",eye.X,eye.Y,eye.Z,function(a) a.CaptureComponent2D.bCaptureEveryFrame=false a.CaptureComponent2D.bCaptureOnMovement=false end)
  camera:K2_TeleportTo(eye,{Pitch=-math.deg(pitch),Yaw=math.deg(yaw)+180,Roll=0})
  local pass=camera.CaptureComponent2D
  pass.FOVAngle=fov pass.PrimitiveRenderMode=2 for _,c in ipairs(k.parts) do pass:ShowOnlyComponent(c) end pass.bAlwaysPersistRenderingState=true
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
  for i=7,#w do s.AutoExposureBias=tonumber(w[i]) take(2,3,label.."_"..w[4].."_e"..w[i]..".png") end
  take(0,2,label.."_"..w[4].."_mask.png")
  take(7,2,label.."_"..w[4].."_base.png")
  return "taken from "..math.floor(far).." units"
 end)
 for _,a in ipairs(made) do if valid(a) then a:K2_DestroyActor() end end
 for _,t in ipairs(targets) do if valid(t) then lib:ReleaseRenderTarget2D(t) end end
 return ok and answer or "failed: "..tostring(answer)
"""
CLEAR = "if KompIcon then for _,a in ipairs(KompIcon.actors) do if valid(a) then a:K2_DestroyActor() end end end KompIcon=nil return 'cleared'"
# The pictures the inventory shows, one line a thing.
SHOWN = """
 local out={} for _,e in ipairs(inventory():GetInventory()) do local r=e:get() out[#out+1]=r.Name:ToString().."|"..(valid(r.Icon) and r.Icon:GetFullName():match("Icons/(.-)%.") or "no picture") end
 return table.concat(out,"\\n")
"""
# One record, two clothes: a coat for him and a dress for her, trousers and a skirt, two pairs of shoes. 229B1 and 1C888 have two pictures each, 71019 one.
TWO = ("229B0", "229B1", "1C888", "71019")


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
            say("view", yaw, run.g.ask(SHOOT, f"{out.as_posix()}/ {label} {SIDE} {yaw} {pitch} 1 " + " ".join(map(str, EXPOSURES))))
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
                say("view", label, yaw, run.g.ask(SHOOT, f"{out.as_posix()}/ {label} {SIDE} {yaw} {pitch} 1 " + " ".join(map(str, EXPOSURES))))
    finally:
        say(run.g.ask(CLEAR))


def planned(folder, plan, only=""):
    """On the hidden desktop: the shots of a plan."""
    import json
    from komp_session import say
    from run import Run
    out = Path(folder) / "icons"
    out.mkdir(exist_ok=True)
    rows = json.loads(Path(plan).read_text("utf8"))
    rows = [x for x in rows if not only or x["label"] in only.split(",")]
    whole = lambda x, yaw: all((out / f"{x['label']}_{yaw}_{end}.png").exists() for end in [f"e{e}" for e in EXPOSURES] + ["mask"])
    left = [x for x in rows if not all(whole(x, yaw) for yaw, _ in x["views"])]
    say("shots", len(rows), "left", len(left))
    if not left:
        return
    run, bad, started = Run(Path(folder)), [], time.time()
    run.con("set gamehour to 12", "fw 00038EF0")      # clouds: a clear sky paints every metal blue
    time.sleep(12)
    try:
        for n, x in enumerate(left, 1):
            short = lambda path: path[len("/Game/"):] if path else "-"
            answer = run.g.ask(PLACE, ";".join(short(model) + "|" + ",".join(short(m) for m in over) for model, over in x["parts"]))
            say("model", f"{n}/{len(left)}", x["label"], answer)
            if not answer.startswith(("worn", "lying")):
                bad.append(x["label"])
                continue
            time.sleep(4)               # its fine textures come
            for yaw, pitch in x["views"]:
                seen = run.g.ask(SHOOT, f"{out.as_posix()}/ {x['label']} {SIDE} {yaw} {pitch} {x['zoom']} " + " ".join(map(str, EXPOSURES)))
                if not seen.startswith("taken") or not whole(x, yaw):
                    say("view", x["label"], yaw, seen, "NOT TAKEN")
                    bad.append(x["label"])
    finally:
        say(run.g.ask(CLEAR))
        say("model done", len(left) - len(set(bad)), "of", len(left), f"in {time.time() - started:.0f} s, not taken:", sorted(set(bad)) or "none")


def sexes(folder):
    """On the hidden desktop: his picture or hers. The hero gets four clothes and changes sex twice, at the end he is as he was."""
    from komp_session import say
    from run import Run
    run = Run(Path(folder))
    run.con(*(f"player.additem {x} 1" for x in TWO))
    time.sleep(2)
    for when in ("as he is", "after a change", "changed back"):
        run.open("Inventory")       # the page counts the bag and loads the pictures when it opens
        time.sleep(1)
        rows = [x for x in run.g.ask(SHOWN).splitlines() if "clothes/" in x.lower() or "no picture" in x]
        run.close()
        say("view", when, "·", " · ".join(sorted(rows)))
        if when != "changed back":
            run.con("player.sexchange")
            time.sleep(4)
    run.con(*(f"player.removeitem {x} 1" for x in TWO))


def bagged(folder, file):
    """On the hidden desktop: which picture does every row of the page show?"""
    import json
    from komp_session import say
    from komp_trials import NEXT_TAB
    from run import Run
    run, red = Run(Path(folder)), 0
    for n, bag in enumerate(json.loads(Path(file).read_text("utf8"))):
        run.con("player.removeallitems")
        time.sleep(1)
        run.con(*(f"player.additem {form} 1" for form in bag["things"]))
        time.sleep(1)
        run.open("Inventory")
        if n == 0:                  # the page opens with the weapons, clothes are one tab further, and it keeps the tab of the last visit
            run.g.ask(NEXT_TAB)
        time.sleep(2)
        shown = {x.rsplit("|", 1)[1].lower().split("dynamic_icons/")[-1] for x in run.g.ask(SHOWN).splitlines() if "|" in x}
        run.g.still(f"bag_{bag['label']}", 3840)
        run.close()
        want = {sex: {x[sex].replace(".uasset", "") for x in bag["things"].values()} for sex in ("his", "hers")}
        sex = next((s for s in want if want[s] <= shown), None)
        red += not sex
        say("view", bag["label"], len(bag["things"]), "things,", f"all as named, {sex}" if sex else f"NOT SHOWN {sorted(min((want[s] - shown for s in want), key=len))}, shown {sorted(shown)[:14]}")
    say("model bags done,", "all right" if not red else f"{red} RED")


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


def alone(folder, label, yaw, exposure, turn=0.0, lower=1.0, hang=False, pair=False):
    """The thing alone: (picture(size), what is wrong with it). The mask is hard at 2048 and becomes soft on the way down, the colour is weighted by it, so no black edge comes in.
    turn: degrees against the clock, a weapon lies aslant in the inventory. lower: the part of its height that is shown, from the top. hang: it hangs from the upper edge, a chain."""
    import numpy as np
    from PIL import Image
    base = Path(folder) / "icons"
    lit = Image.open(base / f"{label}_{yaw}_e{exposure}.png").convert("RGB")
    alpha = Image.open(base / f"{label}_{yaw}_mask.png").convert("RGBA").getchannel("A")
    if turn:
        aslant = lambda image, fill: image.rotate(turn, Image.Resampling.BICUBIC, expand=True, fillcolor=fill)
        lit, alpha = aslant(lit, (0, 0, 0)), aslant(alpha, 255)
    colour, seen = np.asarray(lit, dtype=np.float32) / 255, 1 - np.asarray(alpha, dtype=np.float32) / 255
    solid = seen > .5
    assert 0.002 < float(solid.mean()) < 0.98, f"{label}: the mask shows nothing, or everything"
    wrong = [side for side, line in (("left", solid[:, 0]), ("right", solid[:, -1]), ("below", solid[-1]), ("above", solid[0])) if line.any() and not (hang and side == "above")]
    wrong = ["cut off " + " ".join(wrong)] if wrong else []
    rows, cols = np.where(solid.any(1))[0], np.where(solid.any(0))[0]
    top, bottom, left, right = rows[0], rows[-1] + 1, cols[0], cols[-1] + 1
    if pair:
        # Worn gloves can stand a whole body's width apart. Remove only transparent
        # columns between the hands, keeping a narrow gutter and both edge fringes.
        used = np.flatnonzero((seen > 0).any(0))
        if len(used) > 1:
            i = np.diff(used).argmax()
            gap = int(used[i + 1] - used[i] - 1)
            middle = (used[i] + used[i + 1]) // 2
            if gap > 4 and left + .18 * (right - left) < middle < right - .18 * (right - left):
                # The cuffs are on different arms of a posed skeleton. Keep each
                # orientation, but give both the same visual centre in the cell.
                for span in (slice(0, middle), slice(middle, None)):
                    band = np.flatnonzero(solid[:, span].any(1))
                    if len(band):
                        dy = (top + bottom - 1 - band[0] - band[-1]) // 2
                        for plane in (seen, colour):
                            plane[:, span] = np.roll(plane[:, span], dy, axis=0)
                rows = np.flatnonzero((seen > .5).any(1))
                top, bottom = rows[0], rows[-1] + 1
                gutter = min(gap, max(4, round((bottom - top) * .09)))
                skip = slice(used[i] + 1, used[i + 1] - gutter)
                seen = np.delete(seen, skip, axis=1)
                colour = np.delete(colour, skip, axis=1)
                right -= gap - gutter
    if lower < 1:
        bottom = top + int((bottom - top) * lower)
        seen[bottom:] = 0
        cols = np.where((seen > .5).any(0))[0]
        left, right = cols[0], cols[-1] + 1
    side = int(max(bottom - top, right - left) * (1.04 if hang else 1.08))
    y, x = top if hang else (top + bottom - side) // 2, (left + right - side) // 2

    def window(plane):
        out = np.zeros((side, side), np.float32)
        a, b, c, d = max(y, 0), min(y + side, plane.shape[0]), max(x, 0), min(x + side, plane.shape[1])
        out[a - y:b - y, c - x:d - x] = plane[a:b, c:d]
        return out
    alpha = window(seen)
    light = float((window(colour.mean(2)) * alpha).sum() / alpha.sum())

    def picture(size):
        def small(plane):
            return np.asarray(Image.fromarray(plane).resize((size, size), Image.Resampling.BOX if side > size else Image.Resampling.BICUBIC), dtype=np.float32)
        a = small(alpha).clip(0, 1)
        planes = [(small(window(colour[..., n]) * alpha) / np.maximum(a, 1e-3)).clip(0, 1) for n in range(3)]
        return Image.fromarray((np.dstack([*planes, a]) * 255 + .5).astype(np.uint8), "RGBA")
    return picture, wrong, light


def cut(folder, label, yaw, exposure, turn="0", lower="1"):
    picture = alone(folder, label, yaw, exposure, float(turn), float(lower))[0]
    for size, name in ((1024, label + ".png"), (256, label + "_256.png")):
        picture(size).save(Path(folder) / "icons" / name)
        print("SEE", Path(folder) / "icons" / name)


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


def joined(who, folder, name, *words):
    """Runs a word of this program on the hidden desktop of the open game and prints its lines."""
    import turn
    turn.WHO = who
    turn.mine()
    output = Path(folder) / f"icons_{name}.out"
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), "--join", who, str(output), sys.executable, "-B", "-X", "utf8", __file__, *words]).returncode
    print("\n".join(x[:300] for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (shots|model|view|cleared) ?|Traceback|Error", x)), "\nexit", code, flush=True)


def list_of(who, folder, rows):
    joined(who, folder, Path(rows).stem, "many", folder, rows)


def plan_of(who, folder, plan, only=""):
    joined(who, folder, Path(plan).stem, "planned", folder, str(Path(plan).resolve()), only)


def bags_of(who, folder, file):
    joined(who, folder, "bags", "bagged", folder, str(Path(file).resolve()))


def sex_of(who, folder):
    joined(who, folder, "sex", "sexes", folder)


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
    steps = {"step": step, "list": list_of, "many": many, "plan": plan_of, "planned": planned, "sex": sex_of, "sexes": sexes, "bags": bags_of, "bagged": bagged, "inside": inside, "contact": contact, "cut": cut, "beside": beside}
    if word not in steps:
        raise SystemExit(__doc__)
    steps[word](*rest)
