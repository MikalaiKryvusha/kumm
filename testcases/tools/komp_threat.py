"""How dangerous a dungeon is, KUMM bug 290: whom the hero meets in an easy and in a hard one, before and after the repair. Cases of
testcases/TC_komp_threat290.md. [TESTED: 2026-12-24 · testcases/reports/2026-12-24_komp046_threat.md]

  komp_threat.py guest <lock name>   inside the turn of a seat that holds that lock, a Full edition is installed, the game is closed: two starts on the hidden
                                     desktop, `before` with the installed plugins, `after` with the threat levels of tools/pack050/restore.py, then the installed
                                     files again, komp_swap.py. A pack that has the repair already gets the start `after` alone. About nine minutes

One save, a hero who has been in none of the three places. The level of the hero is set, he goes there by `coc`, and every creature the game has made itself is
named by its record. The levelled lists of the load order say what has to stand there, two of the three places leave nothing to chance:

  Veyond04, easy, hero of level 12        seven trolls of the third kind, TrollHard. With the level of the game the second kind, TrollMedium
  FortFacian02, hard, level 12            two skeleton heroes and a faded wraith as the boss. With the level of the game two dread zombies and a skeleton champion
  Vilverin03, easy, level 10              every second skeleton is a guardian, about four of ten. With the level of the game none
"""
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import komp_session as session  # noqa: E402
import turn  # noqa: E402
from komp_swap import swapped  # noqa: E402

WORK, WHO = KUMM / ".work/threat", os.environ.get("KOMP_THREAT_WHO", "kumm-threat")
turn.WHO = WHO
STEP = runpy.run_path(str(Path(os.environ.get("KOMP_THREAT_BRANCH", KUMM / ".work/ft_lua_thread")) / "tools/pack050/restore.py"))
DATA = turn.GAME / STEP["DATA"]
STOCK = ("oblivion.esm", "altarespmain.esp", "altardeluxe.esp", "knights.esp")
NAMES = {0x01BF4D: "TrollEasy", 0x01BF4E: "TrollMedium", 0x01CEC2: "TrollMedium", 0x01BF4F: "TrollHard", 0x01BF50: "TrollVeryHard", 0x033E70: "Ghost", 0x05D2BC: "GhostAncient",
         0x024DDB: "Skeleton", 0x084B1A: "Skeleton", 0x01E5F2: "SkeletonGuardian", 0x084B19: "SkeletonGuardian", 0x01E5F4: "SkeletonHero", 0x084B1B: "SkeletonHero",
         0x01E5EA: "SkeletonChampion", 0x084B1C: "SkeletonChampion", 0x01E5F3: "WraithFaded", 0x032656: "WraithFaded", **dict.fromkeys((0x09851B, 0x09F955, 0x09F956, 0x09F957), "ZombieDread")}
# (case, cell, level of the hero, who has to be there and who must not: before, after). A number is the least count.
PLACES = (
    ("D1 an easy ruin", "Veyond04", 12, ({"TrollHard": 5}, ("TrollMedium",)), ({"TrollMedium": 5}, ("TrollHard",))),
    ("D2 a hard fort", "FortFacian02", 12, ({"SkeletonHero": 1, "WraithFaded": 1}, ("ZombieDread", "SkeletonChampion")), ({"ZombieDread": 1, "SkeletonChampion": 1}, ())),
    ("D3 Vilverin", "Vilverin03", 10, ({"SkeletonGuardian": 1}, ()), ({"Skeleton": 5}, ("SkeletonGuardian", "SkeletonHero"))),
)
# The creatures the game has made itself, a number from FF on: record and health.
MADE = """
 local out={}
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local v=p.ActorValuesPairingComponent local o=v.ObjectRefComponent
   if valid(o) and o.FormIDInstance>=0xff000000 and valid(o.TESForm) then out[#out+1]=("%06x:%d"):format(o.TESForm.m_formID,v:GetIntModifiedActorValue(8)) end
  end
 end
 return "made "..table.concat(out," ")
"""


def installed():
    """{path: body with the threat levels} for the plugins that lie in the game now, empty when nothing is lost."""
    order = []
    for name in (x.strip() for x in (DATA / "Plugins.txt").read_text("utf-8-sig").splitlines()):
        path = DATA / name
        if name and name[0] != "#" and path.is_file():
            stock = name.lower() in STOCK or name.lower().startswith("dlc")
            order.append((name, name if stock else hashlib.sha256(path.read_bytes()).hexdigest(), path.read_bytes))
    bodies = {}
    for name, record, tag, new in STEP["lost"](order, {}).values():
        if tag == STEP["THREAT"]:
            bodies.setdefault(name, {})[record.start] = new
    return {DATA / name: STEP["FILE"]["rewrite"]((DATA / name).read_bytes(), records) for name, records in bodies.items()}


def inside(name):
    """On the hidden desktop."""
    from run import Run
    folder, language, after = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"], name.startswith("after")
    try:
        session.start(folder, WHO, turn.SAVES["full", language], language)
        run = Run(folder)
        run.g.ready()
        run.god(True)
        run.calm(True)

        def place(case, cell, level, *wanted):
            run.g.console(f"player.setlevel {level}")
            time.sleep(1)
            run.travel("coc " + cell)
            made = [x.split(":") for x in run.g.ask(MADE).split()[1:]]
            who = Counter(NAMES.get(int(form, 16) & 0xFFFFFF, form) for form, _ in made)
            there, never = wanted[after]
            health = {}
            for form, points in made:
                health.setdefault(NAMES.get(int(form, 16) & 0xFFFFFF, form), []).append(int(points))
            run.check(f"{name} {case}", all(who[x] >= n for x, n in there.items()) and not any(who[x] for x in never), cell, "hero", level, dict(who), "health", health)
            run.g.still(cell, 1280)
        for row in PLACES:
            run.case(row[0], lambda row=row: place(*row))
        session.say("RESULT", name, "FAILED: " + "; ".join(run.bad) if run.bad else "nothing failed")
    finally:
        if folder.exists():
            session.stop(folder)


def guest(who):
    os.environ["KOMP_THREAT_WHO"] = turn.WHO = who
    turn.mine()
    assert not session.running(), "a game is open"
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%H%M")

    def one(part):
        output = WORK / f"{part}_{stamp}.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", f"{part}_{stamp}"]).returncode
        print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|SEE|RESULT) |Error|GONE", x)), "\nexit", code, flush=True)

    files = installed()
    print("plugins without the levels:", *(p.name for p in files), flush=True)
    if files:
        one("before")
    with swapped(files, WORK / "kept"):
        one("after")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"guest": guest, "inside": inside, "installed": lambda: print(*((p.name, len(b)) for p, b in installed().items()))}
    if step not in steps:
        raise SystemExit(__doc__)
    steps[step](*rest)
