"""Launcher 0.6.0, plan 85. Run the built EXE in an isolated game and observe the arguments in an actual child process."""
from pathlib import Path
import copy
import hashlib
import json
import runpy
import subprocess as sp
import sys
import tempfile

K = Path(__file__).resolve().parents[2]
TREE = K / ".work/launcher057/KrinikOblivionLauncher"
PACK = K / ".work/ft_047"
sys.argv = [str(Path(__file__).with_name("komp052_shared.py")), str(TREE)]
S = runpy.run_path(sys.argv[0])
BIN = "OblivionRemastered/Binaries/Win64/"
PROBE = BIN + "argument_probe.exe"
FIRST, OTHER = BIN + "OBSE/Plugins/Water.ini", BIN + "ue4ss/Mods/Example/Preset.ini"
S["FILES"].clear()
S["FILES"][PROBE] = (256, False)
REQUIRED = runpy.run_path(str(PACK / "github/pack/cumulative.py"))["required_operations"]
EXE = S["APP"]
SOURCE = PACK / "tools/pack050"
BUILD = runpy.run_path(str(SOURCE / "build.py"))


def edit(name, key, value, action="setIniOnce", path=FIRST):
    return dict(id=name, edition="full", operation=action, config=path, section="Options", key=key, value=value)


def exercise(root):
    csc = S["BUILD"]["find_csc"]()
    probe = root / "probe.cs"
    probe.write_text('class Probe { static void Main(string[] args) { System.IO.File.WriteAllLines("args.txt", args); } }')
    for src, name in [(Path(__file__).with_name("komp052_shared.cs"), "host"), (probe, "probe")]:
        sp.run([csc, "-nologo", "-langversion:latest", "-out:" + str(root / (name + ".exe")), src], cwd=root, check=True)
    s = S["Stand"](root, "app")
    first, other = s.game / FIRST, s.game / OTHER
    original = b"\xef\xbb\xbf[Options]\r\nQuality = 12 ; mine\r\nUser=5\r\n[Else]\r\nUser=100\r\n"
    s.put(FIRST, original)
    edits = [edit("water.first", "Quality", "2.5"), edit("keep", "User", "9", "defaultIni"),
             edit("add", "New", "on", "defaultIni", OTHER)]
    receipt = s.game / ".komp/installation.json"
    app_hash = S["digest"](EXE)

    def pack(version, flags=None, changes=None):
        folder = s.pack(version)
        catalog = folder / "catalog.json"
        doc = json.loads(catalog.read_bytes())
        row = doc["profiles"][0]
        row["launch"] = PROBE
        if flags is not None:
            row["launchArguments"] = flags
        if changes is not None:
            doc["configEdits"] = changes
        data = (root / "probe.exe").read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        doc["artifacts"]["0"].update(size=len(data), sha256=digest, source="payload/" + digest)
        (folder / "payload" / digest).write_bytes(data)
        catalog.write_text(json.dumps(doc), "utf8")
        return folder

    def play(expected):
        recorder = s.game / BIN / "args.txt"
        recorder.unlink(missing_ok=True)
        s.run("no-source-pack", "switches")
        assert recorder.read_text().splitlines() == expected
        recorder.unlink()

    # The published reader accepts optional flags. A newer launcher then adopts
    # the same catalogue without needing a new pack version.
    start = pack("0.4.6", ["-old"])
    old = K / ".work/updates/exe/0.5.6/KrinikOblivionLauncher_0.5.6.exe"
    sp.run([root / "host.exe", old, root, start, "install"], cwd=s.home, env=s.env, check=True, timeout=30)
    assert "launchArguments" not in json.loads(receipt.read_bytes())["launch"]
    play([])
    assert "clean False stage 0 backup 0" in s.run(start, "verify")
    assert "status installed" in s.run(start, "repair")
    assert "clean True" in s.run(start, "verify")
    play(["-old"])
    print("PASS 0.5.6 upgrade with an unchanged catalogue")
    target = pack("0.4.7", ["-notimeout"], edits)

    def transport(bundle, app, required, expected):
        details = dict(format=1, version="0.4.7", root="Krinik_Trial", files=[])
        if required is not None:
            details["requiredOperations"] = required
        run = sp.run([root / "host.exe", app, root, bundle, "transport", json.dumps(details)],
                     cwd=s.home, env=s.env, capture_output=True, timeout=30)
        assert run.returncode == expected, (required, run.returncode, run.stderr)
    transport(target, EXE, ["ini.v1"], 0)
    transport(target, EXE, [], 43)
    transport(target, EXE, None, 43)
    transport(start, EXE, ["ini.v1"], 43)
    transport(target, old, ["ini.v1"], 43)
    print("PASS required operations at both readers")

    assert REQUIRED(json.loads((target / "catalog.json").read_bytes())) == ["ini.v1"]
    # An ambiguous existing file cannot be silently rewritten.
    s.put(FIRST, original + b"[Options]\r\nUser=6\r\n")
    before = receipt.read_bytes()
    failure = sp.run([root / "host.exe", EXE, root, target, "install"], cwd=s.home, env=s.env, capture_output=True, timeout=30)
    assert failure.returncode == 42 and receipt.read_bytes() == before and not other.exists(), failure.stderr
    s.put(FIRST, original)
    print("PASS ambiguous existing file refused")
    assert "rolled back" in s.run(target, "install", FIRST)
    assert first.read_bytes() == original and not other.exists() and receipt.read_bytes() == before
    backup = receipt.with_name("installation.copy.json")
    assert backup.read_bytes() == before
    for checkpoint in (1, 2, 3):
        s.kill(target, checkpoint)
        assert first.read_bytes() == original.replace(b"12", b"2.5"), checkpoint
        assert other.exists() == (checkpoint >= 2), checkpoint
        assert (receipt.read_bytes() != before) == (checkpoint == 3), checkpoint
        assert "blocked" in s.run(target, "blocked")
        s.run(target, "recover")
        assert first.read_bytes() == original and not other.exists()
        assert receipt.read_bytes() == backup.read_bytes() == before
        play(["-old"])
        print("PASS killed installer, recovery and Play at checkpoint", checkpoint, flush=True)
    assert "status installed" in s.run(target, "install")
    assert receipt.read_bytes() == backup.read_bytes()
    assert first.read_bytes() == original.replace(b"12", b"2.5") and other.read_bytes() == b"[Options]\r\nNew=on\r\n"
    assert json.loads(receipt.read_bytes())["launch"]["launchArguments"] == ["-notimeout"]
    play(["-notimeout"])
    print("PASS old receipt, real child, two INIs, BOM, default, rollback and retry", flush=True)
    personal = first.read_bytes().replace(b"2.5", b"75")
    first.write_bytes(personal)
    words = ["-other" + str(i) for i in range(8)]
    b = pack("0.4.8", words, edits)
    assert "status installed" in s.run(b, "install")
    play(words)
    assert first.read_bytes() == personal
    print("PASS eight other switches and a player edit across update", flush=True)
    # Invalid switches in both receipts must never reach the child.
    for path in [receipt, receipt.with_name("installation.copy.json")]:
        damaged = json.loads(path.read_bytes())
        damaged["launch"]["launchArguments"] = ["-two words"]
        path.write_text(json.dumps(damaged), "utf8")
    assert "blocked" in s.run("no-source-pack", "blocked")
    print("PASS malformed receipts block Play")
    for path in [receipt, receipt.with_name("installation.copy.json")]:
        damaged = json.loads(path.read_bytes())
        damaged["launch"]["launchArguments"] = words
        path.write_text(json.dumps(damaged), "utf8")
    c = pack("0.4.9")
    p = c / "catalog.json"
    good = json.loads(p.read_bytes())
    for bad in [words + ["-ninth"], "-notimeout", ["-flag other"], ["-bad\n"], ["-a", "-A"], [3],
                edit("bad", "K", "x", path=BIN + "OBSE/Plugins/../escape.ini"),
                edit("bad", "K", "x", path=BIN + "ue4ss/Mods/CON/Preset.ini"),
                edit("bad", "K", "1\nK=2"), edit("bad", "K", "1", "unknown"), [edits[0], dict(edits[0], id="twice")]]:
        doc = copy.deepcopy(good)
        if isinstance(bad, dict) or bad and isinstance(bad[0], dict):
            doc["configEdits"] = bad if isinstance(bad, list) else [bad]
        else:
            doc["profiles"][0]["launchArguments"] = bad
        try:
            REQUIRED(doc)
            raise AssertionError(bad)
        except ValueError:
            pass
        p.write_text(json.dumps(doc))
        prev = receipt.read_bytes()
        run = sp.run([root / "host.exe", EXE, root, c, "install"], cwd=s.home, env=s.env, capture_output=True, timeout=30)
        assert run.returncode == 42 and receipt.read_bytes() == prev and first.read_bytes() == personal, (bad, run.stderr)
    print("PASS eleven invalid updates refused before changes on both sides", flush=True)
    p.write_text(json.dumps(good))
    assert "status installed" in s.run(c, "install")
    play([])
    s.run(c, "remove")
    assert not receipt.exists() and first.read_bytes() == personal and other.exists()
    # A legacy uninstall leaves the copy behind. A lost primary with the
    # installed files still present must instead retain the repair path.
    s.run(c, "install")
    sp.run([root / "host.exe", old, root, c, "remove"], cwd=s.home, env=s.env, check=True, timeout=30)
    assert not receipt.exists() and backup.exists()
    view = s.run(c, "recognize")
    assert "view Clean planner ready play False" in view, view
    s.put(PROBE, b"x" * (root / "probe.exe").stat().st_size)
    orphan = s.run(c, "recognize")
    print("foreign entry", orphan.strip(), flush=True)
    (s.game / PROBE).unlink()
    assert "status installed" in s.run(c, "install")
    receipt.unlink()
    view = s.run(c, "recognize")
    assert "view Krinik planner installed play True" in view, view
    assert "clean True" in s.run(c, "verify")
    copy_before = backup.read_bytes()
    for stop in (1, 2):
        s.kill(c, stop, remove=True)
        assert not (s.game / PROBE).exists() and backup.exists() == (stop == 1)
        assert "blocked" in s.run(c, "blocked")
        s.run(c, "recover")
        assert backup.read_bytes() == copy_before and not receipt.exists()
        assert "clean True" in s.run(c, "verify")
        play([])
        print("PASS removal interrupted with only the backup at step", stop)
    assert "view Clean planner ready play False" in orphan, orphan
    s.run(c, "remove")
    assert not backup.exists() and not receipt.exists()
    print("PASS 0.5.6 removal, reinstall, lost primary and removal by 0.6.0")
    assert S["digest"](EXE) == app_hash
    print("PASS removal of flags, uninstall preserves settings, same EXE", app_hash[:12])


