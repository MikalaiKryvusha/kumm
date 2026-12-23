"""272 and 273. Two creatures with records of their own: born by the ordinary factory, saved, loaded, found again after a cold start.
Case 272 are two wolves, case 273 two goblins that also carry items of their own from the moment they are made, case 274 the groups the
game makes itself where nobody has been yet, cell 9 7 of Tamriel (komp_encounter_points.py).

  run.py build            compile the probe twice, the game's and the fixture's
  run.py check            offline: the seven calls on a private copy of the game file, a foreign call, the numbers of both levels
  run.py go <run> [goblins|encounter]   everything in one go: lock, probe in, first game, cold start, probe out, saves back. About 12 minutes
  run.py stop <run>       after a failed case: quit, wait for the saves, take the probe out. Then release the lock by hand

A case that fails stops the series and leaves the game open for a look, the lock stays taken. Plan NEW_native_birth.md,
reports 2026-12-23_komp050_native272.md for the wolves. The goblins and the encounter are [NOT-TESTED in the game]
"""
import ctypes as ct
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[1]
ROOT = TOOLS.parents[1]
sys.path[:0] = [str(TOOLS), str(TOOLS/"komp-combat"), str(HERE.parent/"actor271")]
import komp_session as session  # noqa: E402

say = session.say
NAME, WHO = "KompNative272", "kumm-altars"
WIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
EXE = WIN/"OblivionRemastered-Win64-Shipping.exe"
DLL, LOG = WIN/"OBSE/Plugins"/(NAME+".dll"), WIN/"OBSE/Plugins"/(NAME+".log")
OUT = ROOT/".work/creatures/native272"
RUNS = ROOT/".work/creatures/runs"
WOLF = "0006E912"
EXPECTED = {9: dict(health=84, fatigue=77, combat=43, magic=23, stealth=43, attack=14),
            37: dict(health=308, fatigue=224, combat=99, magic=79, stealth=99, attack=42)}
# CreatureGoblin3Berserker as AltarESPMain.esp has it, the last plugin that carries it: level 8, health 68, fatigue 65, skills 70 5 20,
# attack 8. Oblivion.esm says 170, 300 and 4, the first version of this case was written from there. `installed` compares with the game's
# folder before every run. The things stand in native272.cpp too, `gifts`.
GOBLIN = "0001FCB3"
GOBLINS = {9: dict(health=75, fatigue=69, combat=72, magic=7, stealth=22, attack=9),
           37: dict(health=275, fatigue=202, combat=128, magic=63, stealth=78, attack=37)}
SPECIES = {0x6e912: (1, 20, 35, (25, 5, 25), 5), 0x1fcb3: (8, 68, 65, (70, 5, 20), 8)}  # level, health, fatigue, skills, attack
# The lake Rumare with nobody alive around the hero. His newest save changes from day to day, on 23 December it stood on a bridge.
STAND = ROOT/".work/save276/overlay_clean"
THINGS = {9: {"000229bb": 1, "00025058": 1, "0000000f": 9}, 37: {"00035dd4": 1, "0003634a": 1, "0000000f": 37}}
PLACE, HERO = "9 7", 40
KINDS = dict(wolves=(WOLF, EXPECTED, {9: {}, 37: {}}), goblins=(GOBLIN, GOBLINS, THINGS))
CALLS = {0x6a092a1: 0x66b01f0, 0x6a092ec: 0x6627c60, 0x6a0934f: 0x6639500, 0x670f3c4: 0x66b01f0, 0x475ccca: 0x47ad2a0, 0x6627fba: 0x6641ac0, 0x693e83d: 0x6627c60}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def need(ok, text):
    if not ok:
        raise SystemExit("FAIL "+str(text))


