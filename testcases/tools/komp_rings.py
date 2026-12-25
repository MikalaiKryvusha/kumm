"""The stand of the four rings, epic 82, cases of testcases/TC_komp_rings.md. The game stands on a hidden desktop. [NOT-TESTED]

  komp_rings.py pack on [folder with the DLL]              the installed pack without Redux and its scripts, with the module of the folder, .work/rings050/build. The game is closed
  komp_rings.py pack bare                                  the same without any module of rings, for the control C0
  komp_rings.py pack off                                   every file of the game back as it was, each compared
  komp_rings.py open <run name> [folder with saves]        takes the machine lock as kumm-rings, starts the installed pack, enters the world and leaves the game open
  komp_rings.py quiet <run name>                           for C14: no save of ours, no command of the console. The saves of the player whose mark of the achievements is off are taken
                                                           away for the run, komp_run.ps1 brings all of them back, and the game goes on from the newest one that is left
  komp_rings.py step <run name> <method> [arguments]       one thing in the open game, for example `step r1 fingers`
  komp_rings.py close <run name>                           quits, waits until every save is back, gives the lock back

A case by hand: step r1 give · step r1 wear <name of a ring in the bag> · step r1 look, which prints the marks of the core, the values and the models on the fingers.
Pictures and logs of a run lie in .work/rings050/runs/<run name>. Nothing here is part of the pack: the models of `fingers` are hung on the hero from outside, for the
choice of the two new fingers alone.
"""

import os
from pathlib import Path
import runpy
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import komp_session as session  # noqa: E402

WORK, WHO = KUMM / ".work/rings050", "kumm-rings"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered")
WIN, DATA = GAME / "Binaries/Win64", GAME / "Content/Dev/ObvData/Data"
MODULE, LOG = "KrinikOblivionFourRings", WIN / "MSPR/logs/MSPR.log"
# Four rings that each raise another attribute, and the fifth. Form, the value it raises, by how much, its model.
RINGS = {"00091AC1": ("strength", 10, "ebony diamond"), "00091AC4": ("intelligence", 10, "gold emerald"), "00091ACC": ("speed", 8, "silver ruby"), "00091ACA": ("agility", 10, "copper topaz"),
         "00091AC7": ("willpower", 10, "jade ruby")}
VALUES = {"strength": 0, "intelligence": 1, "willpower": 2, "agility": 3, "speed": 4, "endurance": 5, "health": 8, "magicka": 9}
SAVES = KUMM / ".work/save276/overlay_clean"

