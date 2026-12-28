"""Drive a run started by komp_run.ps1 from the title to a still hero: komp_enter.py <run folder> [ru|en]

Title -> Continue -> confirm -> 32 s in the world. Prints the version stamps and errors of this boot. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_game.md]
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_live import Live, scene  # noqa: E402

RECEIPT = Path("D:/Games/Oblivion/Oblivion_Remastered/.komp/installation.json")
TEXT = {"ru": ("Продолжить", "Продолжить с последнего сохранения"), "en": ("Continue", "Continue from your last saved game")}


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def send(action, line=""):
    """The window of a loading game answers no message for seconds, on a busy machine for longer. The guard of the channel refuses then BEFORE anything is sent, so the same command may be
    tried again. Run c3l2a of 24 December 2026, 22:45, gave up over one such frame."""
    until = time.monotonic() + 60
    while True:
        try:
            return scene.send(action, line)
        except scene._guard["NotReady"] as why:
            if "no command sent" not in str(why) or time.monotonic() > until:
                raise
            say("the window is busy, once more")
            time.sleep(1)


def call(action, line=""):
    answer = send(action, line)
    say(action, line, "->", answer[:200].replace("\n", " | "))
    return answer


def alive(pid):
    out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True).stdout
    if str(pid).encode() not in out:
        raise SystemExit(f"GAME GONE {pid}")


def wait(text, tries=60):
    for _ in range(tries):
        if send("widgets", text)[3:].strip():
            return
        time.sleep(0.7)
    raise RuntimeError("no widget: " + text)


def in_world(folder):
    """Fixed lacks the Full status line. Check the same pawn, health and pause state in one read."""
    state = Live(folder).lua("""
 local pc
 for _,p in ipairs(FindAllOf("PlayerController") or {}) do
   if valid(p) and p:IsLocalPlayerController() then
     if pc then return "ambiguous controller" end
     pc=p
   end
 end
 if not pc then return "loading" end
 local pawn=pc:K2_GetPawn()
 if not valid(pawn) or pawn:GetFullName():find("MainMenu",1,true) then return "loading" end
 local values=pawn.ActorValuesPairingComponent
 local freeze=FindFirstOf("VFreezeInMenuSubsystem")
 if not valid(values) or not valid(freeze) then return "loading" end
 local held=freeze:IsFreezing()
 local hp=values:GetIntModifiedActorValue(8)
 if type(held)~="boolean" or type(hp)~="number" then return "bad world state" end
 if hp>0 and not held then return "ready" end
 return "loading"
""")
    if state not in ("OK loading", "OK ready"):
        raise RuntimeError("Fixed world check failed: " + repr(state))
    return state == "OK ready"


def boot(log):
    text = log.read_text("utf-8", "replace")
    for line in text.splitlines():
        if re.search(r"build \d+ 20\d\d-|KrinikStatus|StatusEffectFix|[Ee]rror|Sprint", line) and "KompScene] received" not in line:
            say("log", line[:220])


def main(folder, lang="ru", at="title"):
    pid = scene.channel.wait(300)[0]     # 60 to 80 s as a rule, 98 on 24 December 2026 beside sixteen chats, the processor at 100 %
    assert pid == int((Path(folder) / "game.txt").read_text()), "another game process"
    call("selftest")
    # "menu": an entry that broke off because another window was in front goes on from the main menu, the title screen lies behind it already.
    if at == "title":
        wait("TitleScreen")
        call("titleclick")
        time.sleep(6)
    wait(TEXT[lang][0])
    Live(folder).still("menu", 3840)
    call("continue")
    time.sleep(3)
    wait(TEXT[lang][1])
    log = scene.channel.log
    pos = log.stat().st_size
    call("confirmload")
    fixed = json.loads(RECEIPT.read_text("utf-8-sig"))["profile"] == "fixed"
    for turn in range(180):
        time.sleep(.5)
        alive(pid)
        with log.open("rb") as f:
            f.seek(pos)
            if b"KrinikStatus] after load:" in f.read():
                break
        if fixed and turn >= 40 and turn % 6 == 0 and in_world(folder):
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
