"""KOMP character editor stand: from the title screen of the owner's Full RU to the character editor through the KompScene remote.

Usage: python -B -I -X utf8 testcases/tools/komp-editor/editor.py   (the game started by start.ps1, the remote booted)
Steps observed in run 30 of bug 199 (2026-12-19 23:10–23:13): titleclick → newgame → the dialog «Начать новую игру?» answered by
`message` → skipintro. Each step prints the remote's reply and stops the script on the first failure. The editor's mod logs
«Character editor ready» about 25 s after the skip: read UE4SS.log once after that, no waiting loop over the log. [TESTED: 2026-12-19 ·
the same four remote calls by hand in run 30, testcases/reports/2026-12-19_komp_presets_native30.md; this script itself NOT-TESTED]
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "komp-scene"))
import scene  # noqa: E402

NEW_GAME_QUESTION = "Начать новую игру?"   # the stock dialog text of the Russian edition
STEPS = (("titleclick", "", 5), ("newgame", "", 3), ("message", NEW_GAME_QUESTION, 8), ("skipintro", "", 0))


def main():
    for action, arg, pause in STEPS:
        reply = scene.send(action, arg)
        print(action, "->", reply)
        if not str(reply).startswith("OK"):
            return 1
        time.sleep(pause)
    print("read UE4SS.log for «Character editor ready» in about 25 s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
