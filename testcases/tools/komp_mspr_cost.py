"""What Enemy Threat, Quickbar and the Mods page cost, by their own clocks. Epic 180, queue 3.

  komp_mspr_cost.py <pid> [<seconds>]   reads the open game from outside in every frame, 60 s by default, and prints one line for each library
  komp_mspr_cost.py proof <folder>      without the game: writes numbers into the places and asks the library's own status function to print them. The folder
                                        holds the three libraries, a pack or .work/tmp/lua046_mspr

The three libraries measure themselves and keep the numbers in memory for their author. Nothing is asked of the game and nothing is written into it, so the
reader may run beside any other run. The times are those of the game thread. Left out: the work of Enemy Threat on the thread of the old core, 241C0, about 3 us
for a fighter and a tick by the author, and the drawing of the widgets by Unreal.
"""
import ctypes as ct
import hashlib
from pathlib import Path
import struct
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))

# library: the heads of its SHA-256, the released build and our repaired one, its status function, name in the text of that function -> place and kind.
# A name with a dot in front is no part of the text, its place comes from the listing.
PLACES = {
    "MSPREnemyThreat.dll": (("82bc353fbde7",), "MsprEnemyThreatStatus", {
        "updates": (0x87B08, "I"), "lastMs": (0x87B48, "d"), "worstMs": (0x87B50, "d"),
        "frameUs": (0x87BA0, "d"), "meanUs": (0x87BA8, "d"), "windowWorstUs": (0x87BB0, "d"), "worstUs": (0x87BB8, "d")}),
    "MSPRQuickbar.dll": (("9f6fb85ff38b",), "MsprQuickbarStatus", {
        "updates": (0x4C15C, "I"), "hudTicks": (0x4C160, "I"), "lastMs": (0x4C198, "d"), "worstMs": (0x4C1A0, "d")}),
    "MSPRModMenu.dll": (("29a9d086ba6b", "65263b89b05b"), "MsprModMenuDebugCost", {
        "costFrames": (0xECEA0, "I"), ".sumUs": (0xECEA8, "d"), "ourMaxUs": (0xECEB0, "d"), ".sumFrames": (0xECEB8, "d"), ".maxFrame": (0xECEC0, "d")}),
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]


def attach(pid):
    """The three libraries of the open game: name -> reader of its places."""
    from komp_exe_live import Game
    game, found = Game(pid), {}
    for base, _, path in game.modules:
        if path.name in PLACES:
            assert sha(path) in PLACES[path.name][0], f"another build of {path.name}, its places are unknown"
            found[path.name] = lambda base=base, name=path.name: {
                key: struct.unpack("<" + kind, game.read(base + rva, struct.calcsize(kind)))[0] for key, (rva, kind) in PLACES[name][2].items()}
    missing = set(PLACES) - set(found)
    assert not missing, f"not loaded in this process: {', '.join(sorted(missing))}"
    return found


def line(name, values, frames, rare=""):
    """us: the average over all frames, the median and the worst of the calls, how many of them took a millisecond or more."""
    if not values:
        return f"{name:<22} did no work in this time"
    row = sorted(values)
    return (f"{name:<22} {sum(row) / frames:7.1f} us a frame · {len(row)} calls{rare}: median {row[len(row) // 2]:.0f}, one in a hundred {row[int(len(row) * .99)]:.0f}, "
            f"worst {row[-1]:.0f} us, {sum(v >= 1000 for v in row)} of a millisecond and more")