if __name__ == "__main__":
    catalog = json.loads((K / ".work/trial047/f17/catalog.json").read_bytes())   # the published 0.5.0
    BUILD["instructions"](catalog)
    variants = BUILD["variants"](catalog)
    assert len(variants) == 8
    for v in variants:
        assert v.get("launchArguments", []) == (["-notimeout"] if v["id"] == "full" else [])
    assert REQUIRED(catalog) == ["mspr.quickbar.setBooleanOnce", "voiceVariants"]
    print("PASS 8 variants from the release catalogue")
    with tempfile.TemporaryDirectory(dir=K / ".work/tmp") as tmp:
        folder = Path(tmp).resolve()
        for v in variants:
            v["artifacts"] = [ref for ref in v["artifacts"] if not catalog["artifacts"][ref]["path"].endswith("MSPRQuickbar.dll")]
        path = folder / "catalog.json"
        check = runpy.run_path(str(PACK / "github/pack/cumulative.py"))["validate_catalog"]
        def validate():
            path.write_text(json.dumps(catalog), "utf8")
            files = [dict(path=a["source"], size=a["size"], sha256=a["sha256"]) for a in catalog["artifacts"].values()]
            files.append(dict(path=path.name, asset=path.name, size=path.stat().st_size, sha256=S["digest"](path)))
            check(folder, dict(version=catalog["release"], files=files))
        try:
            validate()
            raise AssertionError("Missing Quickbar plugin")
        except ValueError as e:
            assert "Quickbar" in str(e), e
        catalog["configEdits"] = [dict(edit("fixed", "Key", "1", "defaultIni", BIN + "OBSE/Plugins/COM0.ini"), edition="fixed")]
        validate()
        assert REQUIRED(catalog) == ["ini.v1", "voiceVariants"]
        print("PASS Fixed without Quickbar and Windows path rules")
        exercise(folder)