# -- offline ------------------------------------------------------------------------------------------------------------
def build():
    import tests
    env = tests.environment()
    compiler = next(str(Path(p)/"cl.exe") for p in env["Path" if "Path" in env else "PATH"].split(";") if (Path(p)/"cl.exe").exists())
    OUT.mkdir(parents=True, exist_ok=True)
    for name, option in ((NAME, []), (NAME+"_fixture", ["/DKOMP_FIXTURE"])):
        done = subprocess.run([compiler, "/nologo", "/std:c++20", "/utf-8", "/EHsc", "/O2", "/MT", "/LD", "/W4", "/WX", *option,
                               f"/Fo{OUT/(name+'.obj')}", f"/Fe:{OUT/(name+'.dll')}", str(HERE/"native272.cpp"), "/link", "/Brepro"],
                              cwd=OUT, env=env, capture_output=True, text=True, errors="replace")
        need(not done.returncode, done.stdout)
        say("built", name, digest(OUT/(name+".dll"))[:12])


def installed():
    """The two species as the installed plugins have them, the last one wins. Another pack would make our expected numbers wrong."""
    import komp_soul_records as plugins
    rows = plugins.records(b"CREA")
    for form, want in SPECIES.items():
        plugin, row = rows[form]
        parts = dict(row)
        a, d = struct.unpack_from("<IHHHhHH", parts[b"ACBS"]), parts[b"DATA"]
        got = (a[4], struct.unpack_from("<H", d, 6)[0], a[2], tuple(d[1:4]), struct.unpack_from("<H", d, 10)[0])
        need(got == want, f"{plugin} has {form:08x} with {got}, this case was written for {want}")
    say("both species stand in the installed plugins as this case expects them")


def mapped():
    """The game file laid out as in memory, private and never run."""
    import pefile
    with pefile.PE(str(EXE), fast_load=True) as image:
        size = image.OPTIONAL_HEADER.SizeOfImage
        kernel = ct.WinDLL("kernel32", use_last_error=True)
        kernel.VirtualAlloc.restype = ct.c_void_p
        kernel.VirtualAlloc.argtypes = [ct.c_void_p, ct.c_size_t, ct.c_uint32, ct.c_uint32]
        base = kernel.VirtualAlloc(None, size+0x20000000, 0x2000, 1)  # keep the room behind the copy free of others
        kernel.VirtualFree(ct.c_void_p(base), ct.c_size_t(0), 0x8000)
        base = kernel.VirtualAlloc(base, size, 0x3000, 4)
        need(base, "no memory for the copy")
        for s in image.sections:
            if s.Characteristics & 0x20000000 or s.Name.startswith(b".text"):
                data = s.get_data()
                ct.memmove(base+s.VirtualAddress, data, len(data))
    return base, size