# What every piece of Lua below needs: the hero, his two meshes, an asset by its short path.
HEAD = """
 local pc=controller() local hero=pc:K2_GetPawn()
 local function asset(short)
  local path="/Game/"..short.."."..short:match("[^/]+$") local o=StaticFindObject(path)
  if not valid(o) then LoadAsset(path) o=StaticFindObject(path) end
  return valid(o) and o or nil
 end
 local function numbers(text) local out={} for n in text:gmatch("[-%d.]+") do out[#out+1]=tonumber(n) end return out end
 local function at(mesh,bone) local v=mesh:GetSocketLocation(FName(bone)) return {X=v.X,Y=v.Y,Z=v.Z} end
"""
# arg, one ring a line: mesh of the ring|bone or socket|x y z|roll pitch yaw|scale. Everything hung before goes first.
HANG = HEAD + """
 KompRings=KompRings or {}
 for _,c in ipairs(KompRings) do if valid(c) then c:K2_DestroyComponent(c) end end
 KompRings={}
 local class,said=StaticFindObject("/Script/Engine.StaticMeshComponent"),{}
 local bodies={hero.Mesh,hero.FirstPersonSkeletalMeshComponent}
 for line in arg:gmatch("[^;]+") do
  local ring,bone,place,turn,size=line:match("^([^|]+)|([^|]+)|([^|]*)|([^|]*)|([^|]*)$")
  local mesh=asset("Art/Clothes/Ring/"..ring) if not mesh then return "no model "..ring end
  local p,r,s=numbers(place),numbers(turn),tonumber(size)
  for i=1,2 do
   local body=bodies[i]
   if valid(body) then
    local one={Rotation={X=0,Y=0,Z=0,W=1},Translation={X=0,Y=0,Z=0},Scale3D={X=1,Y=1,Z=1}}
    local c=hero:AddComponentByClass(class,true,one,false)
    c:SetMobility(2) c:SetStaticMesh(mesh) c:SetCollisionEnabled(0)
    c:K2_AttachToComponent(body,FName(bone),0,0,0,false)
    c:K2_SetRelativeLocationAndRotation({X=p[1],Y=p[2],Z=p[3]},{Roll=r[1],Pitch=r[2],Yaw=r[3]},false,{},true)
    c:SetRelativeScale3D({X=s,Y=s,Z=s})
    KompRings[#KompRings+1]=c
   end
  end
  said[#said+1]=ring.." "..bone
 end
 return table.concat(said,", ")
"""
# The length of a finger's first bone and what the bones of the first person say about the same.
BONES = HEAD + """
 local out={}
 for _,side in ipairs({"l","r"}) do for _,f in ipairs({"index","middle","ring","pinky","thumb"}) do
  local a,b=at(hero.Mesh,f.."_01_"..side),at(hero.Mesh,f.."_02_"..side)
  out[#out+1]=("%s_%s %.2f"):format(f,side,math.sqrt((a.X-b.X)^2+(a.Y-b.Y)^2+(a.Z-b.Z)^2))
 end end
 return table.concat(out," ")
"""
# A camera that looks at the back of a hand. arg: side distance angle height lens. The hero stands still meanwhile.
CAMERA = HEAD + """
 local side,far,turn,lift,lens=arg:match("^(%a) ([-%d.]+) ([-%d.]+) ([-%d.]+) ([-%d.]+)$")
 far,turn,lift,lens=tonumber(far),math.rad(tonumber(turn)),tonumber(lift),tonumber(lens)
 local m=hero.Mesh
 local palm,index,pinky,tip=at(m,"hand_"..side),at(m,"index_01_"..side),at(m,"pinky_01_"..side),at(m,"middle_02_"..side)
 local function sub(a,b) return {X=a.X-b.X,Y=a.Y-b.Y,Z=a.Z-b.Z} end
 local function one(v) local n=math.sqrt(v.X^2+v.Y^2+v.Z^2) return {X=v.X/n,Y=v.Y/n,Z=v.Z/n} end
 local function cross(a,b) return {X=a.Y*b.Z-a.Z*b.Y,Y=a.Z*b.X-a.X*b.Z,Z=a.X*b.Y-a.Y*b.X} end
 local along,wide=one(sub(tip,palm)),one(sub(pinky,index))
 local back=one(cross(along,wide)) if side=="l" then back={X=-back.X,Y=-back.Y,Z=-back.Z} end
 local to={X=(index.X+pinky.X+tip.X*2)/4,Y=(index.Y+pinky.Y+tip.Y*2)/4,Z=(index.Z+pinky.Z+tip.Z*2)/4}
 local from={} for _,n in ipairs({"X","Y","Z"}) do
  from[n]=to[n]+far*(back[n]*math.cos(turn)+along[n]*math.sin(turn))+lift*wide[n]
 end
 local math_=StaticFindObject("/Script/Engine.Default__KismetMathLibrary") local gs=StaticFindObject("/Script/Engine.Default__GameplayStatics")
 local look=math_:FindLookAtRotation(from,to)
 if not (KompHandCamera and valid(KompHandCamera)) then
  local place={Rotation={X=0,Y=0,Z=0,W=1},Translation=from,Scale3D={X=1,Y=1,Z=1}}
  KompHandCamera=gs:BeginDeferredActorSpawnFromClass(pc,StaticFindObject("/Script/Engine.CameraActor"),place,1,nil,1)
  gs:FinishSpawningActor(KompHandCamera,place,1)
 end
 KompHandCamera:K2_SetActorLocationAndRotation(from,look,false,{},true)
 local c=KompHandCamera.CameraComponent c:SetFieldOfView(lens) c.bConstrainAspectRatio=false
 c.PostProcessSettings.bOverride_DepthOfFieldFstop=true c.PostProcessSettings.DepthOfFieldFstop=32
 pc:SetViewTargetWithBlend(KompHandCamera,0,0,0,false)
 return ("camera %.0f %.0f %.0f"):format(from.X,from.Y,from.Z)
"""
OFF = HEAD + """
 pc:SetViewTargetWithBlend(hero,0,0,0,false) return "back"
"""
STILL = HEAD + """
 hero.Mesh.bPauseAnims=arg=="on" return tostring(hero.Mesh.bPauseAnims)
"""

