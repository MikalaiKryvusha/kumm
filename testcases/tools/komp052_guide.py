"""Which guide does the button of a launcher open? komp052_guide.py <launcher.exe> <guide.pdf> [--control <older launcher.exe>]

Cases G1 to G6 of plans/launcher052_disk_space.md. The guide that a launcher carries belongs to one release of the pack, and a player may have
another one installed. The real EXE is loaded, its own button is pressed, KRINIK_LAUNCHER_DRY makes it write the target down instead of opening it.
--control runs G1 on a launcher that carries an older guide: that case has to fail there, or it proves nothing.
Trigger: by hand, before a launcher release. Work: two made-up games of one file each, one PowerShell process per launcher, a few seconds.
"""
import argparse
import hashlib
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
game = runpy.run_path(str(HERE / "komp052_voice_name.py"))["game"]


def run(launcher, guide, cases):
    with tempfile.TemporaryDirectory(dir=HERE.parents[1] / ".work/tmp") as tmp:
        root = Path(tmp)
        carried = guide.name.split("_")[-2]          # the release whose guide the launcher carries
        for version in ("0.4.2", carried):
            game(root, version)
        state = root / "state"
        state.mkdir()
        env = dict(os.environ, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(state), TEMP=tmp, TMP=tmp,
                   KRINIK_LAUNCHER_FEED="http://127.0.0.1:1/", KRINIK_LAUNCHER_STEAM=tmp, KRINIK_LAUNCHER_SEARCH_ROOTS=tmp)
        return subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(HERE / "komp052_guide.ps1"),
                               "-Launcher", str(launcher), "-Root", tmp, "-State", str(state), "-Cases", cases,
                               "-GuideHash", hashlib.sha256(guide.read_bytes()).hexdigest(), "-Carried", carried], env=env, timeout=60).returncode


def main():
    p = argparse.ArgumentParser()
    p.add_argument("launcher", type=Path)
    p.add_argument("guide", type=Path)
    p.add_argument("--control", type=Path)
    a = p.parse_args()
    if run(a.launcher.resolve(), a.guide, "G1,G2,G3,G4,G5,G6"):
        sys.exit("FAIL")
    if a.control:
        print("control, a launcher with another guide:")
        if not run(a.control.resolve(), a.guide, "G1"):
            sys.exit("FAIL: G1 passes on a launcher that does not carry this guide")
        print("control ok, G1 fails there")
    print("PASS")


if __name__ == "__main__":
    main()