def measure(pid, seconds):
    libraries = attach(pid)
    first = before = {name: read() for name, read in libraries.items()}
    threat, labels, bar, page, spikes, end = [], [], [], [], [], time.monotonic() + seconds
    while time.monotonic() < end:
        now = {name: read() for name, read in libraries.items()}
        enemy, quick, menu = (now[name] for name in PLACES)
        enemy0, quick0, menu0 = (before[name] for name in PLACES)
        passed = menu["costFrames"] - menu0["costFrames"]
        if not passed:
            time.sleep(0.0005)
            continue
        ours = (menu[".sumUs"] - menu0[".sumUs"]) / passed
        page += [ours] * passed
        threat.append(enemy["frameUs"])
        if enemy["updates"] != enemy0["updates"]:
            labels.append(enemy["lastMs"] * 1000)
            ours += labels[-1]
        if quick["updates"] != quick0["updates"]:
            bar.append(quick["lastMs"] * 1000)
            ours += bar[-1]
        spikes.append(ours + threat[-1])
        before = now
    frames, real = len(page), before["MSPRModMenu.dll"][".sumFrames"] - first["MSPRModMenu.dll"][".sumFrames"]
    assert frames, "no frame was drawn in this time, nothing is measured"
    print(f"frames {frames} in {real:.1f} s of the game, {frames / real:.0f} a second" + ("" if frames / real >= 20 else " · NOT VALID, the game was loading or stood still"))
    calls = {"Enemy Threat, bars": threat, "Enemy Threat, labels": labels, "Quickbar": bar, "the Mods page": page, "all of it in one frame": spikes}
    for name, values in calls.items():
        print(line(name, values, len(values) if values in (threat, spikes) else frames))
    print("the longest frame of the game since its start", round(before["MSPRModMenu.dll"][".maxFrame"] * 1000), "ms, the worst of ours since the start:",
          ", ".join(f"{k} {v:.0f} us" for k, v in (("bars", before["MSPREnemyThreat.dll"]["worstUs"]), ("labels", before["MSPREnemyThreat.dll"]["worstMs"] * 1000),
                                                   ("Quickbar", before["MSPRQuickbar.dll"]["worstMs"] * 1000), ("the Mods page", before["MSPRModMenu.dll"]["ourMaxUs"]))), flush=True)
    return frames, real, calls


def ask(path):
    """In a process of its own: a library, numbers of ours in its places, its own words about them."""
    library, wrong = ct.WinDLL(str(path)), []
    _, function, places = PLACES[Path(path).name]
    given = {}
    for n, (key, (rva, kind)) in enumerate(places.items(), 1):
        given[key] = 1000 + n if kind == "I" else 100.0 + n
        ct.memmove(library._handle + rva, struct.pack("<" + kind, given[key]), struct.calcsize(kind))
    text = ct.create_string_buffer(4096)
    status = getattr(library, function)
    status.argtypes, status.restype = [ct.c_char_p, ct.c_uint32], ct.c_int32
    status(text, 4096)
    said = dict(x.split("=", 1) for x in text.value.decode("utf8", "replace").split() if "=" in x)
    given_names = {k: v for k, v in given.items() if not k.startswith(".")}
    wrong = [f"{k}: gave {v}, it says {said.get(k)}" for k, v in given_names.items() if k not in said or float(said[k]) != float(v)]
    if ".sumUs" in given:                                      # the averages of the Mods page are made from the two sums
        for key, value in (("ourAvgUs", given[".sumUs"] / given["costFrames"]), ("frameAvgMs", given[".sumFrames"] * 1000 / given["costFrames"]), ("frameMaxMs", given[".maxFrame"] * 1000)):
            if abs(float(said.get(key, "nan")) - value) > 0.51:
                wrong.append(f"{key}: {value:.2f} expected, it says {said.get(key)}")
    print("FAIL" if wrong else "PASS", Path(path).name, len(places), "places", *wrong)


def proof(folder):
    for name in PLACES:
        path = next(p for p in Path(folder).rglob("*" + name))
        assert sha(path) in PLACES[name][0], f"another build of {name}"
        copy = Path(__file__).resolve().parents[2] / ".work/tmp/mspr_cost" / name
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_bytes(path.read_bytes())
        done = subprocess.run([sys.executable, "-B", "-X", "utf8", __file__, "ask", str(copy)], capture_output=True, text=True, encoding="utf8", timeout=30)
        print(done.stdout.strip() or f"FAIL {name} fell with {done.returncode & 0xFFFFFFFF:X} {done.stderr[-300:]}")
        copy.unlink()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    if sys.argv[1] == "proof":
        proof(sys.argv[2])
    elif sys.argv[1] == "ask":
        ask(sys.argv[2])
    else:
        measure(int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 60)
