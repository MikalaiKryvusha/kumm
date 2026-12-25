"""Which way up is a shield? The arm of the hero decides, not the emblem. Order of Nikolai, 25 December 2026 20:21, plans/komp050_icons.md. [TESTED: 2026-12-25 · run sh1, 37 models read, two records whose arm wears another model · testcases/reports/2026-12-25_komp050_shoot2.md]

  komp_shields.py list                      every shield of Full with one form for each of its models, .work/shields/shields.json. Without the game
  komp_shields.py look <run> [model,...]    in the open game of `komp_rings.py open <run>`: each shield on the arm, raised to a block, its axes read, two stills.
                                            What has been read already is left out, so the same command goes on after a break. <run>/shields.json holds the numbers
  komp_shields.py table <run>               the numbers as a table: the turn a picture needs so that its top is the top on the arm. Without the game

A picture of a shield is taken from +Y of the model: to the right on the picture is +X, up is +Z. The turn is in degrees against the clock.
"""
import json
import math
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
WORK, WHO = KUMM / ".work/shields", "kumm-rings"
CATALOG, LIST = KUMM / ".work/ki050/catalog.json", WORK / "shields.json"
SWORD = "000229BA"

# arg: on or off. The key of the block is held as long as it is on.
BLOCK = """
 KompBlock=arg=="on"
 if not KompBlock then return "down" end
 local input=FindFirstOf("EnhancedInputLocalPlayerSubsystem")
 local ia=StaticFindObject("/Game/Dev/Input/GamePlay/InputActions/Combat/IA_Game_Combat_Block.IA_Game_Combat_Block")
 if not valid(input) or not valid(ia) then return "no input" end
 local function frame()
  if not KompBlock or not valid(input) then return end
  input:InjectInputVectorForAction(ia,{X=1,Y=0,Z=0},{},{})
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 frame() return "up"
"""
# Every model of a shield on the hero: whose mesh, socket, model, how much each axis of the model points to the sky and how much to the front of the hero.
AXES = """
 local hero=controller():K2_GetPawn() local out,front={},hero:GetActorForwardVector()
 local function look(name,c,depth)
  if depth>4 then return end
  c.AttachChildren:ForEach(function(_,e)
   local k=e:get()
   if valid(k) then
    if k:GetClass():GetFName():ToString():find("StaticMeshComponent") and valid(k.StaticMesh) then
     local path=k.StaticMesh:GetFullName():match("/Game/(.-)%.") or "?"
     if path:lower():find("shield") then
      local x,y,z=k:GetForwardVector(),k:GetRightVector(),k:GetUpVector() local p=k:K2_GetComponentLocation()
      local r=k.RelativeRotation
      out[#out+1]=("%s|%s|%s|%.4f %.4f %.4f|%.4f|%.1f %.1f %.1f|%.1f %.1f %.1f|%s"):format(name,k:GetAttachSocketName():ToString(),path,x.Z,y.Z,z.Z,
        y.X*front.X+y.Y*front.Y,p.X,p.Y,p.Z,r.Pitch,r.Yaw,r.Roll,k:IsVisible() and "seen" or "hidden")
     end
    end
    look(name,k,depth+1)
   end
  end)
 end
 look("body",hero.Mesh,0)
 if valid(hero.FirstPersonSkeletalMeshComponent) then look("eyes",hero.FirstPersonSkeletalMeshComponent,0) end
 return #out==0 and "no shield" or table.concat(out,"\\n")
"""
# arg: far, side in degrees, up. A camera before the hero that looks at the shield on his arm.
FRONT = """
 local far,side,up=arg:match("(%S+) (%S+) (%S+)") far,side,up=tonumber(far),math.rad(tonumber(side)),tonumber(up)
 local pc=controller() local hero=pc:K2_GetPawn() local f=hero:GetActorForwardVector() local spot
 local function look(c,depth)
  if depth>4 or spot then return end
  c.AttachChildren:ForEach(function(_,e) local k=e:get()
   if valid(k) and not spot then
    if k:GetClass():GetFName():ToString():find("StaticMeshComponent") and valid(k.StaticMesh) and k.StaticMesh:GetFullName():lower():find("shield") then spot=k:K2_GetComponentLocation() end
    look(k,depth+1)
   end end)
 end
 look(hero.Mesh,0)
 if not spot then return "no shield" end
 local dx,dy=f.X*math.cos(side)-f.Y*math.sin(side),f.X*math.sin(side)+f.Y*math.cos(side)
 local to={X=spot.X,Y=spot.Y,Z=spot.Z} local from={X=spot.X+dx*far,Y=spot.Y+dy*far,Z=spot.Z+up}
 local math_=StaticFindObject("/Script/Engine.Default__KismetMathLibrary") local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics")
 if not (KompHandCamera and valid(KompHandCamera)) then
  local place={Rotation={X=0,Y=0,Z=0,W=1},Translation=from,Scale3D={X=1,Y=1,Z=1}}
  KompHandCamera=gs:BeginDeferredActorSpawnFromClass(pc,StaticFindObject("/Script/Engine.CameraActor"),place,1,nil,1)
  gs:FinishSpawningActor(KompHandCamera,place,1)
 end
 KompHandCamera:K2_SetActorLocationAndRotation(from,math_:FindLookAtRotation(from,to),false,{},true)
 local c=KompHandCamera.CameraComponent c:SetFieldOfView(40) c.bConstrainAspectRatio=false
 c.PostProcessSettings.bOverride_DepthOfFieldFstop=true c.PostProcessSettings.DepthOfFieldFstop=32
 pc:SetViewTargetWithBlend(KompHandCamera,0,0,0,false)
 return ("camera %.0f %.0f %.0f"):format(from.X,from.Y,from.Z)
"""