def check():
    installed()
    fixture = ct.CDLL(str(OUT/(NAME+"_fixture.dll")))
    fixture.testInstall.restype = ct.c_uint32
    fixture.testInstall.argtypes = [ct.c_void_p, ct.c_size_t]
    base, size = mapped()

    def target(place):
        need(ct.string_at(base+place, 1) == b"\xe8", hex(place))
        return place+5+struct.unpack("<i", ct.string_at(base+place+1, 4))[0]

    before = {p: target(p) for p in CALLS}
    need(before == CALLS, f"other game: {before}")
    # A foreign call in the last place: nothing may change.
    last = 0x693e83d
    kept = ct.string_at(base+last+1, 4)
    ct.memmove(base+last+1, struct.pack("<i", 0x1234), 4)
    need(fixture.testInstall(base, size) == last, "foreign call not seen")
    need(all(target(p) == CALLS[p] for p in CALLS if p != last), "changed beside a foreign call")
    ct.memmove(base+last+1, kept, 4)
    need(fixture.testInstall(base, size) == 0, "not connected")
    ends = set()
    for place in CALLS:
        board = base+target(place)
        need(ct.string_at(board, 6) == b"\xff\x25\0\0\0\0", "no jump on the board")
        ends.add(struct.unpack("<Q", ct.string_at(board+6, 8))[0])
    need(len(ends) == len(CALLS), "two calls share one handler")
    need(fixture.testInstall(base, size) == min(CALLS, key=list(CALLS).index), "connected twice")
    say(len(CALLS), "calls connected, a foreign call refused, no second connection")
    goblin = (ct.c_ubyte*0x250)()
    struct.pack_into("<IHHHhHH", goblin, 0x50, 0x244, 0, 65, 0, 8, 0, 0)
    struct.pack_into("<H", goblin, 0xf0, 68)
    struct.pack_into("<H", goblin, 0x1b0, 8)
    struct.pack_into("<3B", goblin, 0x1e9, 70, 5, 20)
    for level, want in GOBLINS.items():
        record = (ct.c_ubyte*0x250).from_buffer_copy(goblin)
        fixture.testWrite(record, goblin)
        got = dict(health=struct.unpack_from("<H", record, 0xf0)[0], fatigue=struct.unpack_from("<H", record, 0x56)[0], combat=record[0x1e9],
                   magic=record[0x1ea], stealth=record[0x1eb], attack=struct.unpack_from("<H", record, 0x1b0)[0])
        need(got == want, ("goblin", level, got))
    species = (ct.c_ubyte*0x250)()
    struct.pack_into("<IHHHhHH", species, 0x50, 592 | 0x80, 0, 35, 0, 0, 1, 0)  # the wolf of the game, fatigue 35, level by the hero
    struct.pack_into("<H", species, 0xf0, 20)
    struct.pack_into("<8B", species, 0x100, 30, 25, 35, 40, 25, 35, 10, 45)
    struct.pack_into("<H", species, 0x1b0, 5)
    struct.pack_into("<3B", species, 0x1e9, 25, 5, 25)
    original = bytes(species)
    for level, want in EXPECTED.items():
        record = (ct.c_ubyte*0x250).from_buffer_copy(species)
        struct.pack_into("<I", record, 0x50, 592 | 0x80)
        fixture.testWrite(record, species)
        flags, mp, ft, _, l, low, high = struct.unpack_from("<IHHHhHH", record, 0x50)
        got = dict(health=struct.unpack_from("<H", record, 0xf0)[0], fatigue=ft, combat=record[0x1e9], magic=record[0x1ea],
                   stealth=record[0x1eb], attack=struct.unpack_from("<H", record, 0x1b0)[0])
        need(got == want and l == level and flags == 592 and not low and not high and not mp, (level, got, l, flags))
        need(bytes(record[0x100:0x108]) == original[0x100:0x108], "attributes")
    need(bytes(species) == original, "the species was changed")
    # GOAL.md, 23 December 2026: an item of level 20 comes from a creature of level 10 never, of 16 in 4 throws of 100, of 20 in 23, of 40 in 61.
    child = [sum(fixture.testChild(parent, face) >= 20 for face in range(100)) for parent in (10, 16, 20, 40)]
    need(child == [0, 4, 23, 61] and fixture.testChild(1, 0) == 1, child)
    say("numbers of level 9 and 37 for a wolf and a goblin, the species untouched")


# -- in the game --------------------------------------------------------------------------------------------------------
READ = r"""
 local h=controller():K2_GetPawn() local a=h:K2_GetActorLocation() local rows={}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local v=p.ActorValuesPairingComponent local o=v.ObjectRefComponent
   if valid(o) and o.FormIDInstance>=0xff000000 then
    local b=p:K2_GetActorLocation()
    local mesh=p.Mesh local seen="none"
    if valid(mesh) then local ok,m=pcall(function() return mesh:GetSkeletalMeshAsset() end)
     seen=ok and valid(m) and m:GetFName():ToString() or "empty" end
    rows[#rows+1]=("%08x %s hp=%d ft=%d dead=%s hidden=%s mesh=%s away=%.0f"):format(o.FormIDInstance,p:GetClass():GetFName():ToString(),
     v:GetIntModifiedActorValue(8),v:GetIntModifiedActorValue(10),tostring(p:IsDead()),tostring(p.bHidden),seen,
     math.sqrt((a.X-b.X)^2+(a.Y-b.Y)^2))
   end
  end
 end
 return table.concat(rows,"\n")
"""


