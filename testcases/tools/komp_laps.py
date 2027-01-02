"""Measured laps round the Imperial City on the installed build, with one file of the pack exchanged for another version of it every second lap.

  komp_laps.py dNN LAP [LAP ...] [--other FILE] [--seat coordNN]
  komp_laps.py dNN check [--other FILE]         the digests alone, no start of the game

LAP is pace, the shore at the speed of a hero, or full, the flight of the pair with 0.5.0. pace:other and full:other fly with FILE in the place of the file
of the same name in the pack. What a change costs: «pace:other pace pace:other pace», four starts of the game, seven minutes each. Nothing may run
beside it, no auditor and no build, otherCoresMax tells it. One lap says nothing, two equal ones differ by one to three hitches.
Work of a lap: one file there and one back, one flight of komp_perffix_bench.py. The file of the pack goes back by its digest behind every lap, a failed one
too. Holds the lease, the settings are captured before and verified after every lap. Stops at the first refusal. The kit lies in F:/ai_sandbox/KUMM_TEMP/p55a.
[TESTED: 2027-01-02 · as .work/coord72/laps72.py, four laps of d54 with KrinikOblivionCellPacing.dll, exit 0 · testcases/reports/2027-01-02_coord72.md#laps]
[NOT-TESTED] with a file that is no library of OBSE, and the options of this copy beyond «check».
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

R = Path("D:/work/ai_sandbox/KUMM")
KIT = Path("F:/ai_sandbox/KUMM_TEMP/p55a/kit")
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
WHO, LOCK = "kumm-pack15", "D:/work/ai_sandbox/_tools/machine-lock.mjs"
KEYS = ("seconds", "fps", "low1", "p50Ms", "p95Ms", "p99Ms", "hitches", "over50", "privateGB", "notForegroundPct", "otherCoresMax")


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def run(*cmd, **kw):
    done = subprocess.run([str(c) for c in cmd], cwd=R, capture_output=True, text=True, encoding="utf8", errors="replace", **kw)
    return done.returncode, done.stdout + done.stderr


def settings(what):
    code, said = run(sys.executable, "-B", "-I", "-X", "utf8", "testcases/tools/komp_settings_backup.py", what, "--who", WHO)
    assert code == 0, said


def places(build, other):
    """The file of the pack with the name of the other one: its place in the game, its source in the payload, its digest."""
    rows = {(a["path"], a["source"], a["sha256"]) for a in json.loads((build / "catalog.json").read_bytes())["artifacts"].values()
            if a["path"].rsplit("/", 1)[-1] == other.name}
    assert len(rows) == 1, f"{len(rows)} files of the pack are named {other.name}"
    path, source, good = rows.pop()
    place, source = GAME / path, build / source
    assert sha(place) == good == sha(source), "the game does not hold the file of this build"
    assert sha(other) != good, "both files are the same"
    return place, source, good


def lap(word, a, build, env):
    kind, _, side = word.partition(":")
    change = places(build, a.other) if side else None
    label = f"{a.seat}{kind}{side}" + time.strftime("%H%M")
    front = subprocess.Popen(["pwsh", "-NoProfile", "-File", str(R / "testcases/tools/komp_front.ps1"), "-Seconds", "300"],
                             stdout=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW)
    cmd = [sys.executable, "-B", "-X", "utf8", "testcases/tools/komp_perffix_bench.py", "fly", KIT, WHO, "full", label, "--sides", "now", "--rounds", "1"]
    try:
        if change:
            shutil.copyfile(a.other, change[0])
        code, said = run(*cmd, *(["--scenario", "komp_" + kind] if kind != "full" else []), env=env)
    finally:
        if change:
            shutil.copyfile(change[1], change[0])
            assert sha(change[0]) == change[2], "THE FILE OF THE PACK IS NOT BACK: " + str(change[0])
    front.wait(timeout=60)
    (R / ".work" / a.seat / f"{label}.log").write_text(said, "utf8")
    settings("verify")
    if code:
        print(said[-900:])
        raise SystemExit(f"{word}: exit {code}, the file of the pack is in its place")
    made = json.loads((KIT.parent / label / "flights.json").read_text("utf8"))
    assert made["recipe"] == (build / "accepted.sha256").read_text().split()[0], made["recipe"]
    s = json.loads((Path(made["flights"][-1]["folder"]) / "result.json").read_text("utf-8-sig"))["sessions"][0]["scenes"][0]
    print(time.strftime("%H:%M"), f"{word:10}", *[f"{k} {s.get(k)}" for k in KEYS], label, flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("build")
    cli.add_argument("laps", nargs="+", choices=("pace", "full", "pace:other", "full:other", "check"))
    cli.add_argument("--other", type=Path)
    cli.add_argument("--seat", default=os.environ.get("SEAT", "coord063"))
    a = cli.parse_args()
    build = R / ".work/komp051" / a.build
    if any(":" in k for k in a.laps) and not a.other:
        cli.error("--other names the file for a lap with :other")
    if a.other:
        place, _, good = places(build, a.other)
        print("the pack", good[:12], "the other", sha(a.other)[:12], place.relative_to(GAME).as_posix())
    if "check" in a.laps:
        return
    env = os.environ.copy()
    env.update(KUMM_ROOT=str(R), KOMP_LOCK_WHO=WHO, TEMP=str(R / ".work/tmp"), TMP=str(R / ".work/tmp"), OBLIVION_GAME_DIR=str(GAME))
    env.pop("KOMP_TRIAL", None)
    env.pop("PSModulePath", None)
    os.environ.update({k: env[k] for k in ("KUMM_ROOT", "KOMP_LOCK_WHO", "TEMP", "TMP", "OBLIVION_GAME_DIR")})
    code, said = run("node", LOCK, "take", "--who", WHO, "--what", "KOMP_" + a.seat, "--minutes", str(10 * (len(a.laps) + 1)))
    assert code == 0, said
    try:
        settings("capture")
        settings("verify")
        for word in a.laps:
            lap(word, a, build, env)
    finally:
        print(run("node", LOCK, "release", "--who", WHO)[1].strip())


if __name__ == "__main__":
    main()
