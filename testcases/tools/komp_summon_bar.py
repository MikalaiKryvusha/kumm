"""The green bar over a creature the hero has summoned, Enemy Threat 5805, before and after the repair of KUMM bug 287, case W9.
[TESTED: 24 December 2026 08:29, testcases/reports/2026-12-24_komp046_walks.md, with a wolf. The champion is NOT-TESTED]

  komp_summon_bar.py guest <lock name>   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: two starts on the hidden
                                         desktop, a champion of the arena fights the hero, the hero calls a zombie. The library counts its allies itself, 87E60, and
                                         six stills show the bar. The libraries of `after` are those of komp_mspr_walks.py make. The installed ones come back,
                                         komp_swap.py. Six minutes

A fight is a fight with the HERO: the library asks the loader for `hostiles`, the set HostileAIs of the player's controller, and gives an ally its bar from there.
In the runs before_0825 and after_0825 a wolf fought the zombie alone, the set stayed empty and no start could show a bar.
"""
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045"), str(HERE / "komp-combat")]
import komp_mspr_walks as walks  # noqa: E402
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from komp_swap import swapped  # noqa: E402

WORK, WHO = KUMM / ".work/summon", os.environ.get("KOMP_SUMMON_WHO", "kumm-summon")
turn.WHO = WHO
ALLIES, FIGHTERS = 0x87E60, 0x87E40      # MSPREnemyThreat 1.1.4, proven by its own status function on 24 December 2026
ZOMBIE = "000AA063"                      # StandardSummonZombieApprentice
WHO_IS = """
 local out={}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) then
   local ok,v=pcall(function() return p.IsSummon end)
   out[#out+1]=p:GetClass():GetFName():ToString().."="..(ok and tostring(v) or "none")
  end
 end
 return #out.." "..table.concat(out," ")
"""


def inside(name):
    """On the hidden desktop."""
    from cases import Combat
    from komp_exe_live import Game
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        game = Combat(folder)
        game.ready()
        game.no_idle_camera()
        live = Game(game.pid)
        base = next(b for b, _, p in live.modules if p.name == walks.THREAT)

        def count(place):
            return struct.unpack("<I", live.read(base + place, 4))[0]

        for line in ("tgm", "set gamehour to 12", "player.setav magicka 9000", "player.setav conjuration 100", "player.addspell " + ZOMBIE, "SelectPlayerSpell " + ZOMBIE):
            game.console(line)
        # The champion has 34464 health, so the fight outlives the zombie. `prid` does not reach a placed person, his own number does.
        game.place(distance=600)
        for _ in range(3):
            game.console(f'"{game.state["target"]}".startcombat player')
            ends = time.monotonic() + 12
            while time.monotonic() < ends and not count(FIGHTERS):
                time.sleep(.5)
            if count(FIGHTERS):
                break
        fought = count(FIGHTERS)
        session.say("PASS" if fought else "FAIL", name, "W9 the hero is in a fight, only then an ally gets a bar", "fighters", fought)
        before = count(ALLIES)
        game.press("Combat/IA_Game_Combat_Cast", 4)
        seen, ends = 0, time.monotonic() + 12
        while time.monotonic() < ends and not seen:
            time.sleep(.5)
            seen = count(ALLIES)
        session.say(name, "creatures and IsSummon:", game.ask(WHO_IS)[:400])
        session.say("PASS" if seen > before else "FAIL", name, "W9 the library knows the summoned creature", f"allies {before} to {seen}")
        for n in range(6):
            time.sleep(1.5)
            game.still(f"bar{n}", 2560)
            session.say(name, "fighters", count(FIGHTERS), "allies", count(ALLIES))
        session.say("SEE", name, "W9 a green bar over the zombie:", folder / "bar0.webp", "to bar5.webp")
    finally:
        if folder.exists():
            session.stop(folder)


def guest(who):
    os.environ["KOMP_SUMMON_WHO"] = turn.WHO = who
    turn.mine()
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    walks.make()
    after = {walks.MODS / p.name: p.read_bytes() for p in (walks.WORK / "after").iterdir()}
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%H%M")
    for part, files in (("before", {}), ("after", after)):
        output = WORK / f"{part}_{stamp}.out"
        with swapped(files, WORK / "kept"):
            code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", f"{part}_{stamp}"]).returncode
            print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE) |fighters|IsSummon|Error|GONE", x)), "\nexit", code)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