# The game fades a hero who stands before the camera, seven of his meshes had a DitherScale of 3 on 25 December 2026.
SOLID = """
 local hero=controller():K2_GetPawn() local out={}
 for _,c in ipairs(FindAllOf("VCharacterFadeInOutComponent") or {}) do
  if valid(c) then c:SetComponentTickEnabled(false) out[#out+1]=c:GetFullName():match("[^.]+$") end
 end
 local n,was=0,{}
 local function clear(mesh) if valid(mesh) then n=n+1 was[#was+1]=("%.2f"):format(mesh.DitherScale) mesh:SetDitherScale(0) end end
 clear(hero.Mesh)
 for _,e in pairs(hero:GetAllVisibleMeshComponents(true)) do clear(type(e)=="table" and e or e:get()) end
 return n.." meshes solid, were "..table.concat(was," ").." fade off in "..#out
"""

# Every model of a ring that hangs on the hero, on his own arms or on the figure of the bag: whose, bone, model, seen or not.
SEEN = HEAD + """
 local out={}
 local figure=FindFirstOf("VInventoryPlayerCharacter")
 local function hidden(c)
  local o=c:GetOwner() return (c:IsVisible() and not c.bHiddenInGame and not (valid(o) and o.bHidden)) and "seen" or "hidden"
 end
 for name,mesh in pairs({body=hero.Mesh,eyes=hero.FirstPersonSkeletalMeshComponent,figure=valid(figure) and figure.Mesh or false}) do
  if mesh and valid(mesh) then mesh.AttachChildren:ForEach(function(_,e)
   local c=e:get()
   if valid(c) and c:GetClass():GetFName():ToString()=="StaticMeshComponent" and valid(c.StaticMesh) then
    local m=c.StaticMesh:GetFName():ToString()
    if m:find("Ring") then out[#out+1]=name.." "..c:GetAttachSocketName():ToString().." "..m.." "..hidden(c) end
   end end) end
 end
 table.sort(out) return #out==0 and "no ring is on a hand" or table.concat(out,"; ")
"""
DRAWN = 'local c=controller():K2_GetPawn().WeaponsPairingComponent return tostring(valid(c) and c:IsWeaponDrawn())'
MANY = 'local p=controller():K2_GetPawn().ActorValuesPairingComponent local o={} for n in arg:gmatch("%d+") do o[#o+1]=p:GetIntModifiedActorValue(tonumber(n)) end return table.concat(o," ")'

# The light on the row of a thing, by the list itself: the number goes to the row that has the light, a pointer from outside does not move it. Another page of the bag has no such row.
LIGHT = """
 local v=FindFirstOf("VInventoryMenuViewModel") local said="no list"
 for _,w in ipairs(FindAllOf("WBP_ModernMenu_ContainerInventory_MainContent_C") or {}) do
  local list=valid(w) and w:IsVisible() and w.inv_cont_listview
  if list and valid(list) then
   local n=list:GetSize() said=n.." rows"
   if tonumber(arg)<n then list:NavigateToIndex(tonumber(arg)) said=said..", the light on "..list:GetCurrentElementIndex() end
  end
 end
 return said
"""
UI_KEY = """
 local i=FindFirstOf("EnhancedInputLocalPlayerSubsystem") local n=arg:match("[^/]+$")
 local a=StaticFindObject("/Game/Dev/Input/UserInterface/InputActions/"..arg.."."..n)
 if not (valid(i) and valid(a)) then return "no action "..arg end
 i:InjectInputVectorForAction(a,{X=1,Y=0,Z=0},{},{}) return "pressed "..n
"""

