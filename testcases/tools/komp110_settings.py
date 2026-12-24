"""Compile the 0.4.1 launcher sources and run the transactional Quickbar checks in isolation."""
import os
import sys
from pathlib import Path
import runpy
import subprocess
import tempfile

base = Path(__file__).resolve().parents[2]
public = Path(os.environ["KOMP_LAUNCHER_TREE"]).resolve() if "KOMP_LAUNCHER_TREE" in os.environ else base / ".work" / os.environ.get("KOMP_TEST_TREE", "komp041") / "github"
build = runpy.run_path(str(public / "KrinikOblivionLauncher/build.py"))
with tempfile.TemporaryDirectory(dir=base / ".work/tmp") as tmp:
    root = Path(tmp)
    (root / "fixture-only").touch()
    variants = len(sys.argv) > 1
    entry = "VariantChecks" if variants else "SettingsChecks"
    exe = root / (entry + ".exe")
    env = dict(os.environ, TEMP=tmp, TMP=tmp, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(root / "state"))
    subprocess.run([build["find_csc"](), "-nologo", "-langversion:latest", "-utf8output",
                    *(["-define:QUALITY159"] if (public / "KrinikOblivionLauncher/KrinikOblivionInstance.cs").exists() else []),
                    "-main:" + entry, "-out:" + str(exe),
                    *["-r:" + str(build["FRAMEWORK_DIR"] / name) for name in build["REFERENCES"]],
                    *["-resource:" + str(p) + ",res." + p.name for p in build["RES_DIR"].glob("*") if p.is_file()],
                    *build["SOURCES"], Path(__file__).with_name("komp110_variants.cs" if variants else "komp110_settings.cs")], cwd=root, env=env, check=True)
    if variants:
        frames = base / ".work/launcher110-notes"
        frames.mkdir(exist_ok=True)
        env.update(KRINIK_LAUNCHER_FEED="http://127.0.0.1:1/", KRINIK_LAUNCHER_NOACTIVATE="1",
                   KRINIK_LAUNCHER_SNAPSHOT=str(root / "hidden.png") + ";144")
        command = [exe, root, Path(sys.argv[1]).resolve(), frames]
    else:
        command = [exe, root, public / "pack/update-rules.json"]
    subprocess.run(command, cwd=root, env=env, check=True, timeout=120)
