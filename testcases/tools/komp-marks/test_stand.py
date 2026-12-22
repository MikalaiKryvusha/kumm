"""stand.py on a small copy of the installation: install, a crash in the middle, remove, foreign files. test_stand.py <Scripts> <DLL>

The copy holds the real receipt rows and catalogue entries of six files. The real game is only read. [TESTED by its own run]
"""
import json
from pathlib import Path
import shutil
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stand  # noqa: E402

source, dll = sys.argv[1:]
real = {n: getattr(stand, n) for n in ("GAME", "PACK", "CATALOG", "RECEIPT", "SCRIPTS")}


def tree(root):
    return {p.relative_to(root).as_posix(): (stand.sha(p.read_bytes()), p.stat().st_mtime_ns) for p in root.rglob("*") if p.is_file()}


def expect(what, call, part=""):
    try:
        call()
    except (SystemExit, AssertionError, OSError) as e:
        assert part in str(e), f"{what}: {e}"
        print("refused ", what, "|", str(e)[:90])
    else:
        raise SystemExit("NOT REFUSED " + what)


with tempfile.TemporaryDirectory(dir=stand.ROOT / ".work/ssr_marks") as d:
    game = Path(d) / "game"
    for name, path in real.items():
        setattr(stand, name, game / path.relative_to(real["GAME"]))
    stand.WIN = stand.SCRIPTS.parents[3]
    stand.PLUGIN = stand.WIN / "OBSE/Plugins/KrinikOblivionSSRFix.dll"
    stand.BEFORE = Path(d) / "before"
    stand.closed = lambda: None
    receipt = json.loads(real["RECEIPT"].read_bytes())
    receipt["files"] = [r for r in receipt["files"] if "KrinikOblivionTweaks" in r["path"]]
    catalog = json.loads(real["CATALOG"].read_bytes())
    for row in receipt["files"]:
        target = game / row["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(real["GAME"] / row["path"], target)
    (stand.PACK / "payload").mkdir(parents=True)
    stand.PLUGIN.parent.mkdir(parents=True)
    stand.RECEIPT.parent.mkdir(parents=True)
    stand.CATALOG.write_bytes(json.dumps(catalog, ensure_ascii=False, indent=1).encode())
    receipt["recipeId"] = stand.sha(stand.CATALOG.read_bytes())
    stand.RECEIPT.write_bytes(json.dumps(receipt).encode())
    stand.RECIPE, stand.FILES = receipt["recipeId"][:12], len(receipt["files"])
    first = tree(game)

    stand.install(source, dll)
    now = tree(game)
    assert (stand.SCRIPTS / stand.NEW).exists() and stand.PLUGIN.exists() and len(now) == len(first) + 4
    assert json.loads(stand.RECEIPT.read_bytes())["recipeId"] != receipt["recipeId"]
    expect("a second install", lambda: stand.install(source, dll), "run remove first")
    (stand.PLUGIN.parent / "KrinikOblivionSSRFix.log").write_text("line")
    expect("remove before keep", stand.remove, "run keep first")
    (Path(d) / "run").mkdir()
    stand.keep(Path(d) / "run")
    stand.remove()
    assert tree(game) == first and not stand.BEFORE.exists(), "not back to the byte and time"
    print("pass     install, keep, remove: bytes and times are back")

    good, steps = stand.put, []

    def breaks(path, data, time=None):
        steps.append(path)
        if len(steps) == 5:
            raise OSError("disk full")
        good(path, data, time)
    stand.put = breaks
    expect("a crash in the middle", lambda: stand.install(source, dll), "disk full")
    stand.put = good
    assert tree(game) == first, "a crash leaves changes"
    print("pass     a crash in the middle leaves nothing")

    stand.install(source, "none")
    assert not stand.PLUGIN.exists()
    stand.remove()
    assert tree(game) == first
    print("pass     the control without the plugin")

    script = stand.SCRIPTS / "KrinikStatus.lua"
    body = script.read_bytes()
    script.write_bytes(body + b"-- edited")
    expect("a file that somebody has changed", lambda: stand.install(source, dll), "changed")
    script.write_bytes(body)
    stand.PLUGIN.write_bytes(b"other")
    expect("a plugin of another run", lambda: stand.install(source, dll), "already there")
print("OK")
