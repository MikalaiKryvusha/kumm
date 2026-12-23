"""271. Build and run the offline tests of the creature manager side by side.

python -B -X utf8 testcases/tools/komp-scene/actor271/tests.py [items population handoff ...]
The module comes from the feature branch while it exists, else from the pack.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MOD = "github/mods/KrinikOblivionNPCManager"
BRANCH = ROOT/".work/ft_creature_generator"/MOD
MODULE = BRANCH if BRANCH.exists() else ROOT.parent/"OblivionRemastered"/MOD
CATALOGUE = ROOT/".work/komp112/actor263"  # compiled inputs of the archers trial
OUT = ROOT/".work/creatures/tests"
VCVARS = "C:/Program Files/Microsoft Visual Studio/2022/Community/VC/Auxiliary/Build/vcvars64.bat"
FULL = ["/DKOMP_SCHOOLS", "/DKOMP_ARCHERS"]
TESTS = {
    "items": (HERE/"items.cpp", []),
    "population": (HERE.parent/"actor252/population.cpp", FULL),
    "handoff": (HERE.parent/"actor265/handoff.cpp", FULL),
}


def environment():
    text = subprocess.run(f'cmd.exe /d /s /c ""{VCVARS}" >nul 2>nul && set"', capture_output=True, text=True,
                          errors="replace", check=True).stdout
    env = dict(line.split("=", 1) for line in text.splitlines() if "=" in line and not line.startswith("="))
    env["VSLANG"] = "1033"
    env["TEMP"] = env["TMP"] = str(ROOT/".work/tmp")
    return env


def trial(name, env, module=MODULE, out=OUT):
    source, switches = TESTS[name]
    out.mkdir(parents=True, exist_ok=True)
    exe = out/(name+".exe")
    exe.unlink(missing_ok=True)
    build = subprocess.run(["cl.exe", "/nologo", "/std:c++20", "/utf-8", "/EHsc", "/O2", "/MD", "/W4", "/WX", *switches,
                            f"/I{module}", f"/I{CATALOGUE}", f"/Fo{out/(name+'.obj')}", f"/Fe:{exe}", str(source),
                            "/link", "/Brepro"], cwd=ROOT, env=env, capture_output=True, text=True, errors="replace",
                           executable=next(str(Path(p)/"cl.exe") for p in env["Path" if "Path" in env else "PATH"].split(os.pathsep)
                                           if (Path(p)/"cl.exe").exists()))
    if build.returncode:
        return name, 1, "BUILD\n"+build.stdout[-1500:]
    began = time.time()
    done = subprocess.run([str(exe)], cwd=ROOT, capture_output=True, text=True, errors="replace", timeout=90)
    return name, done.returncode, f"{(done.stdout+done.stderr).strip()[-1800:]}\n({time.time()-began:.1f} s)"


if __name__ == "__main__":
    names = sys.argv[1:] or list(TESTS)
    env = environment()
    with ThreadPoolExecutor(3) as pool:
        results = list(pool.map(lambda n: trial(n, env), names))
    for name, code, text in results:
        print(f"== {name}: {'PASS' if not code else 'RED'}\n{text}")
    sys.exit(any(code for _, code, _ in results))
