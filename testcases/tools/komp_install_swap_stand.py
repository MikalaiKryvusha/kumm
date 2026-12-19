"""Stand test for komp_install_swap and its two installers, on a copy of the owner's installed build.

Copies the live catalogue, receipt, both swapped files and the payloads they use into KUMM/.work/swap-stand, then runs:
  S1 kill install on the live state      -> already in place
  S2 logo --restore                      -> manager back, Kill stays one second (the judge's case, 19 December)
  S3 kill --restore                      -> Kill back to 0.4.0, manager stays restored
  S4 logo install, S5 kill install       -> the stand catalogue equals the live one byte for byte
  S6 a file that disagrees with its receipt -> refused, nothing written
After every step all receipt entries of the stand are re-hashed. The stand is deleted at the end.
Trigger: one manual run. Reads the live install, never writes it.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

LIVE = Path("D:/Games/Oblivion/Oblivion_Remastered")
STAND = Path("D:/work/ai_sandbox/KUMM/.work/swap-stand")
TOOLS = Path(__file__).resolve().parent
KILL = "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KillSlowMotion/Scripts/main.lua"
LOGO = "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionManager/Scripts/main.lua"
PACK = "Krinik_Oblivion_Mod_Pack_0_4_0"
PIN_KILL = "09a2423d00bc09bf5641a0517b40a0dc4a9a56a9f4740212565628a2e16867d2"


def sha(data):
    return hashlib.sha256(data).hexdigest()


CREATED = []


def copy(rel):
    (STAND / rel).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(LIVE / rel, STAND / rel)
    CREATED.append(STAND / rel)


def remove_stand():
    """Delete only the files this test copied, then the empty folders (no recursive delete, HOUSE_RULES)."""
    for f in CREATED:
        f.unlink(missing_ok=True)
    dirs = sorted({p for f in CREATED for p in f.parents if STAND in p.parents or p == STAND}, key=lambda p: -len(p.parts))
    for d in dirs:
        if d.exists() and not any(d.iterdir()):
            d.rmdir()
    return not STAND.exists()


def build():
    if STAND.exists():
        raise SystemExit("stand already exists: " + str(STAND))
    for rel in (PACK + "/catalog.json", ".komp/installation.json", KILL, LOGO):
        copy(rel)
    cat = json.loads((LIVE / PACK / "catalog.json").read_bytes())["artifacts"]
    old = json.loads(Path("D:/work/ai_sandbox/KUMM/.work/logo050/backup/catalog.json").read_bytes())["artifacts"]
    digests = {PIN_KILL}
    for arts in (cat, old):
        for lang in ("ru", "en"):
            for path in (KILL, LOGO):
                digests.add(arts["full-%s/%s" % (lang, path)]["sha256"].lower())
    for d in digests:
        copy(PACK + "/payload/" + d)


def run(*args):
    env = dict(os.environ, OBLIVION_GAME_DIR=str(STAND))
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", *[str(a) for a in args]], env=env, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def state():
    rec = json.loads((STAND / ".komp/installation.json").read_bytes())
    cat_bytes = (STAND / PACK / "catalog.json").read_bytes()
    bad = [f["path"] for f in rec["files"] if (STAND / f["path"]).exists() and sha((STAND / f["path"]).read_bytes()) != f["sha256"].lower()]
    arts = json.loads(cat_bytes)["artifacts"]
    files = {name: sha((STAND / path).read_bytes())[:8] for name, path in (("kill", KILL), ("logo", LOGO))}
    cats = {name: {lang: arts["full-%s/%s" % (lang, path)]["sha256"][:8] for lang in ("ru", "en")} for name, path in (("kill", KILL), ("logo", LOGO))}
    return {"recipe_ok": rec["recipeId"].lower() == sha(cat_bytes), "mismatch": bad, "files": files, "catalog": cats}


def main():
    live_cat = (LIVE / PACK / "catalog.json").read_bytes()
    live_logo = sha((LIVE / LOGO).read_bytes())[:8]
    build()
    results = []

    def step(name, expect, args, check):
        code, out = run(*args)
        st = state()
        ok = check(code, out, st) and st["recipe_ok"] and not st["mismatch"]
        results.append(ok)
        print(("PASS " if ok else "FAIL ") + name, "|", out.splitlines()[-1] if out else "", "|", st["files"], "|", expect)

    kill, logo = TOOLS / "komp_kill_install.py", TOOLS / "komp_logo_install.py"
    step("S1 kill install on live state", "already in place", [kill],
         lambda c, o, s: c == 0 and "already in place" in o and s["files"]["kill"] == "48e0a008")
    step("S2 logo --restore", "manager 03d4, kill stays 48e0", [logo, "--restore"],
         lambda c, o, s: c == 0 and s["files"] == {"kill": "48e0a008", "logo": "03d4c871"}
         and s["catalog"]["logo"] == {"ru": "03d4c871", "en": "930d6b9f"} and s["catalog"]["kill"]["en"] == "48e0a008")
    step("S3 kill --restore", "kill 09a2, manager stays 03d4", [kill, "--restore"],
         lambda c, o, s: c == 0 and s["files"] == {"kill": "09a2423d", "logo": "03d4c871"} and s["catalog"]["kill"]["en"] == "09a2423d")
    step("S4 logo install", "manager back to the 0.5.0 source", [logo],
         lambda c, o, s: c == 0 and s["files"]["logo"] == live_logo and s["files"]["kill"] == "09a2423d")
    step("S5 kill install", "stand catalogue equals live", [kill],
         lambda c, o, s: c == 0 and (STAND / PACK / "catalog.json").read_bytes() == live_cat)
    (STAND / KILL).write_bytes((STAND / KILL).read_bytes() + b"-- drift\n")
    before = (STAND / PACK / "catalog.json").read_bytes(), (STAND / ".komp/installation.json").read_bytes()
    code, out = run(kill, "--restore")
    after = (STAND / PACK / "catalog.json").read_bytes(), (STAND / ".komp/installation.json").read_bytes()
    ok = code != 0 and "differs" in out and before == after
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + "S6 drifted file refused, nothing written |", out.splitlines()[-1])
    print("stand removed" if remove_stand() else "stand left with unexpected files: " + str(STAND) + ";",
          sum(results), "of", len(results), "passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
