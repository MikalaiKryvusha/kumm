"""Operator-only checks before conversion, before both Plays and after recovery."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import time
import zipfile

from bound20 import BUILD as B, BINDING, RUN

WORK = Path.cwd().resolve()/".work"


def pin(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def archives():
    root = WORK/B["archives"]
    for file,h in zip(("previous.zip","current.zip"),BINDING["settings"],strict=True):
        path = root/file
        assert path.resolve(strict=True)==path and path.stat().st_nlink==1 and pin(path)==h, "settings changed"


def publish(dest, data, check):
    """Make only a closed, byte-verified decision visible. No replacement."""
    tmp = dest.with_name(dest.name+".prepare")
    assert not os.path.lexists(dest) and tmp.parent.resolve()==tmp.parent
    with tmp.open("xb") as stream:
        assert stream.write(data)==len(data)
        stream.flush()
        os.fsync(stream.fileno())
    assert tmp.read_bytes()==data
    check()
    os.link(tmp,dest)
    tmp.unlink()


def check_prefs(prefs, folder):
    """Match the extra game preferences to the independent, hash-bound current ZIP."""
    archives()
    with zipfile.ZipFile(WORK/B["archives"]/"current.zip") as z:
        manifest = json.loads(z.read("manifest.json"))
    assert manifest["recipe"] == B["catalog"]
    expected = {name:manifest["files"]["Game/"+name] for name in prefs.NAMES}
    for key,h in manifest["files"].items():
        if (key.startswith("Game/"+prefs.WIN+"MSPR/config/") and h is not None
                and key not in manifest["owned"]):
            expected[key[5:]] = h
    doc = folder/"prefs.json"
    assert doc.resolve(strict=True)==doc and doc.stat().st_nlink==1
    assert json.loads(doc.read_bytes())==dict(recipe=B["catalog"],rows=expected),"preferences inventory"
    for name,h in expected.items():
        path = folder/"files"/name
        if h is None:
            assert not os.path.lexists(path)
        else:
            assert path.resolve(strict=True)==path and path.stat().st_nlink==1 and pin(path)==h,"damaged preference"


def restore_prefs(prefs, side, current):
    folder = side/"prefs"
    current()
    prefs.closed()
    check_prefs(prefs,folder)
    changes = prefs.differ(folder)
    if not changes:
        return
    for name,_,_ in changes:
        target = prefs.GAME/name
        assert target.is_relative_to(prefs.GAME) and target.resolve()==target
        assert not os.path.lexists(str(target)+".prefs"),"existing restore staging"
        if os.path.lexists(target):
            assert target.is_file() and target.stat().st_nlink==1
    # Keep every changed or newly created preference before the reviewed replacement.
    retained = side/("prefs_after_"+str(time.time_ns()))
    assert prefs.keep(retained)==0 and not prefs.differ(retained)
    retained_rows = json.loads((retained/"prefs.json").read_bytes())["rows"]
    for name,_,after in changes:
        if after is not None:
            assert retained_rows[name]==after==pin(retained/"files"/name)
    current()
    check_prefs(prefs,folder)
    assert changes==prefs.differ(folder) and not prefs.differ(retained),"preference changed again"
    assert prefs.back(folder)==0,"preferences restore mismatch"


def verify(*,capture=False):
    import manual
    m = manual.m
    lease = m.lease()
    assert lease.startswith(b"BUSY kumm-pack15 ") and (" KOMP_"+RUN+" ").encode() in lease
    assert m.CAT==B["catalog"] and m.RECEIPT==B["receipt"]
    m.r.idle(None)
    assert not any(os.path.lexists(p) for p in (m.LOCK,m.COPY,m.GAME/"KrinikOblivionLauncher_0.6.0_debug.exe",
        m.GAME/"OblivionRemastered/Content/Paks/~mods/KrinikLogicStand39_P.pak",
        m.LOCK.parent/"save-guard/pending.json")) and not list((m.GAME/".komp").glob("*pending*"))
    assert pin(m.MAIN)==m.OLD and pin(m.ACT)==m.ACTION and pin(m.LAUNCH)==m.generate.LAUNCH.lower()
    assert pin(m.PACK/"catalog.json")==B["catalog"]
    assert pin(m.GAME/m.prefs.WIN/"OblivionRemastered-Win64-Shipping.exe")==B["game_sha"], "wrong exe"
    installed = [m.GAME/".komp"/name for name in ("installation.json","installation.copy.json")]
    copies = [WORK/B["receipts"]/p.name for p in installed]
    paths = installed+copies
    assert all(p.resolve(strict=True)==p and pin(p)==B["receipt"] for p in paths)
    assert len({(p.stat().st_dev,p.stat().st_ino) for p in paths})==4
    doc = json.loads(installed[0].read_bytes())
    assert (doc["recipeId"],doc["profile"],doc["language"],doc["voice"]) == (
        B["catalog"],"full","ru","SynthVoiceRu")
    assert len(doc["files"])==B["files"]
    for item in doc["files"]:
        path = m.GAME/item["path"]
        assert path.is_relative_to(m.GAME) and path.resolve(strict=True)==path
        assert pin(path)==item["sha256"],item["path"]
    archives()
    tool = WORK.parent/"testcases/tools/komp_settings_backup.py"
    assert pin(tool)==B["tools"][tool.name]
    for action in (("capture","verify") if capture else ("verify",)):
        subprocess.run([sys.executable,"-B","-I","-X","utf8",str(tool),action,"--who","kumm-pack15"],
                       check=True,creationflags=subprocess.CREATE_NO_WINDOW)
    archives()
    assert lease==m.lease()
    print("verified Full RU d20, 901 files, receipts, retained settings and lease",flush=True)