# What hangs on a body: the meshes of the creature and of everything attached to it.
WORN = r"""
 local class=StaticFindObject("/Script/Engine.MeshComponent") local out={}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==arg then
    local all,list={p},{} p:GetAttachedActors(list,true,true)
    for _,e in ipairs(list) do all[#all+1]=e:get() end
    for _,a in ipairs(all) do if valid(a) then
     for _,e in ipairs(a:K2_GetComponentsByClass(class)) do local c=e:get()
      local ok,m=pcall(function() return c.StaticMesh end)
      if not (ok and valid(m)) then ok,m=pcall(function() return c:GetSkeletalMeshAsset() end) end  -- a bow
      if ok and valid(m) then out[#out+1]=m:GetFName():ToString()..(c:IsVisible() and "" or " (hidden)") end
     end end end
   end
  end
 end
 return table.concat(out,", ")
"""


FROZEN = 'return tostring(FindFirstOf("VFreezeInMenuSubsystem"):IsFreezing())'
EXIT = 'FindFirstOf("VContainerMenuViewModel"):RegisterSendButtonExitHandler() return "exit sent"'


class Trial:
    def __init__(self, run):
        from cases import Combat
        self.game = Combat(RUNS/run)
        self.folder = RUNS/run
        self.facts = RUNS/(run[:-1]+"_facts.json")

    def creatures(self):
        rows = {}
        for row in self.game.ask(READ).splitlines():
            m = re.match(r"(\w{8}) (\S+) hp=(-?\d+) ft=(-?\d+) dead=(\w+) hidden=(\w+) mesh=(\S+) away=(\d+)", row)
            if m:
                rows[m[1]] = dict(body=m[2], hp=int(m[3]), ft=int(m[4]), dead=m[5] == "true", hidden=m[6] == "true", mesh=m[7], away=int(m[8]))
        return rows

    def lines(self, pattern):
        text = LOG.read_text("ascii", "replace") if LOG.exists() else ""
        return [x for x in text.splitlines() if re.search(pattern, x)]

    def items(self, ref, things, name):
        """What the reference held in the call that made it, from the log, and what hangs on the body now."""
        held = {m[1]: int(m[2]) for x in self.lines(f"first reading ref {ref} holds") if (m := re.search(r"holds (\w{8}) x(-?\d+)", x))}
        need(held == things, f"{name}: holds {held} instead of {things}")
        say(name, "holds", held, "· on the body:", self.game.ask(WORN, ref))

    def pockets(self, ref, name):
        """Its death and the window of its pockets as a picture: the things and the number of gold pieces have to be read there."""
        g = self.game
        g.console(f'"{ref}".kill')
        time.sleep(4)
        g.keep(target=ref)
        g.step(110)
        g.first_person()
        g.track("spine_02", "Actions/IA_Game_Actions_Activate", 90, 93, 100)
        time.sleep(3.5)
        g.still("pockets_" + name, 1920)
        self.close()

    def close(self):
        """The Exit button of the window by its view model: on a hidden desktop no real key arrives, and the injected Back action did nothing."""
        g = self.game
        g.ask(EXIT)
        time.sleep(1.5)
        need(g.ask(FROZEN) == "false", "the window of the pockets stays open")

    def wolf(self, ref, hp, name, kind="BP_Wolf"):
        seen = self.creatures().get(ref)
        say(name, ref, seen)
        need(seen, f"{name}: {ref} has no body in Unreal")
        need(seen["body"].startswith(kind) and seen["mesh"] not in ("none", "empty") and not seen["hidden"], f"{name}: no looks {seen}")
        need(seen["hp"] == hp and not seen["dead"], f"{name}: health {seen['hp']} instead of {hp}")

    def calm(self):
        if os.environ.get("KOMP_CALM") and not self.game.state.get("still"):
            self.game.keep(still=True)  # komp_enter.py has sent both right after the load
        if not self.game.state.get("still"):  # both commands are toggles
            self.game.console("tcai")
            self.game.console("tai")
            self.game.keep(still=True)

    def save(self):
        folder = Path.home()/"Documents/My Games/Oblivion Remastered/Saved/SaveGames"
        began = time.time()
        from komp_live import scene
        scene.send("quicksave")
        for _ in range(40):
            time.sleep(.5)
            new = [p for p in folder.glob("quicksave*.sav") if p.stat().st_mtime > began]
            if new and time.time()-new[0].stat().st_mtime > 2:
                say("saved", new[0].name, new[0].stat().st_size)
                return
        need(False, "no quicksave")


