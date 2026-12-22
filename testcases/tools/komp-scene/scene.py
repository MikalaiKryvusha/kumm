"""Send a scene command to the UE4SS test mod in the local KOMP release stand."""
import argparse
import os
from pathlib import Path
import time
import runpy
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[3]
GAME = Path(os.environ.get("OBLIVION_GAME_DIR", "D:/Games/Oblivion/Oblivion_Remastered"))
SCRIPTS = GAME / "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KompScene/Scripts"
ACTIONS = ("continue", "confirmload", "status", "bruma", "bow", "arrows", "equipbow", "equiparrows",
           "draw", "stow", "gear", "quicksave", "lighting", "widgets", "methods", "feedback",
           "magicskills", "altar", "altarselect", "titleclick", "newgame", "mainsettings",
           "message", "skipintro", "altarname", "altarcreate", "inventory", "wearring", "freeze", "quit",
           "menustate", "kcscmd")


_guard = runpy.run_path(str(Path(__file__).with_name("channel_guard.py")))
channel = _guard["Channel"](SCRIPTS, ROOT / ".work/komp_remote")
send = channel.send


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=(*ACTIONS, "wait", "doctor", "selftest", "gpu", "gpustatus"))
    parser.add_argument("selector", nargs="?", default="")
    parser.add_argument("--timeout", type=float, default=20)
    parser.add_argument("--ms", type=int, default=65, help="DevTools capture duration in milliseconds")
    args = parser.parse_args()
    if args.action in ("gpu", "gpustatus"):
        # Resolve the live game through the same session guard as ordinary remote actions.
        pid, started, session = channel.current()
        tools = ROOT.parent / "OblivionRemastered/github/mods/KrinikOblivionDevTools/devtools.py"
        command = [sys.executable, "-B", str(tools)]
        if args.action == "gpu":
            if not args.selector:
                parser.error("gpu requires an unused .kdt output path")
            command += ["capture", str(pid), args.selector, "--ms", str(args.ms)]
        else:
            command += ["status", str(pid)]
        result = subprocess.run(command, timeout=args.timeout)
        if result.returncode:
            raise SystemExit(result.returncode)
        if channel.current() != (pid, started, session):
            raise SystemExit("Game session changed. Discard this sample.")
    elif args.action == "doctor":
        print(channel.diagnose())
    elif args.action == "selftest":
        deadline = time.monotonic() + args.timeout
        channel.wait(args.timeout)
        print(send("selftest", deadline=deadline))
    elif args.action == "wait":
        if not args.selector:
            parser.error("wait requires a locator")
        deadline = time.monotonic() + args.timeout
        channel.wait(args.timeout)
        while time.monotonic() < deadline:
            result = send("widgets", args.selector, deadline=deadline)
            if result[3:].strip():
                print(result)
                break
            time.sleep(min(0.35,max(0,deadline-time.monotonic())))
        else:
            raise SystemExit(f"Timed out waiting for {args.selector!r}")
    else:
        print(send(args.action, args.selector))