def listed():
    """One form for each model of each picture. The first two digits of a form are the place of its plugin in the load order."""
    data = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
    order = [x.strip().lower() for x in (data / "Plugins.txt").read_text("utf-8-sig").splitlines() if x.strip() and x[0] != "#"]
    rows = []
    for path, about in json.loads(CATALOG.read_text("utf8")).items():
        seen = set()
        for r in about["records"]:
            model = r["models"][0] if r["models"] else ""
            if r["kind"] != "armor" or "shield" not in model.lower() or model in seen or r["owner"].lower() not in order:
                continue
            seen.add(model)
            rows.append({"icon": path, "model": model, "form": f"{order.index(r['owner'].lower()):02X}{r['form'][-6:]}", "edid": r["edid"]})
    WORK.mkdir(parents=True, exist_ok=True)
    LIST.write_text(json.dumps(rows, indent=1), "utf8")
    print(len(rows), "shields of", len({r["icon"] for r in rows}), "pictures and", len({r["model"] for r in rows}), "models")


def look(folder, only=""):
    """On the hidden desktop."""
    from komp_session import say
    import komp_rings as rings
    case = rings.stand(Path(folder))
    g, out = case.g, Path(folder) / "shields.json"
    done = json.loads(out.read_text("utf8")) if out.exists() else {}
    rows = [r for r in json.loads(LIST.read_text("utf8")) if (r["model"] not in done if not only else any(w.lower() in r["model"].lower() for w in only.split(",")))]
    rows = list({r["model"]: r for r in rows}.values())
    say("shields", len(rows), "to look at,", len(done), "known")
    for line in ("set gamehour to 12", "fw 00038EEE", "set timescale to 0", f"player.additem {SWORD} 1", f"player.equipitem {SWORD}"):
        g.console(line)
    time.sleep(2)
    case.ask(rings.OFF)
    case.view()
    if case.ask(rings.DRAWN) != "true":
        g.press("Combat/IA_Game_Combat_ReadyItem", 4)
        time.sleep(3)
    assert case.ask(rings.DRAWN) == "true", "the sword is not drawn"
    case.ask('SetHud(false) return "interface"')
    bad = []
    try:
        for n, r in enumerate(rows, 1):
            name = r["model"].split("/")[-1]
            g.console(f"player.additem {r['form']} 1")
            g.console(f"player.equipitem {r['form']}")
            time.sleep(2.5)
            case.ask(BLOCK, "on")
            time.sleep(1.5)
            lines = [x.split("|") for x in g.ask(AXES).splitlines() if x.count("|") == 7]
            mine = [x for x in lines if x[2].split("/")[-1].lower() == name.lower() and x[0] == "body"]
            if not mine:
                bad.append(name)
                say("FAIL", name, r["form"], "is not on the arm:", lines)
            else:
                _, socket, _, axes, front, _, own, seen = mine[0]
                x, y, z = map(float, axes.split())
                done[r["model"]] = {"form": r["form"], "socket": socket, "up": [x, y, z], "front": float(front), "own": own, "seen": seen}
                say("READ", f"{n}/{len(rows)}", name, socket, "sky along x y z", axes, "face to the front", front, seen)
                g.ask(rings.SOLID)
                for label, place in (("front", "150 0 0"), ("aside", "150 35 15")):
                    g.ask(FRONT, place)
                    time.sleep(1)
                    g.still(f"{name}_{label}", 3840)
                case.ask(rings.OFF)
                out.write_text(json.dumps(done, indent=1), "utf8")
            case.ask(BLOCK, "off")
            time.sleep(.7)
            g.console(f"player.unequipitem {r['form']}")
            g.console(f"player.removeitem {r['form']} 1")
            time.sleep(1)
    finally:
        case.ask(BLOCK, "off")
        case.ask(rings.OFF)
        case.ask('SetHud(true) return "interface"')
    say("DONE", len(done), "known, failed:", bad or "none")
    return bad


def turn(up):
    """Against the clock, for a picture whose right is +X and whose top is +Z."""
    return round((90 - math.degrees(math.atan2(up[2], up[0]))) % 360, 1)


def table(folder):
    done = json.loads((Path(folder) / "shields.json").read_text("utf8"))
    for model, d in sorted(done.items()):
        print(f"{model.split('/')[-1]:34} turn {turn(d['up']):6} lean {math.degrees(math.asin(max(-1, min(1, d['up'][1])))):6.1f} face {d['front']:5.2f} {d['socket']}")


if __name__ == "__main__":
    word, *rest = sys.argv[1:] or [""]
    if word == "list":
        listed()
    elif word == "table":
        table(KUMM / ".work/rings050/runs" / rest[0])
    elif word == "inside":
        sys.exit(1 if look(*rest) else 0)
    elif word == "look":
        folder = KUMM / ".work/rings050/runs" / rest[0]
        output = folder / f"shields_{time.strftime('%H%M%S')}.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), "--join", WHO, str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside",
                               str(folder), *rest[1:]]).returncode
        print("\n".join(x[:300] for x in output.read_text("utf8", "replace").splitlines() if any(w in x for w in (" shields ", " READ ", " FAIL ", " DONE ", "Traceback", "Error"))), "\nexit", code)
        sys.exit(code)                          # 1: a shield was not read, or it broke off. Nothing may go on behind that
    else:
        raise SystemExit(__doc__)
