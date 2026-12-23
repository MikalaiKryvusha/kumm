"""First game run of KrinikOblivionDifficultySettings: run.py go|stop <run> <worktree of feature/difficulty-scale>. [NOT-TESTED]

go: lock kumm-difficulty, module, script and Russian menu archive in, the game through Play, one fire spell at one target
at seven places of the scale, then the game stays open for the menu cases D9 and D10 with the look input back on.
The places are sent as the game's own setting, the same command the menu sends.
blows.py beside it plays the enemy's blows, the restart and the English page.
stop: quit, saves back, every file out, the lock released.
"""
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "komp-combat")]
import komp_session as session  # noqa: E402

WHO, NAME = "kumm-difficulty", "KrinikOblivionDifficultySettings"
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered")
MODS, PAKS = GAME / "Binaries/Win64", GAME / "Content/Paks/~mods"
RUNS = HERE.parents[2] / ".work/difficulty191/runs"
# Stored number of the game -> place on the scale. 1.3 and 3.5 lie between two steps, the stock game would cut them.
PLACES = {2: 0, 0: -100, 1: -50, 1.3: -35, 3.5: 40, 4: 50, 5: 100}


def sources(tree, lang="ru"):
    tree = Path(tree)
    out = {MODS / f"MSPR/mods/{NAME}.dll": tree / f"_work/run1/{NAME}.dll",
           MODS / f"ue4ss/Mods/{NAME}/Scripts/main.lua": tree / f"github/mods/{NAME}/Scripts/main.lua"}
    out.update({PAKS / f"{NAME}_P{ext}": tree / f"_work/menu/{lang}/{NAME}_P{ext}" for ext in (".pak", ".utoc", ".ucas")})
    return out


def there(tree, lang):
    """Do the files of this language lie in the game?"""
    return all(t.exists() and t.read_bytes() == s.read_bytes() for t, s in sources(tree, lang).items())


def put(tree, lang="ru"):
    if session.running() or any(p.exists() for p in sources(tree, lang)) or (MODS / f"ue4ss/Mods/{NAME}").exists():
        raise SystemExit("the game runs or the module is there already")
    for target, source in sources(tree, lang).items():
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(source, target)
    (MODS / f"ue4ss/Mods/{NAME}/enabled.txt").write_bytes(b"")
    session.say("files in", len(sources(tree)) + 1)


def take(tree, lang="ru"):
    def digest(p):
        return hashlib.sha256(p.read_bytes()).hexdigest()
    for target, source in sources(tree, lang).items():
        if target.exists():
            if digest(target) != digest(source):
                raise SystemExit(f"not my file: {target}")
            target.unlink()
    folder = MODS / f"ue4ss/Mods/{NAME}"
    (folder / "enabled.txt").unlink(missing_ok=True)
    for empty in (folder / "Scripts", folder):
        if empty.exists():
            empty.rmdir()
    session.say("files out")


def damage(run):
    from cases import FIRE, Combat
    g = Combat(RUNS / run)
    g.ready_up()
    g.place()
    g.crouch("off")
    g.step(350)

    def health():
        return int(re.search(r"health=(\d+)", g.look()).group(1))
    middle, bad = None, 0
    for stored, place in PLACES.items():
        g.console(f"Altar.GameDamageDealtDifficulty {stored}")
        taken = []
        for _ in range(2):
            before = health()
            g.spell(FIRE)
            taken.append(before - health())
        hit = max(taken)
        middle = middle or hit
        want = middle * 2 ** (-place / 50)
        ok = hit > 0 and abs(hit - want) <= max(1.5, .03 * want)
        bad += not ok
        session.say("PASS" if ok else "FAIL", f"place {place:4}: health taken {taken}, expected {want:.1f}")
    g.console("Altar.GameDamageDealtDifficulty 2")
    g.ask("controller():SetIgnoreLookInput(false) return 'look input on'")
    session.say("damage", "PASS" if not bad else f"{bad} wrong", "· the game is open for the menu, end with: run.py stop")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("go", "stop"):
        raise SystemExit(__doc__)
    _, action, name, worktree = sys.argv
    if action == "go":
        with session.with_lock(WHO, "difficulty slider: damage and menu", 25):
            put(worktree)
            session.start(RUNS / name, WHO)
            damage(name)
    else:
        session.stop(RUNS / name)
        take(worktree)
        subprocess.run([*session.LOCK, "release", "--who", WHO], check=True)
