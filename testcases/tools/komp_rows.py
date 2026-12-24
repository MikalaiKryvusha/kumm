"""What does the game pay for a thousand different things in one bag? Asked by quality047 for plan 183, before any carrier of a quality is chosen. [NOT-TESTED in the game]

  komp_rows.py go <lock name> <run folder> <out folder> [1000]     in the open hidden game of a seat that holds that lock, the hero stands still, all menus closed. About six minutes.
                                                      It makes two quicksaves, their copies are before.sav and after.sav of <out folder>, for cold loads by komp_loads.py. The bag stays emptied: close the game afterwards

The things are real kinds of Oblivion.esm, weapons and armour without a script, a quest or a plate «not playable», so every row is a row of its own and no code of ours takes part.
Read before and after: memory of the process, the frame for 30 s with the bag closed and open, the way of the page from closed to open with its longest frame, the same for a chest that
holds the things, how long one walk over the rows takes, the quicksave. The frame is that of a hidden desktop: it follows the processor, not the video card.
<out folder>/rows.txt holds one line a number, frames_*.csv every frame in ms.
"""
import json
from pathlib import Path
import re
import runpy
import shutil
import statistics
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-souls")]
ESM = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")
NOT_PLAYABLE, QUEST = 0x400000, 0x400
CHEST = "000086C4"                  # ChestClutterMiddle01Empty, one of the empty ones chest() names
# Every frame of the next seconds, by the clock of the script. arg: seconds.
WATCH = """
 local stop=os.clock()+tonumber(arg) local was=os.clock() KompFrames={} KompFramesEnd=false
 local function frame()
  local now=os.clock() KompFrames[#KompFrames+1]=("%.2f"):format((now-was)*1000) was=now
  if now>=stop then KompFramesEnd=true return end
  ExecuteInGameThreadAfterFrames(1,frame)
 end
 ExecuteInGameThreadAfterFrames(1,frame) return "watching"
"""
SEEN = 'if not KompFramesEnd then return "running" end return table.concat(KompFrames," ")'
# Many console lines in one request. The remote takes 0.35 s for one.
LINES = """
 local pc=controller() local system=StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") local n=0
 for line in arg:gmatch("[^;]+") do system:ExecuteConsoleCommand(pc.Player,line,pc,true) n=n+1 end return tostring(n)
"""
WALK = """
 local t=os.clock() local rows=inventory():GetInventory() local n=0
 for _,e in ipairs(rows) do local r=e:get() if r.Name then n=n+1 end end
 return ("%d %.1f"):format(n,(os.clock()-t)*1000)
"""


