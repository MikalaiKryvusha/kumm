"""komp_dev_files.py on a small copy of the installation: test_stand.py <Scripts> <DLL>

Install, a crash in the middle, return, foreign files. The copy holds the real receipt rows and catalogue entries of six
files, the real game is only read. The files are those of the marks run, so its own install() is part of the test.
"""
import json
from pathlib import Path
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import komp_dev_files as files  # noqa: E402
import run  # noqa: E402

source, dll = sys.argv[1:]
PATHS = ("GAME", "WIN", "TWEAKS", "PLUGINS", "PACK", "CATALOG", "RECEIPT")
real = {n: getattr(files, n) for n in PATHS}


def tree(root):
    return {p.relative_to(root).as_posix(): (files.sha(p.read_bytes()), p.stat().st_mtime_ns) for p in root.rglob("*") if p.is_file()}


def expect(what, call, part):
    try:
        call()
    except (SystemExit, AssertionError, OSError) as e:
        assert part in str(e), f"{what}: {e}"
        print("refused ", what, "|", str(e)[:90])
    else:
        raise SystemExit("NOT REFUSED " + what)


with tempfile.TemporaryDirectory(dir=HERE.parents[2] / ".work") as d:
    game = Path(d) / "game"
    for name, path in real.items():
        setattr(files, name, game / path.relative_to(real["GAME"]))
    files.COPIES = Path(d) / "copies"
    files.closed = lambda: None
    receipt = json.loads(real["RECEIPT"].read_bytes())
    receipt["files"] = [r for r in receipt["files"] if "KrinikOblivionTweaks" in r["path"]]
    for row in receipt["files"]:
        target = game / row["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(real["GAME"] / row["path"], target)
    for folder in (files.PACK / "payload", files.PLUGINS, files.RECEIPT.parent, Path(d) / "run"):
        folder.mkdir(parents=True)
    files.CATALOG.write_bytes(json.dumps(json.loads(real["CATALOG"].read_bytes()), ensure_ascii=False, indent=1).encode())
    receipt["recipeId"] = files.sha(files.CATALOG.read_bytes())
    files.RECEIPT.write_bytes(json.dumps(receipt).encode())
    files.RECIPE, files.FILES = receipt["recipeId"][:12], len(receipt["files"])
    first = tree(game)

    run.install(source, dll)
    assert (files.TWEAKS / run.NEW).exists() and (files.PLUGINS / run.PLUGIN).exists() and len(tree(game)) == len(first) + 4
    assert json.loads(files.RECEIPT.read_bytes())["recipeId"] != receipt["recipeId"]
    expect("a second install", lambda: run.install(source, dll), "run remove first")
    (files.PLUGINS / "KrinikOblivionSSRFix.log").write_text("line")
    run.remove(Path(d) / "run")
    assert (Path(d) / "run/KrinikOblivionSSRFix.log").exists() and not list((Path(d) / "run").glob("*.dll"))
    assert tree(game) == first and not list(files.COPIES.iterdir()), "not back to the byte and time"
    print("pass     install and remove: bytes and times are back, the plugin's log is kept")

    good, steps = files.put, []

    def breaks(path, data, time=None):
        steps.append(path)
        if len(steps) == 5:
            raise OSError("disk full")
        good(path, data, time)
    files.put = breaks
    expect("a crash in the middle", lambda: run.install(source, dll), "disk full")
    files.put = good
    assert tree(game) == first, "a crash leaves changes"
    print("pass     a crash in the middle leaves nothing")

    run.install(source, "none")
    assert not (files.PLUGINS / run.PLUGIN).exists()
    run.remove(Path(d) / "run")
    assert tree(game) == first
    print("pass     the control without the plugin")

    script = files.TWEAKS / "KrinikStatus.lua"
    body = script.read_bytes()
    script.write_bytes(body + b"-- edited")
    expect("a file that somebody has changed", lambda: run.install(source, dll), "changed")
    script.write_bytes(body)
    (files.PLUGINS / run.PLUGIN).write_bytes(b"other")
    expect("a plugin of another run", lambda: run.install(source, dll), "already there")
    expect("a file outside of the pack", lambda: files.install("x", {files.PLUGINS / run.PLUGIN: b"y"}, {}), "not files of the pack")
print("OK")