def first(run, kind="wolves"):
    form, expected, things = KINDS[kind]
    t = Trial(run)
    t.game.ready()
    t.game.no_idle_camera()
    t.calm()
    need(t.lines(NAME+" on"), "the probe is not connected")
    t.game.console("player.setav health 5000")
    t.game.console("tgm")
    before = set(t.creatures())
    t.game.console(f"player.placeatme {form} 1 450 0")
    time.sleep(3)
    source = next(iter(set(t.creatures())-before), None)
    need(source, "no creature to copy")
    body = t.creatures()[source]["body"]
    say("species", source, t.creatures()[source])
    born = {}
    for level in expected:
        t.game.console(source+".CreateFullActorCopy")
        time.sleep(3)
        rows = t.lines("first reading")
        need(rows, "the factory was not called")
        say("LOG", ("\n    ").join(t.lines("species|born|given|first reading|unreal")[-10:]))
        rows = [x for x in rows if " record " in x]
        m = re.search(r"ref (\w+) record (\w+) level (-?\d+) health (-?\d+) fatigue (-?\d+) combat (-?\d+) magic (-?\d+) stealth (-?\d+)", rows[-1])
        want = expected[level]
        got = dict(zip(("health", "fatigue", "combat", "magic", "stealth"), map(int, m.groups()[3:])))
        need(int(m[3]) == level and all(got[k] == want[k] for k in got), f"first reading {rows[-1]}")
        born[level] = dict(ref=m[1], record=m[2])
        t.facts.write_text(json.dumps(dict(source=source, body=body, born=born)))
    need(born[9]["record"] != born[37]["record"], "one record for both")
    for level, w in born.items():
        t.wolf(w["ref"], expected[level]["health"], f"born L{level}", body)
        if things[level]:
            t.items(w["ref"], things[level], f"born L{level}")
    t.game.still("born")
    # A controlled wound of the first one only.
    t.game.console(born[9]["ref"]+".modav health -6")
    time.sleep(1)
    t.wolf(born[9]["ref"], expected[9]["health"]-6, "wounded L9", body)
    t.wolf(born[37]["ref"], expected[37]["health"], "neighbor L37", body)
    # A saved hero nobody can see: while the world settles after a load the peace of the AI is not back yet and L37 killed him twice.
    t.game.console("player.setav chameleon 100")
    t.save()
    say("PASS first game")


def second(run, kind="wolves"):
    """The same two after a cold start: no command has touched them in this process."""
    _, expected, things = KINDS[kind]
    t = Trial(run)
    t.game.ready()
    t.game.no_idle_camera()
    t.calm()
    facts = json.loads(t.facts.read_text())
    say("LOG", ("\n    ").join(t.lines("loaded|unreal")))
    t.game.still("cold")
    found = t.creatures()
    for level, hp in (("9", expected[9]["health"]-6), ("37", expected[37]["health"])):
        w = facts["born"][level]
        need(any(f"record {w['record']} level {level} " in x for x in t.lines("loaded")), f"record of L{level} was not loaded")
        t.wolf(w["ref"], hp, "cold L"+level, facts["body"])
        if things[int(level)]:
            say("cold L"+level, "on the body:", t.game.ask(WORN, w["ref"]))
    ours = {facts["source"], *(w["ref"] for w in facts["born"].values())}
    near = {r for r, v in found.items() if v["body"] == facts["body"] and v["away"] < 3000}
    need(near == ours, f"creatures {near}, expected {ours}")
    if things[9]:
        t.game.console("tgm")
        for level, w in facts["born"].items():
            t.pockets(w["ref"], "L"+level)
    say("PASS cold start")


