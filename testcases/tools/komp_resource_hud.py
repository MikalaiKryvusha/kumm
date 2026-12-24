"""What a player on the Steam game file sees of Resource HUD, Nexus 5804, shown in our game. KUMM bug 286. [NOT-TESTED in the game]

  komp_resource_hud.py make                two test copies of the library in .work/reshud: `steam`, its check of the game file answers yes, and `quiet`, the same
                                           with its clock off by default, the repair for 0.4.6
  komp_resource_hud.py guest <lock name> [<start> ...]   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: three starts,
                                           or the named ones alone, on the hidden desktop, stills of the HUD, the installed library back and compared. Two minutes a start
                                             steam   what a player on Steam sees with 0.4.5
                                             player  the same after he has switched «Часы над компасом» off, by the file the Mods page writes
                                             quiet   the repair for 0.4.6

The library compares three numbers of the head of the game file. Two are ours, the third is not, so it stays off here and works for others. Nothing of this
enters a pack: the copy with the open check is a pair of glasses.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import pefile

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402

WORK, WHO = KUMM / ".work/reshud", os.environ.get("KOMP_RESHUD_WHO", "kumm-reshud")
turn.WHO = WHO
LIBRARY = turn.GAME / "OblivionRemastered/Binaries/Win64/MSPR/mods/MSPRResourceHUD.dll"
RELEASED = "176106b16ddeb2be5fa900a5d960679f5f2c59b7a03aae0c71e96d4913b54acb"
CHECK = (0x13A1, bytes([0x75, 0x04]), bytes([0x90, 0x90]))      # the jump taken when the third number differs
CLOCK = (0x359A8, bytes([0, 0, 0, 0, 0, 0, 0xF0, 0x3F]), bytes(8))   # the default of bClock, 1.0 and 0.0
COPIES = {"steam": (CHECK,), "quiet": (CHECK, CLOCK)}
STARTS = (("steam", "steam"), ("player", "steam"), ("quiet", "quiet"))   # name of the start, its copy
SETTINGS = LIBRARY.parents[1] / "config/mspr.resourcehud.ini"
OFF = "[msprsdk]", "Schema=1", "[values]", "bClock=0", ""       # the form of mspr.quickbar.ini


def make():
    WORK.mkdir(parents=True, exist_ok=True)
    # A pack from 0.4.6 on holds the repaired library. The released one waits beside the copies since the runs of 0.4.5.
    body = (LIBRARY if turn.sha(LIBRARY) == RELEASED else WORK / "released.dll").read_bytes()
    assert hashlib.sha256(body).hexdigest() == RELEASED, "the released library is neither installed nor kept"
    pe = pefile.PE(data=body, fast_load=True)       # by its path the file stays mapped, and nobody can replace it, WinError 1224
    for name, places in COPIES.items():
        copy = bytearray(body)
        for rva, old, new in places:
            at = pe.get_offset_from_rva(rva)
            assert copy[at:at + len(old)] == old, f"other bytes at {rva:X}"
            copy[at:at + len(new)] = new
        (WORK / (name + ".dll")).write_bytes(copy)
        print(name, sum(a != b for a, b in zip(body, copy)), "bytes changed", turn.sha(WORK / (name + ".dll"))[:12])


def inside(copy, name):
    """On the hidden desktop."""
    from komp_live import Live
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        game = Live(folder)
        game.ready()
        game.still("hud", 3840)
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(folder / "hud.webp"), "-vf", "crop=1600:420:1120:0", "-quality", "95", str(folder / "compass.webp")], check=True)
        session.say("SEE", copy, "clocks above the compass:", folder / "compass.webp", "the bars:", folder / "hud.webp")
    finally:
        if folder.exists():
            session.stop(folder)
    log = (folder / "logs/MSPR.log").read_text("utf8", "replace")
    lines = [x.split("INFO  ")[-1] for x in log.splitlines() if "MSPRResourceHUD.dll" in x]
    on = not any("stays off" in x for x in lines)
    session.say("PASS" if on else "FAIL", copy, "Resource HUD works" if on else "it stays off", *lines[-3:])


def guest(who, *only):
    os.environ["KOMP_RESHUD_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    assert not SETTINGS.exists(), "settings of Resource HUD are there already, they are not mine"
    make()
    kept, had = WORK / "installed.dll", turn.sha(LIBRARY)
    shutil.copy2(LIBRARY, kept)
    if had == RELEASED:
        shutil.copy2(LIBRARY, WORK / "released.dll")
    (WORK / "runs").mkdir(exist_ok=True)
    first = len(list((WORK / "runs").iterdir()))
    try:
        for start, copy in (x for x in STARTS if not only or x[0] in only):
            shutil.copyfile(WORK / (copy + ".dll"), LIBRARY)
            SETTINGS.unlink(missing_ok=True)
            if start == "player":
                SETTINGS.write_text(chr(10).join(OFF), "utf8", newline=chr(13) + chr(10))
            output = WORK / f"{start}{first}.out"
            code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", start, f"{start}{first}"]).returncode
            print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE) |Error|GONE", x)), "\nexit", code)
    finally:
        shutil.copy2(kept, LIBRARY)
        SETTINGS.unlink(missing_ok=True)
        print("PASS" if turn.sha(LIBRARY) == had else "FAIL", "the installed library is back", had[:12])


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"make": make, "guest": guest, "inside": inside}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
