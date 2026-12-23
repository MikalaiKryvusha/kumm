"""271. Break the rule of the item level on purpose, items.cpp has to turn red each time.

python -B -X utf8 testcases/tools/komp-scene/actor271/mutants.py
"""
from concurrent.futures import ThreadPoolExecutor
import shutil
import sys

import tests

THROW = "childLevel(mob.life.level,draw(100)) : 0;"
MUTANTS = {
    "item takes the level of its owner": (THROW, "(draw(100),mob.life.level) : 0;"),
    "rounded down": (THROW, "std::max(1u,mob.life.level*draw(100)/80u) : 0;"),
    "an open row may give nothing": ("if (nested && begin!=list.choices.end()) tier=std::max(tier,begin->minimum);", "(void)nested;"),
}


def trial(job):
    number, name, env = job
    old, new = MUTANTS[name]
    folder = tests.ROOT/".work/creatures/tests/mutants"/str(number)
    folder.mkdir(parents=True, exist_ok=True)
    for file in tests.MODULE.glob("*.hpp"):
        shutil.copyfile(file, folder/file.name)
    text = (folder/"mob_init.hpp").read_text("utf-8")
    if text.count(old) != 1:
        return name, "DOES NOT APPLY"
    (folder/"mob_init.hpp").write_text(text.replace(old, new), "utf-8")
    _, code, output = tests.trial("items", env, folder, folder)
    last = [x for x in output.splitlines() if x.startswith("FAIL")]
    return name, "red, "+last[0] if code and last else "NOT SEEN "+output[-300:]


if __name__ == "__main__":
    env = tests.environment()
    with ThreadPoolExecutor(3) as pool:
        results = list(pool.map(trial, [(i, n, env) for i, n in enumerate(MUTANTS)]))
    for name, verdict in results:
        print(f"{name}: {verdict}")
    sys.exit(any(not v.startswith("red") for _, v in results))
