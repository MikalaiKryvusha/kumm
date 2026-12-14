"""Send a scene command to the UE4SS test mod in the local KOMP release stand."""
import argparse
import os
from pathlib import Path
import time
import uuid


ROOT = Path(__file__).resolve().parents[3]
GAME = Path(os.environ.get("OBLIVION_GAME_DIR", "D:/Games/Oblivion/Oblivion_Remastered"))
SCRIPTS = GAME / "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KompScene/Scripts"
ACTIONS = ("continue", "confirmload", "status", "bruma", "bow", "arrows", "equipbow", "equiparrows",
           "draw", "stow", "gear", "quicksave", "lighting", "widgets", "methods", "feedback",
           "magicskills", "altar", "altarselect", "titleclick", "newgame", "mainsettings",
           "message", "skipintro", "altarname", "altarcreate", "inventory", "wearring", "quit")


def send(action, selector=""):
    token = uuid.uuid4().hex
    outgoing = SCRIPTS / (token + ".sending")
    inbox = SCRIPTS / "request.txt"
    reply = SCRIPTS / (token + ".reply")
    if any(c in selector for c in "\r\n\0"):
        raise ValueError("A selector must occupy one line")
    outgoing.write_bytes(f"{token} {action} {selector}\n".encode("utf-8"))
    try:
        # On Windows rename refuses an occupied inbox.
        os.rename(outgoing, inbox)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            if reply.is_file():
                result = reply.read_text(encoding="utf-8")
                if not result.startswith("OK "):
                    raise SystemExit(result)
                return result
            time.sleep(0.1)
        raise SystemExit("No acknowledgement. Check the game and UE4SS log before retrying.")
    finally:
        outgoing.unlink(missing_ok=True)
        reply.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=(*ACTIONS, "wait"))
    parser.add_argument("selector", nargs="?", default="")
    parser.add_argument("--timeout", type=float, default=20)
    args = parser.parse_args()
    if args.action == "wait":
        if not args.selector:
            parser.error("wait requires a locator")
        deadline = time.monotonic() + args.timeout
        while time.monotonic() < deadline:
            result = send("widgets", args.selector)
            if result[3:].strip():
                print(result)
                break
            time.sleep(0.35)
        else:
            raise SystemExit(f"Timed out waiting for {args.selector!r}")
    else:
        print(send(args.action, args.selector))