STOCK = {"l": ("Jewelry_Ring_l_Socket", "0 0 0", "0 0 0", "1"), "r": ("Jewelry_Ring_r_Socket", "0 0 0", "0 0 0", "1")}
SIZE = {"index": .94, "middle": .96, "ring": .92, "pinky": .82, "thumb": 1.1}
TUNE = {}           # finger and side: x y z, roll, scale, for a try by hand: step <run> tune pinky_l 2.4 0 0 -20 .84


def ring(model, finger, side):
    """A line for HANG. The bone of a right hand points the other way, the socket of the game says the same by its numbers."""
    if finger == "index":
        return "|".join((model, *STOCK[side]))
    if tried := TUNE.get(f"{finger}_{side}"):
        x, y, z, roll, size = tried
        return f"{model}|{finger}_01_{side}|{x} {y} {z}|{roll} 0 0|{size}"
    way = 1 if side == "l" else -1
    return f"{model}|{finger}_01_{side}|{2.6 * way} {-.04 * way} {.06 * way}|{0 if side == 'l' else 180} 0 0|{SIZE[finger]}"


def marks(forms):
    """[(form, hand)] of every ring of the hero that carries a mark, read in the memory of the core: 1B is the right hand, 1C the left one. For control: without the module."""
    found, entry = [], forms.u64(forms.form(0x14) + 0x90)
    while entry and forms.kind(entry) != 0x1A:
        entry = forms.u64(entry + 0x10)
    node = forms.u64(forms.u64(entry + 0x18)) if entry else 0
    while node:
        row, node = forms.u64(node), forms.u64(node + 8)
        thing = row and forms.u64(row + 0x10)
        if not thing or forms.kind(thing) != 0x16 or not (int.from_bytes(forms.read(thing + 0xB8, 2), "little") & 0xC0 or f"{forms.u32(thing + 0x10):08X}" in RINGS):     # with Redux a ring has no hand
            continue
        data = forms.u64(row)
        while data:
            extra, data = forms.u64(data), forms.u64(data + 8)
            bits = forms.read(extra + 0x13, 1)[0] if extra else 0
            found += [(f"{forms.u32(thing + 0x10):08X}", hand) for bit, hand in ((8, "right"), (16, "left")) if bits & bit]
    return found


def achievements(data):
    """[(number of the save, are the achievements off)] of saves_meta.sav, in the order of the file. A bool of Unreal is its name, its type, eight bytes of size and the value."""
    def after(name, start, end=None):
        at = data.find(name.encode() + bytes(1), start, end)
        at = data.index(bytes(1), data.index(bytes(1), at) + 5) + 9 if at >= 0 else None        # behind the name comes the length of the type, then the type itself
        return at
    found, at = [], data.find(b"SaveNumber" + bytes(1))
    while at >= 0:
        following = data.find(b"SaveNumber" + bytes(1), at + 1)
        off = after("bIsAchievementsDisabled", at, following if following >= 0 else None)
        found.append((int.from_bytes(data[after("SaveNumber", at) + 1:][:4], "little"), bool(data[off]) if off else None))
        at = following
    return found


