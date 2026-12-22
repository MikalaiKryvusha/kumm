"""Load a save from the open load menu and stay in the world: komp_load.py <run folder> <start of the slot name> [ru|en] [seconds].

The menu is open after the hero's death. Rows come from komp-scene/load_menu_row.lua. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_game.md]
"""
from pathlib import Path
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_live import Live, scene  # noqa: E402

ASK = {"ru": "Вы уверены, что хотите загрузить", "en": "Are you sure you want to load"}
SDK = scene.GAME / "OblivionRemastered/Binaries/Win64/MSPR/logs/MSPR.log"


def loads():
    return [x for x in SDK.read_text("utf-8", "replace").splitlines() if "TES loading" in x]


def main(folder, slot, lang="ru", seconds="30"):
    g = Live(folder)
    row = (Path(__file__).parent / "komp-scene/load_menu_row.lua").read_text("utf-8")
    before = len(loads())
    g.say(g.lua(row, slot)[:200])
    for i in range(40):
        time.sleep(.5)
        if len(loads()) > before:
            break
        if i == 3:
            g.say("dialog", scene.send("message", ASK[lang])[:160])
    else:
        raise SystemExit("no load")
    g.say(loads()[-1][-120:])
    time.sleep(10)
    for _ in range(40):
        status = scene.send("status")
        if "OblivionPlayerCharacter" in status:
            break
        time.sleep(1)
    else:
        raise SystemExit("no hero")
    time.sleep(int(seconds))
    out = subprocess.run(["tasklist", "/FI", f"PID eq {g.pid}", "/NH"], capture_output=True).stdout
    if str(g.pid).encode() not in out:
        raise SystemExit("GAME GONE")
    g.say("PASS stayed", seconds, "s", scene.send("status")[-60:])


if __name__ == "__main__":
    main(*sys.argv[1:])
