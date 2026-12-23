"""Drive a run started by komp_run.ps1 from the title to a still hero: komp_enter.py <run folder> [ru|en]

Title -> Continue -> confirm -> 32 s in the world. Prints the version stamps and errors of this boot. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_game.md]
"""
import os
from pathlib import Path
import re
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_live import Live, scene  # noqa: E402

TEXT = {"ru": ("Продолжить", "Продолжить с последнего сохранения"), "en": ("Continue", "Continue from your last saved game")}


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def call(action, line=""):
    answer = scene.send(action, line)
    say(action, line, "->", answer[:200].replace("\n", " | "))
    return answer


def alive(pid):
    out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True).stdout
    if str(pid).encode() not in out:
        raise SystemExit(f"GAME GONE {pid}")


def wait(text, tries=60):
    for _ in range(tries):
        if scene.send("widgets", text)[3:].strip():
            return
        time.sleep(0.7)
    raise RuntimeError("no widget: " + text)


def boot(log):
    text = log.read_text("utf-8", "replace")
    for line in text.splitlines():
        if re.search(r"build \d+ 20\d\d-|KrinikStatus|StatusEffectFix|[Ee]rror|Sprint", line) and "KompScene] received" not in line:
            say("log", line[:220])


def main(folder, lang="ru", at="title"):
    pid = scene.channel.wait(95)[0]
    assert pid == int((Path(folder) / "game.txt").read_text()), "another game process"
    call("selftest")
    # "menu": an entry that broke off because another window was in front goes on from the main menu, the title screen lies behind it already.
    if at == "title":
        wait("TitleScreen")
        call("titleclick")
        time.sleep(6)
    wait(TEXT[lang][0])
    Live(folder).still("menu")
    call("continue")
    time.sleep(3)
    wait(TEXT[lang][1])
    log = scene.channel.log
    pos = log.stat().st_size
    call("confirmload")
    for _ in range(180):
        time.sleep(.5)
        alive(pid)
        with log.open("rb") as f:
            f.seek(pos)
            if b"KrinikStatus] after load:" in f.read():
                break
    else:
        raise RuntimeError("no load event")
    say("loaded")
    time.sleep(4)
    Live(folder).no_idle_camera()
    if os.environ.get("KOMP_CALM"):
        # Two runs of 23 December were lost to a crab that killed the hero during the 32 s. Both commands are toggles, sent once.
        call("kcscmd", "tcai")
        call("kcscmd", "tai")
    time.sleep(28)
    alive(pid)
    call("status")
    boot(log)
    say("STAYED 32 s")


if __name__ == "__main__":
    main(*sys.argv[1:4])