def pack(what, folder=None):
    """The pack of today as it will be: Redux with its plugin, its two scripts and the old guard out, the module in, the pictures of the rings made from the records without Redux."""
    import komp_swap as swap
    kept = WORK / "game_files"
    if what == "off":
        return swap.back(kept)
    old = "UnlimitedRingsRedux.esp"
    pictures = runpy.run_path(str(KUMM / ".work/ft_rings/tools/pack050/ring_pictures.py"))
    order, scripts = (DATA / "Plugins.txt").read_bytes(), (WIN / "ue4ss/Mods/mods.txt").read_bytes()
    names = [x.strip() for x in order.decode("utf-8-sig").splitlines() if x.strip() and x[0] != "#"]
    line, script = [next(x for x in body.splitlines(True) if x.strip().startswith(word)) for body, word in ((order, old.encode()), (scripts, b"DynamicMagicCrafting"))]
    plugin, changed, _ = pictures["plugin"]([(n, (DATA / n).read_bytes()) for n in names if n not in (old, pictures["PLUGIN"])])
    crafting = WIN / "ue4ss/Mods/DynamicMagicCrafting"
    files = {DATA / "Plugins.txt": order.replace(line, b""), DATA / old: None, DATA / pictures["PLUGIN"]: plugin, WIN / "ue4ss/Mods/mods.txt": scripts.replace(script, b""),
             crafting / "enabled.txt": None, WIN / "OBSE/Plugins/KrinikFourRings.dll": None}
    if what == "on":
        files[WIN / f"MSPR/mods/{MODULE}.dll"] = Path(folder or WORK / "build", MODULE + ".dll").read_bytes()
    elif what != "bare":
        raise SystemExit(__doc__)
    swap.put(files, kept)
    print("PASS", len(files), "files of the game changed,", len(changed), "pictures of rings without Redux, back with: komp_rings.py pack off")


