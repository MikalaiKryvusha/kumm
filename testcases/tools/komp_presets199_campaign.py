"""KOMP character presets test campaign (bug 199): create, export and cross-import heroes of every race and both sexes.

Owner, 19 December 2026 20:37: «потести, плиз, качественно, разные пола, рассы, прически, посоздавай тестовых,
поимпортируй, поэкспортируй». Runs through the KompScene remote with the bug 199 probes installed, on a new game in the
character editor. Every step is the player's path (the mod's buttons, the editor's own race list, body buttons, header
and «Случайная внешность»), every result is read back: the exported file against the hero, the imported hero against
the file (komp_preset_compare), the open page, and the mod's log line. Test files are named T<nn>_*; `--cleanup`
deletes exactly those it created. Trigger: one manual run.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, "D:/work/ai_sandbox/KUMM/testcases/tools/komp-scene")
import scene  # noqa: E402

GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
PRESETS = GAME / "ue4ss/Mods/KrinikOblivionCharacterSaver/Presets"
LOG = GAME / "ue4ss/UE4SS.log"
COMPARE = Path(__file__).resolve().parent / "komp_preset_compare.py"
RACES = ["Argonian", "Breton", "DarkElf", "HighElf", "Imperial", "Khajiit", "Nord", "Orc", "Redguard", "WoodElf"]
# (race index, sex) for the test heroes: every race, both sexes across the set.
SPECS = [(0, 0), (1, 1), (2, 0), (3, 1), (4, 1), (5, 1), (6, 0), (7, 0), (8, 1), (9, 0), (6, 1), (5, 0)]


def send(action, selector=""):
    reply = scene.send(action, selector)
    if "PROBE ERROR" in reply:
        raise RuntimeError(f"{action} {selector}: {reply}")
    return reply


def log_since(mark):
    data = LOG.read_bytes()[mark:].decode("utf-8", "replace")
    return [l for l in data.splitlines() if "KrinikOblivionCharacterSaver" in l]


def compare(path):
    line = send("kcspheno")
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(COMPARE), str(path), "-"], input=line, capture_output=True,
                       text=True, encoding="utf-8")
    return r.returncode == 0, r.stdout.strip()


def set_hero(race, sex):
    send("kcstab", "Раса")
    time.sleep(0.5)
    send("kcsitemclick", str(race))
    time.sleep(1)
    send("kcsbody", "B 1" if sex else "A 0")
    time.sleep(1)
    send("kcsrandom")
    time.sleep(1.5)


def export(name):
    send("kcstab", "Облики")
    time.sleep(0.5)
    send("kcsclick", "Экспорт")
    time.sleep(0.4)
    send("kcsclick", "Да")
    time.sleep(0.4)
    send("kcsname", name)
    send("kcsclick", "Сохранить")
    path = PRESETS / (name + ".json")
    for _ in range(40):
        if path.exists():
            break
        time.sleep(0.25)
    time.sleep(1)
    return path


def do_import(name):
    mark = LOG.stat().st_size
    send("kcstab", "Облики")
    time.sleep(0.5)
    send("kcsclick", name)
    time.sleep(0.4)
    send("kcsclick", "Импорт")
    time.sleep(0.4)
    send("kcsclick", "Да")
    for _ in range(40):
        lines = log_since(mark)
        if any("import completed" in l or "import failed" in l for l in lines):
            break
        time.sleep(0.25)
    time.sleep(1)
    return log_since(mark)


def main(argv):
    results = []
    if argv == ["--cleanup"]:
        for p in sorted(PRESETS.glob("T[0-9][0-9]_*.json")):
            p.unlink()
            print("deleted", p.name)
        return 0
    created = []
    for n, (race, sex) in enumerate(SPECS, 1):
        name = f"T{n:02d}_{RACES[race]}_{'F' if sex else 'M'}"
        set_hero(race, sex)
        path = export(name)
        if not path.exists():
            results.append((name, "export", False, "no file"))
            print("FAIL export", name, "no file")
            continue
        ok, text = compare(path)
        data = json.loads(path.read_bytes())
        hair = (data.get("Hair") or "").split(".")[-1]
        results.append((name, "export", ok, text))
        print(("PASS" if ok else "FAIL"), "export", name, "| hair", hair, "|", text.splitlines()[0])
        created.append((name, race, sex))
    # Cross import: each file is imported onto the hero left by the previous step, then onto a fresh other race and sex.
    for i, (name, race, sex) in enumerate(created):
        other = created[(i + 3) % len(created)]
        set_hero(other[1], other[2])
        lines = do_import(name)
        done = any(f"import completed {name}" in l for l in lines)
        page = send("kcspage")
        ok, text = compare(PRESETS / (name + ".json"))
        good = done and ok and "index=4" in page
        results.append((name, "import", good, text))
        print(("PASS" if good else "FAIL"), "import", name, "from", f"{RACES[other[1]]} {'F' if other[2] else 'M'}", "|",
              "completed" if done else "NOT completed", "|", page.split("OK ", 1)[-1], "|", text.splitlines()[0])
        if not good:
            for l in lines[-6:]:
                print("    log:", l.split("] ", 2)[-1][:160])
            for l in text.splitlines()[1:6]:
                print("   ", l)
    passed = sum(1 for r in results if r[2])
    print(f"{passed} of {len(results)} passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
