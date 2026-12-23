"""stand.py on a false mods folder, without the game: every way the pack's modules could be lost or replaced. python -B test_stand.py <scratch folder>

@guard combat-stand
THREAT:         a run takes the pack's own modules out of the game Nikolai plays, or leaves the probe in it
PROVED-AGAINST: a stand without the hash check, one that deletes the pack's module with its own files, one that forgets the modules aside
GAP:            the installed game itself, a full disk, two runs at once (the machine lock)
ON-REAL-PATH:   NOT YET
"""
from pathlib import Path
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stand  # noqa: E402

C, S, P = stand.COMBAT, stand.STEALTH, stand.PROBE
OWN = {C: b"combat of the stand", S: b"stealth of the stand", P: b"probe"}
OLD = b"another build"


def world(base, pack):
    shutil.rmtree(base, ignore_errors=True)
    out, mods = base / "out", base / "mods"
    mods.mkdir(parents=True)
    for name, body in OWN.items():
        stand.made(out, name).parent.mkdir(parents=True, exist_ok=True)
        stand.made(out, name).write_bytes(body)
    (mods / "MSPRQuickbar.dll").write_bytes(b"somebody else")
    for name, body in pack.items():
        (mods / name).write_bytes(body)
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
    both, one, none = {C: OWN[C], S: OWN[S]}, {C: OLD}, {}
    # the pack, the command, what has to run
    rows = (("both in the pack", both, "install", {C: OWN[C], S: OWN[S]}), ("both in the pack", both, "control", {}), ("both in the pack", both, "combat", {C: OWN[C]}),
            ("both in the pack", both, "stealth", {S: OWN[S]}), ("nothing in the pack", none, "install", {C: OWN[C], S: OWN[S]}), ("nothing in the pack", none, "control", {}),
            ("an old Combat alone", one, "newer", {C: OWN[C], S: OWN[S]}), ("an old Combat alone", one, "stealth", {S: OWN[S]}), ("an old Combat alone", one, "control", {}))
    for name, pack, way, inside in rows:
        out, mods = world(base, pack)
        before = files(mods)
        stand.install(out, mods, *stand.WAYS[way])
        during = {n: b for n, b in files(mods).items() if n != "MSPRQuickbar.dll"}
        (mods / stand.SWITCH).write_bytes(b"")
        twice = refused(stand.install, out, mods, *stand.WAYS[way])
        stand.remove(out, mods)
        result[f"{name}, {way}"] = during == {P: OWN[P], **inside} and bool(twice) and files(mods) == before and not any((out / "aside").glob("*"))
    out, mods = world(base, one)
    before = files(mods)
    result["another build in the pack is refused and stays"] = "another module" in refused(stand.install, out, mods, *stand.WAYS["install"]) and files(mods) == before
    # The machine stopped after the modules had gone aside and before the probe was in, or with only one of them gone.
    for broken_off in ((P,), (P, C), (P, S), (P, C, S)):
        out, mods = world(base, both)
        before = files(mods)
        stand.install(out, mods, *stand.WAYS["control"])
        (mods / P).unlink()
        for m in broken_off[1:]:
            shutil.copy2(out / "aside" / m, mods / m)
        stand.remove(out, mods)
        result[f"a run that broke off is cleaned, {len(broken_off) - 1} of the pack's still there"] = files(mods) == before
    # Somebody installed a new pack while the modules were aside.
    out, mods = world(base, both)
    stand.install(out, mods, *stand.WAYS["control"])
    (mods / S).write_bytes(OLD)
    said = refused(stand.remove, out, mods)
    result["a new pack in between is not overwritten"] = "not my files" in said and (mods / S).read_bytes() == OLD and (out / "aside" / S).exists()
    out, mods = world(base, both)
    result["remove without a run touches nothing"] = bool(refused(stand.remove, out, mods)) and files(mods)[C] == OWN[C]
    shutil.rmtree(base, ignore_errors=True)
    return result


def broken(base):
    """Three wrong stands. Each has to fail at least one case."""
    source = Path(stand.__file__).read_text("utf-8")
    versions = {
        "no hash check": ("if other and not newer:", "if False:"),
        "takes the pack's module for its own": ("put = {m: h for m, h in own.items() if packs.get(m) != h}", "put = dict(own)"),
        "forgets the modules aside": ("        if not (mods / m).exists():\n            copied(aside / m, mods / m)\n", "        if not (mods / m).exists():\n            continue\n")}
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