def quiet(folder):
    """session.start without an overlay and without KOMP_CALM, some saves left out. The names have blanks and Cyrillic letters, so they go through -Command."""
    here = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames"
    since = time.mktime((2026, 12, 23, 0, 0, 0, 0, 0, -1))          # read in saves_meta.sav on 25 December 2026: these three are off, every older one is on
    out = [f.name for f in here.glob("*save*.sav") if f.name.startswith(("quicksave", "autosave")) and f.stat().st_mtime > since]
    session.say("left out", len(out))
    names = ",".join("'" + n.replace("'", "''") + "'" for n in out)
    command = ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", f"& '{HERE / 'komp_run.ps1'}' -Name {folder.name} -Who {WHO} -Out '{folder.parent.as_posix()}' -Without {names}"]
    with folder.with_suffix(".out.txt").open("wb") as f:
        guard = subprocess.Popen(command, stdout=f, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    for _ in range(120):
        if (folder / "game.txt").exists() and (folder / "game.txt").read_text().strip():
            break
        if guard.poll() is not None:
            raise SystemExit("no start: " + folder.with_suffix(".out.txt").read_text("utf8", "replace"))
        time.sleep(1)
    subprocess.run([sys.executable, "-X", "utf8", str(HERE / "komp_enter.py"), str(folder), "ru"], check=True)


def stand(folder):
    import run  # of komp-mods045

    class Rings(run.Run):
        def ask(self, body, arg=""):
            answer = self.g.ask(body, arg)
            session.say(answer[:300])
            return answer

        def bag_rows(self):
            """The bag as the player sees it, its rows alone. The menu has to be open."""
            import komp_common047
            return [x.split("|", 5) for x in self.g.ask(komp_common047.BAG).splitlines() if x.count("|") >= 5]

        def give(self, *forms):
            for form in forms or RINGS:
                self.g.console(f"player.additem {form} 1")
            self.open("Inventory")
            self.list()

        def list(self):
            for r in self.bag_rows():
                session.say("row", r[0], "worn" if r[1] == "1" else "-", "x" + r[2], r[5])

        def look(self, label=""):
            """What the core, the numbers of the hero and Unreal say about his rings."""
            from komp_forms import Forms
            on = marks(Forms(self.g.pid))
            session.say("marks", len(on), *(f"{f} {h}" + (f" ({RINGS[f][2]})" if f in RINGS else "") for f, h in on))
            session.say("values", dict(zip(VALUES, self.g.ask(MANY, " ".join(map(str, VALUES.values()))).split())))
            session.say("models", self.g.ask(SEEN))
            for text in LOG.read_text("utf8", "replace").splitlines():
                if MODULE in text or "rings" in text.lower() or "FAULT" in text:
                    session.say("log", text[11:230])
            if label:
                self.g.still(label, 3840)

        def wear(self, *words):
            """A click on the row of the bag, as the mouse does it: on or off. The name as the bag shows it, a part is enough. Of two rows with one name + takes the one in the bag, - the worn one."""
            import komp_common047
            which = {"+": "0", "-": "1"}.get(words[-1])
            words = words[:-1] if which else words
            name = " ".join(words).lower()
            rows = self.bag_rows()
            found = [r for r in rows if name == r[5].lower()] or [r for r in rows if name in r[5].lower()]
            found = [r for r in found if which in (None, r[1])]
            assert len(found) == 1, f"{len(found)} rows for {name}"
            self.g.ask(komp_common047.CLICK, found[0][0])
            time.sleep(2)
            session.say("clicked", found[0][5], "was worn" if found[0][1] == "1" else "was not worn")
            self.look()

        def refusal(self, *words):
            """The click for one ring too many, and what the screen says in the seconds behind it: two stills and the visible texts."""
            import komp_common047
            name = " ".join(words).lower()
            row = next(r for r in self.bag_rows() if r[5].lower() == name)
            self.g.ask(komp_common047.CLICK, row[0])
            for n in range(5):
                said = [x for x in self.scene.send("widgets").splitlines() if "кольц" in x.lower() or "rings" in x.lower()]
                session.say(n, [x.partition("\t")[2] for x in said])
                if n in (0, 2):
                    self.g.still(f"refusal_{n}", 1920)

        def save(self):
            """A quicksave, kept for a later start as .work/rings050/saves/<name of the run>."""
            saved, began = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames", time.time()
            self.scene.send("quicksave")
            for _ in range(30):
                time.sleep(1)
                new = [p for p in saved.glob("quicksave*.sav") if p.stat().st_mtime > began - 1]
                if new:
                    break
            assert new, "no new quicksave"
            time.sleep(2)
            keep = WORK / "saves" / Path(self.g.run).name
            keep.mkdir(parents=True, exist_ok=True)
            for file in (new[0], saved / "saves_meta.sav"):
                (keep / ("quicksave.sav" if file == new[0] else file.name)).write_bytes(file.read_bytes())
            session.say("saved", new[0].name, new[0].stat().st_size, "as", keep)

        def mark(self, why="now"):
            """C14: a quicksave, and what its row in saves_meta.sav says about the achievements of Steam, plans/komp050_achievements.md."""
            self.save()
            data = (WORK / "saves" / Path(self.g.run).name / "saves_meta.sav").read_bytes()
            rows = achievements(data)
            session.say("mark", why, "|", *(f"{number} {'OFF' if off else 'on'}" for number, off in rows))

        def console(self, *words):
            """The console of the game itself, opened by its key and typed into, the way a player does it. The one way that costs the achievements, control of C14."""
            import komp_common047
            from komp_hidden_still import user, window
            komp_common047.post_key(self.g.pid, 0x79)          # F10, the key of the tilde does not come through a hidden desktop: ConsoleKeys[1] is set to F10 before
            time.sleep(1)
            for c in "".join(words):                               # the console takes a letter only behind the key it belongs to. Letters alone, any line counts
                hwnd = window(self.g.pid)
                for message, code, flags in ((0x100, ord(c.upper()), 1), (0x102, ord(c), 1), (0x101, ord(c.upper()), 0xC0000001)):
                    user.PostMessageW(hwnd, message, code, flags)
                    time.sleep(.06)
            time.sleep(.5)
            self.g.still("console", 1920)
            komp_common047.post_key(self.g.pid, 0x0D)
            time.sleep(1)
            session.say("typed", " ".join(words))

        def flag(self):
            """The two bytes of the game instance: +2B0 the console was used in this start, +2B1 no achievement is given, read by 4977BA0."""
            from komp_forms import Forms
            at = int(self.g.ask('return ("%x"):format(FindFirstOf("VAltarGameInstance"):GetAddress())').split()[-1], 16)
            used, off = Forms(self.g.pid).read(at + 0x2B0, 2)
            session.say("flag", "console used", used, "achievements off", off)

        def load(self):
            """The player's own key for the quick load, inside of this start."""
            self.ask('local pc=controller() pc:QuickLoadInput_Pressed() pc:QuickLoadInput_Released() return "asked for the quick save"')
            time.sleep(35)
            self.look()

        def turn_view(self, wanted):
            self.view(wanted)
            session.say("models", self.g.ask(SEEN))

        def menu(self):
            self.open("Inventory")

        def away(self):
            self.close()

        def bones(self):
            self.ask(BONES)

        def hang(self, *lines):
            self.ask(HANG, ";".join(lines))

        def hand(self, label, side="l", far="34", turn="0", lift="0", lens="26"):
            self.ask(CAMERA, f"{side} {far} {turn} {lift} {lens}")
            self.ask(SOLID)
            time.sleep(1.5)
            self.g.still(label, 3840)

        def view(self, wanted="behind"):
            """behind or eyes. The player's own key changes the view, SwitchPOV leaves the hero without head and arms, REMOTE.md."""
            import cases  # of komp-combat
            for _ in range(5):
                now = self.g.ask(cases.VIEW)
                session.say("view", now)
                if (int(now.split()[1]) == 0) == (wanted == "eyes"):
                    return
                self.g.press("Actions/IA_Game_Actions_TogglePOV", 1)
                time.sleep(1.5)
            raise AssertionError("the view does not change")

        def hold(self, on="on"):
            """The hero stands like a statue and the interface is away, or both come back."""
            self.ask(STILL, on)
            self.ask(f'SetHud({"false" if on == "on" else "true"}) return "interface"')

        def bare(self):
            """Nothing on and nothing in the bag. The save of the stand comes back after the run."""
            self.g.console("player.removeallitems")
            time.sleep(4)

        def fingers(self, *only):
            """One still for every hand and every finger a new ring could take, the stock ring beside it."""
            self.view()
            self.hold()
            for finger in only or ("middle", "ring", "pinky", "thumb"):
                self.hang(*(ring(m, f, s) for s in "lr" for m, f in (("SM_gold_diamond_Ring", "index"), ("SM_silver_ruby_Ring", finger))))
                for side in "lr":
                    self.hand(f"{finger}_{side}", side)

        def tune(self, place, *numbers):
            """One hand with the ring of the game and a second one at a place given by hand."""
            finger, side = place.split("_")
            TUNE[place] = numbers
            self.hang(ring("SM_gold_diamond_Ring", "index", side), ring("SM_silver_ruby_Ring", finger, side))
            self.hand(f"tune_{place}", side)

        def eyes(self, weapon="", *only):
            """What the player sees of his own hands: raised, with fists or with a weapon, for every finger."""
            if weapon:
                self.g.console(f"player.additem {weapon} 1")
                self.g.console(f"player.equipitem {weapon}")
                time.sleep(2)
            self.ask(OFF)
            self.view("eyes")
            self.hold("off")
            # `draw` of the remote with nothing in the hand is an error behind «started», it shuts the channel until the game ends, run f1. The player's own action takes four
            # frames, with one the hands stayed down, run r1. It is a toggle.
            if self.ask(DRAWN) != "true":
                self.g.press("Combat/IA_Game_Combat_ReadyItem", 4)
                time.sleep(3)
            assert self.ask(DRAWN) == "true", "the hands are down"
            self.ask('SetHud(false) return "interface"')
            for finger in only or ("middle", "ring", "pinky"):
                self.hang(*(ring(m, f, s) for s in "lr" for m, f in (("SM_gold_diamond_Ring", "index"), ("SM_silver_ruby_Ring", finger))))
                time.sleep(1)
                self.g.still(f"eyes_{'fists' if not weapon else 'sword'}_{finger}", 3840)

        def ui(self, action, times=1):
            """An input of the open menu, for example Specific/Common/IA_UI_Specific_Common_NextTab."""
            for _ in range(int(times)):
                self.ask(UI_KEY, action)
                time.sleep(.5)
            time.sleep(1)

        def keyed(self, number, row):
            """The thing on a quick key as the player does it: the light on its row of the page that is open, then the number. The bag keeps its page from one opening to the next."""
            self.away()
            self.menu()
            self.ask(LIGHT, row)
            time.sleep(.7)
            self.ui(f"Specific/QuickKeys/IA_UI_Specific_QuickKeys_Keyboard_{number}")
            self.g.still(f"key_{number}", 1920)

        def quick(self, number, times=1):
            """The number pressed in the world. What the hero wears before and after, and what stands on the screen."""
            from komp_forms import Forms
            before = marks(Forms(self.g.pid))
            for n in range(int(times)):
                self.g.press(f"QuickKeys/Keyboard/IA_Game_QuickKeys_Keyboard_{number}", 2)
                said = set()
                for _ in range(3):
                    time.sleep(.4)
                    said |= {x.partition("\t")[2] for x in self.scene.send("widgets").splitlines() if "кольц" in x.lower() or "rings" in x.lower()}
                after = marks(Forms(self.g.pid))
                session.say("key", number, "press", n + 1, "marks", len(before), "to", len(after), "the same" if sorted(before) == sorted(after) else "changed", "screen", sorted(said))
                before = after

        def key_still(self, number):
            """The key pressed once and two stills of what the screen says then."""
            self.g.press(f"QuickKeys/Keyboard/IA_Game_QuickKeys_Keyboard_{number}", 2)
            time.sleep(.3)
            for n in range(2):
                self.g.still(f"key_{number}_said_{n}", 1920)

        def con(self, *words):
            """One line of the old console, then what the hero wears."""
            self.g.console(" ".join(words))
            time.sleep(2)
            self.look()

        def casts(self, spell):
            """The hero casts by the player's own action. Four stills in a row, the hands move all the time."""
            self.g.console(f"player.addspell {spell}")
            self.g.console(f"player.equipspell {spell}")
            time.sleep(1.5)
            self.g.press("Combat/IA_Game_Combat_Cast", 4)
            for n in range(4):
                self.g.still(f"cast_{spell}_{n}", 1920)
            session.say("models", self.g.ask(SEEN))

        def lua(self, file, arg=""):
            print(self.g.ask(Path(file).read_text("utf8"), arg))

        def shot(self, label):
            self.g.still(label, 3840)

        def off(self):
            self.ask(OFF)

    return Rings(folder)


def inside(what, name, *rest):
    folder = WORK / "runs" / name
    if what == "open":
        os.environ["KOMP_CALM"] = "1"
        session.start(folder, WHO, rest[0] if rest else SAVES)
        return 0
    if what == "quiet":
        quiet(folder)
        return 0
    if what == "close":
        session.stop(folder)
        return 0
    case = stand(folder)
    case.case(rest[0], lambda: getattr(case, rest[0])(*rest[1:]))
    return 1 if case.bad else 0


def outside(what, name, *rest):
    lock = session.LOCK
    if what == "pack":
        with session.with_lock(WHO, "four rings, files of the pack", 5):
            pack(name, *rest)
        return 0
    if what in ("open", "quiet"):
        taken = subprocess.run([*lock, "take", "--who", WHO, "--what", "four rings, " + name, "--minutes", "90"], capture_output=True, text=True, encoding="utf8")
        print(taken.stdout.strip())
        if taken.returncode:
            return 3
    output = WORK / "runs" / f"{name}_{what}_{time.strftime('%H%M%S')}.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    join = [] if what in ("open", "quiet") else ["--join", WHO]
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), *join, str(output), sys.executable, "-B", "-X", "utf8", __file__,
                           "inside", what, name, *rest]).returncode
    print(output.read_text("utf8", "replace")[-3500:])
    if not session.running():
        print(subprocess.run([*lock, "release", "--who", WHO], capture_output=True, text=True, encoding="utf8").stdout.strip())
    return code


if __name__ == "__main__":
    command, *words = sys.argv[1:] or [""]
    if command == "inside":
        sys.exit(inside(*words))
    if command not in ("pack", "open", "quiet", "step", "close") or not words:
        raise SystemExit(__doc__)
    sys.exit(outside(command, *words))
