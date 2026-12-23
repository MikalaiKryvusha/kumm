"""stand.py on a false mods folder, without the game: every way the pack's module could be lost or replaced. python -B test_stand.py <scratch folder>

@guard combat-stand
THREAT:         a run takes the pack's own module out of the game Nikolai plays, or leaves the probe in it
PROVED-AGAINST: a stand without the hash check, one that deletes the module with its own files, one that forgets the module aside
GAP:            the installed game itself, a full disk, two runs at once (the machine lock)
ON-REAL-PATH:   NOT YET
"""
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stand  # noqa: E402

PACK, OTHER, PROBE = b"module of the pack", b"another build", b"probe"


def world(base, module):
    shutil.rmtree(base, ignore_errors=True)
    out, mods = base / "out", base / "mods"
    out.mkdir(parents=True)
    mods.mkdir()
    (out / stand.PROBE).write_bytes(PROBE)
    (out / stand.MODULE).write_bytes(PACK)
    (mods / "MSPRQuickbar.dll").write_bytes(b"somebody else")
    if module:
        (mods / stand.MODULE).write_bytes(module)
    return out, mods


def files(folder):
    return {p.name: p.read_bytes() for p in folder.iterdir()}


def refused(call, *arguments):
    try:
        call(*arguments)
    except SystemExit as e:
        return str(e)
    return ""


def cases(base):
    result = {}
    for name, module, wanted, inside in (
            ("pack with the module, run", PACK, True, {stand.PROBE: PROBE, stand.MODULE: PACK}),
            ("pack with the module, control", PACK, False, {stand.PROBE: PROBE}),
            ("pack without it, run", None, True, {stand.PROBE: PROBE, stand.MODULE: PACK}),
            ("pack without it, control", None, False, {stand.PROBE: PROBE})):
        out, mods = world(base, module)
        before = files(mods)
        stand.install(out, mods, wanted)
        during = {n: b for n, b in files(mods).items() if n != "MSPRQuickbar.dll"}
        (mods / stand.SWITCH).write_bytes(b"")
        twice = refused(stand.install, out, mods, wanted)
        stand.remove(out, mods)
        result[name] = during == inside and bool(twice) and files(mods) == before and not (out / "aside" / stand.MODULE).exists()
    out, mods = world(base, OTHER)
    before = files(mods)
    result["another build in the pack is refused and stays"] = "another module" in refused(stand.install, out, mods, True) and files(mods) == before
    stand.install(out, mods, False)
    stand.remove(out, mods)
    result["another build comes back after a control"] = files(mods) == before
    # The machine stopped after the module had gone aside and before the probe was in.
    out, mods = world(base, PACK)
    before = files(mods)
    stand.install(out, mods, False)
    (mods / stand.PROBE).unlink()
    stand.remove(out, mods)
    result["a run that broke off is cleaned"] = files(mods) == before
    # Somebody installed a new pack while the module was aside.
    out, mods = world(base, PACK)
    stand.install(out, mods, False)
    (mods / stand.MODULE).write_bytes(OTHER)
    said = refused(stand.remove, out, mods)
    result["a new pack in between is not overwritten"] = "not the one" in said and (mods / stand.MODULE).read_bytes() == OTHER and (out / "aside" / stand.MODULE).exists()
    out, mods = world(base, PACK)
    result["remove without a run touches nothing"] = bool(refused(stand.remove, out, mods)) and files(mods)[stand.MODULE] == PACK
    shutil.rmtree(base, ignore_errors=True)
    return result


def broken(base):
    """Three wrong stands. Each has to fail at least one case."""
    source = (Path(stand.__file__)).read_text("utf-8")
    versions = {
        "no hash check": ("if module and packs and packs != digest(out / MODULE):", "if False:"),
        "takes the pack's module for its own": ("put = [PROBE] + ([MODULE] if module and not packs else [])", "put = [PROBE] + ([MODULE] if module else [])"),
        "forgets the module aside": ('    if done["aside"]:\n        if not', '    if False:\n        if not')}
    keep, caught = (stand.install, stand.remove), {}
    for name, (old, new) in versions.items():
        assert source.count(old) == 1, name
        space = {"__name__": "wrong", "__file__": stand.__file__}
        exec(compile(source.replace(old, new), name, "exec"), space)
        stand.install, stand.remove = space["install"], space["remove"]
        try:
            caught[name] = not all(cases(base).values())
        except (SystemExit, OSError):
            caught[name] = True
        finally:
            stand.install, stand.remove = keep
    return caught


if __name__ == "__main__":
    folder = Path(sys.argv[1]).resolve() / "stand_test"
    good, bad = cases(folder), broken(folder)
    shutil.rmtree(folder, ignore_errors=True)
    for name, ok in good.items():
        print("ok  " if ok else "FAIL", name)
    for name, ok in bad.items():
        print("ok  " if ok else "FAIL", "caught:", name)
    raise SystemExit(not (all(good.values()) and all(bad.values())))
