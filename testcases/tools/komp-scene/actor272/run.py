"""272 and 273. Two creatures with records of their own: born by the ordinary factory, saved, loaded, found again after a cold start.
Case 272 are two wolves, case 273 two goblins that also carry items of their own from the moment they are made.

  run.py build            compile the probe twice, the game's and the fixture's
  run.py check            offline: the five calls on a private copy of the game file, a foreign call, the numbers of both levels
  run.py go <run> [goblins]   everything in one go: lock, probe in, first game, cold start, probe out, saves back. About 12 minutes
  run.py stop <run>       after a failed case: quit, wait for the saves, take the probe out. Then release the lock by hand

A case that fails stops the series and leaves the game open for a look, the lock stays taken. Plan NEW_native_birth.md,
reports 2026-12-23_komp050_native272.md for the wolves. The goblins are [NOT-TESTED in the game]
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
NAME, WHO = "KompNative272", "kumm-creatures"
WIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
EXE = WIN/"OblivionRemastered-Win64-Shipping.exe"
DLL, LOG = WIN/"OBSE/Plugins"/(NAME+".dll"), WIN/"OBSE/Plugins"/(NAME+".log")
OUT = ROOT/".work/creatures/native272"
RUNS = ROOT/".work/creatures/runs"
WOLF = "0006E912"
EXPECTED = {9: dict(health=84, fatigue=77, combat=43, magic=23, stealth=43, attack=14),
            37: dict(health=308, fatigue=224, combat=99, magic=79, stealth=99, attack=42)}
# CreatureGoblin3Berserker: level 8, health 170, fatigue 300, skills 70 5 20, attack 4. The things stand in native272.cpp too, `gifts`.
GOBLIN = "0001FCB3"
GOBLINS = {9: dict(health=187, fatigue=321, combat=72, magic=7, stealth=22, attack=5),
           37: dict(health=688, fatigue=936, combat=128, magic=63, stealth=78, attack=33)}
THINGS = {9: {"000229bb": 1, "00025058": 1, "0000000f": 9}, 37: {"00035dd4": 1, "0003634a": 1, "0000000f": 37}}
KINDS = dict(wolves=(WOLF, EXPECTED, {9: {}, 37: {}}), goblins=(GOBLIN, GOBLINS, THINGS))
CALLS = {0x6a092a1: 0x66b01f0, 0x6a092ec: 0x6627c60, 0x670f3c4: 0x66b01f0, 0x475ccca: 0x47ad2a0, 0x6627fba: 0x6641ac0}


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
    last = 0x6627fba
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
    struct.pack_into("<IHHHhHH", goblin, 0x50, 0x244, 0, 300, 0, 8, 0, 0)
    struct.pack_into("<H", goblin, 0xf0, 170)
    struct.pack_into("<H", goblin, 0x1b0, 4)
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
      local ok,m=pcall(function() return c.StaticMesh or c:GetSkeletalMeshAsset() end)
      if ok and valid(m) then out[#out+1]=m:GetFName():ToString()..(c:IsVisible() and "" or " (hidden)") end
     end end end
   end
  end
 end
 return table.concat(out,", ")
"""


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
        g.key(27)
        time.sleep(1)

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
        say("LOG", ("\n    ").join(t.lines("born|given|first reading|unreal")[-9:]))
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
        step("start", a)
        step("first", a, kind)
        step("stop", a)
        # What the first game wrote, its list of saves too, so that Continue finds the quicksave.
        # The peace of the AI is not in the save, a wolf of level 37 killed the hero while the world settled.
        os.environ["KOMP_CALM"] = "1"
        step("start", b, RUNS/a/"after/SaveGames")
        step("second", b, kind)
        step("stop", b)
    say("DONE")


if __name__ == "__main__":
    action, *rest = sys.argv[1:] or ["help"]
    commands = dict(build=build, check=check, go=go, start=start, first=first, second=second, stop=stop)
    if action not in commands:
        raise SystemExit(__doc__)
    commands[action](*rest)