def kinds(many):
    """Numbers of kinds that make a row of their own."""
    read = runpy.run_path(str(KUMM / ".work/ft_clothes_icons/tools/pack050/plugin_file.py"))
    out = []
    for r in read["walk"](ESM.read_bytes(), "Oblivion.esm"):
        if r.tag in (b"WEAP", b"ARMO"):
            f = {}
            for t, v, _ in read["fields"](r.body):
                f.setdefault(t, v)
            plate = int.from_bytes(f.get(b"BMDT", b"")[:4], "little") if r.tag == b"ARMO" else 0
            if f.get(b"FULL", b"").strip(b"\0") and f.get(b"ICON", b"").strip(b"\0") and b"SCRI" not in f and not r.flags & QUEST and not plate & NOT_PLAYABLE:
                out.append(f"{r.form[1]:08X}")
    assert len(out) >= many, f"{len(out)} kinds alone"
    return out[:: max(1, len(out) // many)][:many]


def inside(folder, out, many="1000"):
    """On the hidden desktop."""
    from komp_loads import private
    from komp_trials import Trials
    from souls import Souls
    out, many = Path(out), int(many)
    out.mkdir(parents=True, exist_ok=True)
    run, lines = Trials(Path(folder)), []

    def note(what, *said):
        lines.append(" ".join(map(str, (time.strftime("%H:%M:%S"), what, *said))))
        print("ROWS", lines[-1], flush=True)
        (out / "rows.txt").write_text("\n".join(lines) + "\n", "utf8")

    def frames(name, seconds, act=None):
        run.g.ask(WATCH, str(seconds))
        if act:
            time.sleep(.5)
            act()
        text = "running"
        for _ in range(int(seconds) + 60):
            time.sleep(1)
            text = run.g.ask(SEEN)
            if text != "running":
                break
        values = [float(x) for x in text.split()]
        (out / f"frames_{name}.csv").write_text("\n".join(map(str, values)), "utf8")
        values.sort()
        note(f"frames {name}:", len(values), f"median {statistics.median(values):.2f} ms, p99 {values[int(.99 * len(values))]:.2f}, longest three", values[-3:])

    def memory(when):
        note("memory", when, f"{private(run.g.pid):.2f} GB")

    def saved(when):
        folder_ = Path.home() / "Documents/My Games/Oblivion Remastered/Saved/SaveGames"
        began = time.time()
        Souls.save(run.g)
        file = max((p for p in folder_.glob("quicksave*.sav") if p.stat().st_mtime > began), key=lambda p: p.stat().st_mtime)
        shutil.copyfile(file, out / (when + ".sav"))
        note("save", when, file.stat().st_size, "bytes, written in", f"{file.stat().st_mtime - began:.1f} s")

    def page():
        run.g.ask(run.open_action, "Inventory")

    note("kinds asked for", many)
    memory("before")
    frames("closed_before", 30)
    frames("opening_before", 6, page)
    note("walk before, rows and ms", run.g.ask(WALK))
    frames("open_before", 15)
    run.close()
    saved("before")
    began, forms = time.time(), kinds(many)
    for i in range(0, len(forms), 50):
        run.g.ask(LINES, ";".join(f"player.additem {f} 1" for f in forms[i:i + 50]))
        time.sleep(.3)
    note("given", len(forms), f"in {time.time() - began:.1f} s")
    time.sleep(5)
    memory("after")
    frames("closed_after", 30)
    frames("opening_after", 12, page)
    note("walk after, rows and ms", run.g.ask(WALK))
    frames("open_after", 15)
    run.g.still("rows_bag", 3840)
    run.close()
    memory("after the page was open")
    saved("after")
    chest = run.placed(int(CHEST, 16), 120)         # everything goes into a chest before the hero, then he opens it
    run.g.console(f"player.removeallitems {chest:08x}")
    time.sleep(4)
    frames("opening_chest", 12, lambda: run.g.console(f'"{chest:08x}".activate player'))
    run.g.still("rows_chest", 3840)
    frames("open_chest", 15)
    run.close()
    memory("after the chest")
    note("done")


def go(who, folder, out, many="1000"):
    import turn
    turn.WHO = who
    turn.mine()
    log = Path(out) / "komp_rows.out"
    log.parent.mkdir(parents=True, exist_ok=True)
    code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), "--join", who, str(log.resolve()), sys.executable, "-B", "-X", "utf8", __file__, "inside",
                           folder, str(Path(out).resolve()), many]).returncode
    print("\n".join(x[:300] for x in log.read_text("utf8", "replace").splitlines() if re.search(r"ROWS|Traceback|Error", x)), "\nexit", code, flush=True)


def chest():
    """Chests of the game a hero can open, for CHEST: without a lock of its own, a script or a list that rolls."""
    read = runpy.run_path(str(KUMM / ".work/ft_clothes_icons/tools/pack050/plugin_file.py"))
    rows = []
    for r in read["walk"](ESM.read_bytes(), "Oblivion.esm"):
        if r.tag == b"CONT":
            f = list(read["fields"](r.body))
            tags = {t for t, _, _ in f}
            word = lambda t: next((v.rstrip(b"\0").decode("latin1") for x, v, _ in f if x == t), "")
            if b"SCRI" not in tags and b"CNTO" not in tags and "chest" in (word(b"EDID") + word(b"MODL")).lower():
                rows.append((f"{r.form[1]:08X}", word(b"EDID"), word(b"MODL")))
    print(json.dumps(rows[:20], indent=0))


if __name__ == "__main__":
    word, *rest = sys.argv[1:] or [""]
    steps = {"go": go, "inside": inside, "chest": chest}
    if word not in steps:
        raise SystemExit(__doc__)
    steps[word](*rest)
