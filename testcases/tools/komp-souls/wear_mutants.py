"""Broken versions of the wear of soul gems. Each one has to fail in komp_souls101.py. Plan 101.
[NOT-TESTED] It has not run yet: the build also needs tools/pack040, which this script does not copy. STATUS.md, handover of the seat souls.

  PYTHONPATH=<pefile, unicorn> python wear_mutants.py <folder of feature/soul-wear> <game root> <empty work folder>
"""
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

tree, game, work = (Path(x).resolve() for x in sys.argv[1:4])
SOURCE = tree / "github/mods/KrinikOblivionSmartSoulGems/main.cpp"
STAND = Path(__file__).resolve().parents[1] / "komp_souls101.py"
BROKEN = {
    "the star wears": ("if (object->id != star) load.wear += taken;", "load.wear += taken;"),
    "a gem never wears": ("if (object->id != star) load.wear += taken;", ""),
    "the weapon takes everything": ("std::min(whole, *charge)", "*charge"),
    "a soul goes over the worn capacity": ("capacity - load.wear - load.charge", "capacity - load.charge"),
    "an emptied gem keeps its born form": ("if (!load.charge && gem.born) {", "if (false) {"),
    "the text forgets the wear": ("scale.of[gem.capacity] - load.wear}", "scale.of[gem.capacity]}"),
}
source, alive = SOURCE.read_bytes(), []
for number, (name, (old, new)) in enumerate(BROKEN.items()):
    text = source.decode("utf-8")
    assert text.count(old) == 1, (name, text.count(old))
    copy = work / str(number)
    shutil.copytree(tree / "tools/pack050", copy / "tools/pack050", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(SOURCE.parent, copy / "github/mods" / SOURCE.parent.name)
    (copy / "github/mods" / SOURCE.parent.name / "main.cpp").write_bytes(text.replace(old, new).encode("utf-8"))
    build = runpy.run_path(str(copy / "tools/pack050/souls.py"))["build"]
    out = copy / "dll"
    out.mkdir()
    for file, fixture in (("KrinikOblivionSmartSoulGems.dll", False), ("fixture.dll", True)):
        (out / file).write_bytes(build(game, fixture=fixture))
    done = subprocess.run([sys.executable, "-B", "-X", "utf8", str(STAND), str(out), "60"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    caught = done.returncode != 0
    print("caught" if caught else "ALIVE ", name, "|", done.stderr.strip().splitlines()[-1][:140] if caught else "", flush=True)
    if not caught:
        alive.append(name)
raise SystemExit(1 if alive else 0)
