"""Break KrinikOblivionSmartSoulGems on purpose and see komp_souls101.py turn red. Plan 101.

Usage: PYTHONPATH=.work/poison255/python python komp_souls101_mutants.py <pack worktree> <scratch folder>
Every broken version is compiled as the fixture beside the unchanged shipped DLL. The sound source has to pass first.
"""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

NAME = "KrinikOblivionSmartSoulGems"
tree, scratch = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
mod = tree / "github/mods" / NAME
source = (mod / "main.cpp").read_text("utf8")
stand = Path(__file__).with_name("komp_souls101.py")
game = Path("D:/Games/Oblivion/Oblivion_Remastered")
MUTANTS = {
    "sound": ("", ""),
    "topping up is not first": ("if ((charge > 0) != (other.charge > 0)) return charge > 0;", ""),
    "black gems are not kept for people": ("if (black != other.black) return !black;", ""),
    "people go into any gem": ("|| (person && !gem.black)", ""),
    "a stack is changed as a whole": ("countOf(place.list) > 1", "false"),
    "the source of a split keeps its count": ("setCount(source, countOf(source) - 1);", ""),
    "entries of the stack are not copied": ("copyList(list, source);", ""),
    "a soul from the shop is forgotten": ("own ? chargeOf(scale, list, own) : born;", "own ? chargeOf(scale, list, own) : 0;"),
    "a gem from the shop counts as empty": ("offer({item, nullptr, born, capacity - born, gem.black});", "offer({item, nullptr, 0, capacity, gem.black});"),
    "the rest of the soul is dropped": ("rest -= poured;", "rest = 0;"),
    "size rounded up": ("while (size < 5 && of[size + 1] <= charge) ++size;", "while (size < 5 && of[size] < charge) ++size;"),
    "a stale field is trusted": ("if (scale.sizeFor(charge) == size) return charge;", "return charge;"),
    "a full gem keeps the field": ("else if (timeOf(list) > 0) removeTime(list);", "else setTime(list, static_cast<float>(charge));"),
    "charge from the size only": ("return chargeOf(Scale{}, list, size);", "return Scale{}.of[size];"),
    "odd settings are accepted": ("if (of[size] <= of[size - 1]) return false;", ""),
    "an empty item answers 0": (": -1;", ": 0;"),
    "one call site is forgotten": ("    {0x67b41b1, sizeOfItem, toZero}, {0x67b41b8, setting, same},", "    "),
    "altered code is accepted": ("if (image[call.place] != 0xe8 || distance != call.before - (call.place + 5)) return call.place;", ""),
    "the replaced function is not checked": ("if (fingerprint(image + board, image + boardEnd) != boardPrint) return board;", ""),
}


def compile_one(number, name, old, new):
    root = scratch / f"m{number}"
    if old and source.count(old) != 1:
        raise SystemExit(f"{name}: {source.count(old)} places")
    place = root / "github/mods" / NAME
    place.mkdir(parents=True)
    (root / "_work").mkdir()
    shutil.copytree(tree / "tools", root / "tools", ignore=shutil.ignore_patterns("__pycache__"))
    text = source.replace(old, new) if old else source
    if number and "/WX" in (root / "tools/pack050/poison.py").read_text("utf8"):
        builder = root / "tools/pack050/poison.py"
        builder.write_text(builder.read_text("utf8").replace(" /W4 /WX ", " /W0 "), "utf8")
    (place / "main.cpp").write_text(text, "utf8")
    out = root / "dll"
    out.mkdir()
    build = runpy.run_path(str(root / "tools/pack050/poison.py"))["build"]
    for file, fixture in ((NAME + ".dll", False), ("fixture.dll", True)):
        (out / file).write_bytes(build(game, fixture=fixture, name=NAME, macro="KOMP_FIXTURE"))
    run = subprocess.run([sys.executable, "-B", "-X", "utf8", str(stand), str(out), "150"], capture_output=True,
                         text=True, encoding="utf8", env=os.environ, timeout=200)
    last = (run.stdout + run.stderr).strip().splitlines()[-1][:110]
    return name, run.returncode, last


scratch.mkdir(parents=True)
with ThreadPoolExecutor(4) as pool:
    results = list(pool.map(lambda x: compile_one(x[0], x[1][0], *x[1][1]), enumerate(MUTANTS.items())))
bad = 0
for name, code, last in results:
    right = (code == 0) == (name == "sound")
    bad += not right
    print("ok  " if right else "MISS", name, "·", last)
print("PASS" if not bad else f"{bad} wrong", len(results) - 1, "broken versions")
raise SystemExit(bool(bad))