def members(t):
    """The heads of all groups made in this start of the game: what was thrown, what the factory answered, what each one holds."""
    out, last = [], None
    for x in t.lines("member of a group|born record|first reading|given|row "):
        if m := re.search(r"member of a group: species (\w+) hero (\d+) throw (\d+)", x):
            last = dict(species=m[1], hero=int(m[2]), throw=int(m[3]), things={}, rolled=[])
            out.append(last)
        elif last is None:
            continue
        elif m := re.search(r"born record (\w+) level (-?\d+) .* health (\d+)", x):
            last.update(record=m[1], level=int(m[2]), health=int(m[3]))
        elif m := re.search(r"first reading ref (\w+) record \w+ level (-?\d+) health (-?\d+)", x):
            last.update(ref=m[1], read=(int(m[2]), int(m[3])))
        elif m := re.search(r"holds (\w+) x(-?\d+)", x):
            last["things"][m[1]] = int(m[2])
        elif m := re.search(r"row \d+ form (\w+) kind 2b throw (\d+) level (\d+) gives (\w+)", x):
            last["rolled"].append((m[1], int(m[2]), int(m[3]), m[4]))
    return out


def child(parent, throw):
    """Unliminium 3.6, the rule of GOAL.md: rounded up, at least 1. A throw above 80 gives a child stronger than its parent."""
    return max(1, -(-parent*throw//80))


def meet(run, _=None):
    """Case 274, the first game. Nobody places anything: the hero arrives and the game fills the points."""
    t = Trial(run)
    t.game.ready()
    t.game.no_idle_camera()
    t.calm()
    need(t.lines(NAME+" on"), "the probe is not connected")
    for line in (f"player.setlevel {HERO}", "player.setav health 5000", "player.setav chameleon 100", "tgm", "set gamehour to 12", "cow Tamriel "+PLACE):
        t.game.console(line)
    time.sleep(52)  # the remote takes no command for 45 s after a travel
    judge(run)


def judge(run, _=None):
    """What the game has made, read after the arrival. Sends nothing twice, so a stopped series can start again here."""
    t = Trial(run)
    made = [m for m in members(t) if "ref" in m]
    need(len(made) >= 3, f"only {len(made)} heads were made: "+" / ".join(t.lines("member|new record|factory")))
    bodies = t.creatures()
    for m in made:
        say(m["species"], "throw", m["throw"], "level", m["level"], "health", m["health"], "rolled", m["rolled"], "holds", m["things"], "body", bodies.get(m["ref"]))
        need(m["level"] == child(m["hero"], m["throw"]) and m["read"] == (m["level"], m["health"]), f"first reading {m}")
        for form, throw, level, gives in m["rolled"]:
            own = child(m["level"], throw)  # an open row that stays empty is asked again one level higher, at most up to its owner
            need(level == own or own < level <= m["level"] + (gives == "nothing"), f"{m['ref']}: list {form} asked at {level}, throw {throw} of level {m['level']} is {own}")
    need(len({m["record"] for m in made}) == len(made), "two heads share a record")
    seen = [m for m in made if m["ref"] in bodies]
    need(seen, "none of them has a body yet")
    for m in seen:
        b = bodies[m["ref"]]
        need(b["mesh"] not in ("none", "empty") and not b["hidden"] and b["hp"] == m["health"], f"{m['ref']}: {b}")
        say(m["ref"], "level", m["level"], "on the body:", t.game.ask(WORN, m["ref"]))
    armed = sorted(seen, key=lambda m: -len(m["things"]))
    for n, m in enumerate(armed[:3]):
        t.game.keep(target=m["ref"])
        t.game.step(260)
        t.game.first_person()
        t.game.track("spine_02", "Combat/IA_Game_Combat_Attack", 900, 901, 60)
        time.sleep(1.2)
        t.game.still(f"met_{n}_L{m['level']}", 1920)
    t.facts.write_text(json.dumps(made))
    t.save()
    say("PASS the game made", len(made), "heads,", len(seen), "with a body")


def back(run, _=None):
    """Case 274 after a cold start: the same heads, nobody rolled again."""
    t = Trial(run)
    t.game.ready()
    t.game.no_idle_camera()
    t.calm()
    t.game.console("tgm")
    made = json.loads(t.facts.read_text())
    loaded, bodies, wrong = t.lines("loaded"), t.creatures(), []
    for m in made:
        if not any(f"record {m['record']} level {m['level']} " in x for x in loaded):
            wrong.append(("record not loaded", m["record"], m["level"]))
        body = bodies.get(m["ref"])
        say(m["ref"], "level", m["level"], "health", m["health"], "body", body, "on the body:", t.game.ask(WORN, m["ref"]) if body else "")
        if body and body["hidden"] and body["mesh"] == "empty":
            say(m["ref"], "is being taken out of the world by the game")  # run e1: a crab at the edge of the loaded area
        elif body and body["hp"] != m["health"]:
            wrong.append(("health", m["ref"], body["hp"], m["health"]))
    t.game.still("cold")
    say("made in this start:", [(m["species"], m.get("ref")) for m in members(t)])
    need(any(m["ref"] in bodies for m in made), "none of them came back")
    need(not wrong, wrong)
    t.game.console("tgm")
    armed = max((m for m in made if m["ref"] in bodies), key=lambda m: len(m["things"]))
    say("the pockets have to show", armed["things"])
    t.pockets(armed["ref"], f"L{armed['level']}")
    say("PASS cold start")


def resume(run, kind="encounter"):
    """The rest of a series whose first game is still open, the lock is ours already. Run it on the desktop of the game."""
    need(kind == "encounter" and session.running(), "only an open meeting can go on")
    a, b = run+"a", run+"b"
    judge(a)
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), "stop", a], check=True)
    os.environ["KOMP_CALM"] = "1"
    for args in (("start", b, RUNS/a/"after/SaveGames"), ("back", b), ("stop", b)):
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), *map(str, args)], check=True)
    say("DONE")


