"""270. Break the decision on purpose. Every broken version has to turn red.

python -B -X utf8 testcases/tools/komp-scene/actor270/mutants.py <folder with registration.hpp>
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MUTANTS = {
    # name: (text in registration.hpp, replacement)
    "destroyed without an order": ("if (phase_!=Phase::destroying || !seen.settled) return Step::reconcile;",
                                   "if (!seen.settled) return Step::reconcile;"),
    "open reply taken as done": ("if (phase_!=Phase::destroying || !seen.settled) return Step::reconcile;",
                                 "if (phase_!=Phase::destroying) return Step::reconcile;"),
    "foreign map entry ignored": ("if ((!present && seen.map!=Membership::missing) ||",
                                  "if ("),
    "stale owner accepted": ("if (seen.body!=Membership::owned || seen.actual!=binding_) return Step::reconcile;",
                             "if (seen.body!=Membership::owned) return Step::reconcile;"),
    "cancellation forgotten": ("cancelling_ |= cancel;", "cancelling_ = cancel;"),
    "second node added": ("phase_=Phase::registered;\n            return Step::registered;",
                          "return Step::addProcess;"),
}


def trial(item):
    number, (name, (old, new)) = item
    source = Path(sys.argv[1])
    folder = ROOT/".work/creatures/mutants"/str(number)
    folder.mkdir(parents=True, exist_ok=True)
    for file in source.glob("*.hpp"):
        shutil.copyfile(file, folder/file.name)
    text = (source/"registration.hpp").read_text("utf-8").replace("\r\n", "\n")
    if text.count(old) != 1:
        return name, "MUTANT DOES NOT APPLY"
    (folder/"registration.hpp").write_bytes(text.replace(old, new).encode("utf-8"))
    exe = folder/"registry.exe"
    build = subprocess.run(["cmd.exe", "/d", "/c", str(HERE/"build.cmd"), str(folder), str(exe)],
                           cwd=ROOT, capture_output=True, text=True, errors="replace")
    if not exe.exists():
        return name, "DOES NOT BUILD "+build.stdout[-300:]
    offline = "red" if build.returncode else "green"
    stand = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE/"undo.py"), str(exe)],
                           cwd=ROOT, capture_output=True, text=True, errors="replace")
    where = next((x for x in stand.stdout.splitlines() if x.startswith("FAIL")), "")
    return name, f"cases {offline}, stand {'red' if stand.returncode else 'green'} {where}"


if __name__ == "__main__":
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(trial, enumerate(MUTANTS.items())))
    for name, verdict in results:
        print(f"{name}: {verdict}")
    survived = [n for n, v in results if "red" not in v]
    print("SURVIVED" if survived else "ALL BROKEN VERSIONS SEEN", survived or len(results))
    sys.exit(bool(survived))
