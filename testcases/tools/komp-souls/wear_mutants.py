"""Broken versions of the wear of soul gems. Each one has to fail in komp_souls101.py, the sound source has to pass first. Plan 101.
[NOT-TESTED] Repaired on 23 December 2026, not run since: the run waits for Nikolai's word.

  PYTHONPATH=<pefile, unicorn> python wear_mutants.py <folder of feature/soul-wear> <game root> <new work folder>

Every version is compiled as the fixture beside the plugin from a copy of tools/, so the worktree is only read. The game is only read too.
"""
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

tree, game, work = (Path(x).resolve() for x in sys.argv[1:4])
SOURCE = tree / "github/mods/KrinikOblivionSmartSoulGems/main.cpp"
STAND = Path(__file__).resolve().parents[1] / "komp_souls101.py"
SOUND = "sound"
VERSIONS = {
    SOUND: ("", ""),
    "the star wears": ("if (object->id != star) load.wear += taken;", "load.wear += taken;"),
    "a gem never wears": ("if (object->id != star) load.wear += taken;", ""),
    "the weapon takes everything": ("std::min(whole, *charge)", "*charge"),
    "a soul goes over the worn capacity": ("capacity - load.wear - load.charge", "capacity - load.charge"),
    "an emptied gem keeps its born form": ("if (!load.charge && gem.born) {", "if (false) {"),
    "the text forgets the wear": ("scale.of[gem.capacity] - load.wear}", "scale.of[gem.capacity]}"),
}
source = SOURCE.read_text("utf-8")
# Before anything is compiled: a line that is gone from the source would leave the version sound.
for name, (old, new) in VERSIONS.items():
    assert name == SOUND or source.count(old) == 1, (name, source.count(old))
work.mkdir(parents=True)
wrong = 0
for number, (name, (old, new)) in enumerate(VERSIONS.items()):
    copy = work / str(number)
    # The build reads tools/pack050 and tools/pack040 and compiles in _work of its own tree.
    shutil.copytree(tree / "tools", copy / "tools", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(SOURCE.parent, copy / "github/mods" / SOURCE.parent.name)
    (copy / "_work").mkdir()
    if name != SOUND:
        (copy / "github/mods" / SOURCE.parent.name / "main.cpp").write_text(source.replace(old, new), "utf-8")
        # A broken version may leave a variable unused. It has to fail in the stand, not in the compiler.
        builder = copy / "tools/pack050/poison.py"
        flags = builder.read_text("utf-8")
        assert flags.count(" /W4 /WX ") == 1, "The compiler flags have moved"
        builder.write_text(flags.replace(" /W4 /WX ", " /W0 "), "utf-8")
    build = runpy.run_path(str(copy / "tools/pack050/souls.py"))["build"]
    out = copy / "dll"
    out.mkdir()
    for file, fixture in (("KrinikOblivionSmartSoulGems.dll", False), ("fixture.dll", True)):
        (out / file).write_bytes(build(game, fixture=fixture))
    done = subprocess.run([sys.executable, "-B", "-X", "utf8", str(STAND), str(out), "60"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    last = ((done.stdout + done.stderr).strip().splitlines() or ["no output"])[-1][:140]
    right = (done.returncode == 0) == (name == SOUND)
    wrong += not right
    print("ok   " if right else "WRONG", name, "|", last, flush=True)
    if name == SOUND and not right:
        # Every later failure would only repeat this one.
        raise SystemExit("The sound source fails, the broken versions prove nothing")
print("PASS" if not wrong else f"{wrong} wrong", len(VERSIONS) - 1, "broken versions")
raise SystemExit(bool(wrong))