def start(run, saves=None):
    need(not session.running() and not DLL.exists() and not LOG.exists(), "the game runs or the probe is there")
    shutil.copy(OUT/(NAME+".dll"), DLL)
    say("probe in", digest(DLL)[:12])
    session.start(RUNS/run, WHO, saves)


def stop(run):
    session.stop(RUNS/run)
    if LOG.exists():
        shutil.copy(LOG, RUNS/run/LOG.name)
    if DLL.exists():
        need(digest(DLL) == digest(OUT/(NAME+".dll")), "not my file: "+str(DLL))
    for path in (DLL, LOG):
        path.unlink(missing_ok=True)
    say("probe out")


def go(run, kind="wolves"):
    """Every step is a process of its own, the remote refuses a second game in the process that spoke to the first one."""
    def step(*args):
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), *map(str, args)], check=True)

    a, b = run+"a", run+"b"
    check()
    with session.with_lock(WHO, "creatures with records of their own, one start and one cold start", 20):
        step("start", a, STAND)
        step("meet" if kind == "encounter" else "first", a, kind)
        step("stop", a)
        # What the first game wrote, its list of saves too, so that Continue finds the quicksave.
        # The peace of the AI is not in the save, a wolf of level 37 killed the hero while the world settled.
        os.environ["KOMP_CALM"] = "1"
        step("start", b, RUNS/a/"after/SaveGames")
        step("back" if kind == "encounter" else "second", b, kind)
        step("stop", b)
    say("DONE")


if __name__ == "__main__":
    action, *rest = sys.argv[1:] or ["help"]
    commands = dict(build=build, check=check, go=go, start=start, first=first, second=second, meet=meet, judge=judge, back=back, resume=resume, stop=stop)
    if action not in commands:
        raise SystemExit(__doc__)
    commands[action](*rest)
