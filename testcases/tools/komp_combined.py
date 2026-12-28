"""S8 and S9 in TC_komp_switch_d9.md. Inspect d10 before an optional isolated installer run.

[TESTED: 2026-12-28 · both offline installer runs and table inspection, testcases/reports/2026-12-28_coord33.md]
Live payments remain separate.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import struct
import subprocess
import sys
import tempfile


TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import komp_switch_d9 as prior

# The earlier driver belongs to the immutable vault replay. Its dictionaries
# must still refer to the real d9 after loading the new combination.
WORK = prior.WORK
PACKS = dict(prior.PACKS, d10=WORK / "komp051/d10")
PINS = dict(prior.PINS, d10="bfe77fa6d4a94bad5016bb6d920a9e4c19a34fa577f8dbc16b8b106155e057b4")

ALTAR = "cda8c61a54313a769244942e7f1812a309746eb21ba8c23f1e0bd984fc12c45d"
KEY = "LOC_LE_KRAC1AD526A6B5480250"
ENDINGS = {
    "en": "Agni let me keep the key to the abandoned Chapel of Arkay. Reman helped so many people on the Waterfront. They will miss him.",
    "ru": "Агни оставила мне ключ от заброшенной часовни Аркея. Реман помогал многим жителям Портового района. Его будет всем не хватать.",
}


def payload(folder, item):
    sha = item["sha256"]
    assert len(sha) == 64 and item["source"] == "payload/" + sha
    data = (folder / item["source"]).read_bytes()
    assert len(data) == item["size"] and hashlib.sha256(data).hexdigest() == sha
    return data


def quest(reader, data):
    # Read the quest and both reply scripts from the finished plugin.
    name = reader["HEART"]
    records = reader["index"](data, name)
    fields = reader["F"]["fields"]
    log = records[name.lower(), 0x4772]
    ending = [(k, v) for k, v, _ in fields(log.body) if k in (b"INDX", b"CNAM")]
    assert ending[-2:] == [(b"INDX", struct.pack("<H", 100)), (b"CNAM", KEY.encode() + b"\0")]
    responses = set()
    for dial, reply in ((0x55E4, 0x6A67), (0x55E6, 0x55E7)):
        record = records[name.lower(), reply]
        parts = reader["fields"](record)
        assert reader["fields"](records[name.lower(), dial])[b"QSTI"] == parts[b"QSTI"]
        assert parts[b"QSTI"] == parts[b"SCRO"] == struct.pack("<I", 0x0D004772)
        assert parts[b"CTDA"] == bytes.fromhex("020000000000803f2f0000007347000d0000000000000000")
        assert parts[b"SCDA"] == struct.pack("<HHHcHcI", 0x1039, 10, 2, b"r", 1, b"n", 100)
        responses.update(v for k, v, _ in fields(record.body) if k == b"NAM1")
    assert len(responses) == 4


def verify(target):
    if not __debug__:
        raise RuntimeError("Run with checks enabled")
    old, new = PACKS["d9"], PACKS[target]
    for folder, pin in ((old, PINS["d9"]), (new, PINS[target])):
        assert prior.digest(folder / "catalog.json") == pin
    before, after = [json.loads((f / "catalog.json").read_bytes()) for f in (old, new)]
    assert {k: v for k, v in before.items() if k != "artifacts"} == {
        k: v for k, v in after.items() if k != "artifacts"}
    # Only definitions are imported. The reader needs these environment keys at load time.
    os.environ.update(BASE=str(PACKS["f17"]), GAME=str(WORK / "coord32/runtime"))
    reader = runpy.run_path(str(WORK / "ft_060_d6/tools/pack050/test_suburbs.py"))
    verified = set()
    for p in after["profiles"] + after["voiceVariants"]:
        tag = p["id"], p["language"], p["voice"]
        assert tag not in verified
        verified.add(tag)
        lang = p["language"]
        previous, current = [reader["B"]["items"](doc, p) for doc in (before, after)]
        assert previous.keys() == current.keys()
        if p["id"] == "fixed":
            assert previous == current
            continue
        dll, = [k for k in current if k.endswith("/KrinikOblivionMagicAltars.dll")]
        delta = {k for k in current if current[k] != previous[k]}
        assert delta == reader["S"]["WORDS"]["CHANGED"] | {dll}, (tag, delta)
        assert hashlib.sha256(payload(new, current[dll])).hexdigest() == ALTAR
        quest(reader, payload(new, current[reader["DATA"] + reader["HEART"]]))
        # Select this profile explicitly, including the alternate voice variants.
        original, revised = [
            reader["READ"](dict(doc, profiles=[p]), lambda item: payload(folder, item), lang)
            for doc, folder in ((before, old), (after, new))]
        assert original["ST_LogEntries"][KEY] != ENDINGS[lang]
        original["ST_LogEntries"][KEY] = ENDINGS[lang]
        assert original == revised, tag
        print(*tag, len(revised), "tables, two replies, one changed row:", revised["ST_LogEntries"][KEY])
    assert verified == {(e, lang, v) for e in ("full", "fixed") for lang in ENDINGS
                        for v in ("original", "SynthVoiceRu")}


def switch(lang):
    """Run the same C# transaction assertions against d8 and d10 on disposable files."""
    runtime = WORK / "team21/exe/game_1_512_105.exe"
    voiced = lang == "ru"
    choice = "SynthVoiceRu" if voiced else "original"
    sizes = []
    for version in ("d8", "d10"):
        catalog = PACKS[version] / "catalog.json"
        assert prior.digest(catalog) == PINS[version]
        doc = json.loads(catalog.read_bytes())
        assert prior.digest(runtime) == doc["executableSha256"]
        for edition in ("fixed", "full"):
            profile, = [p for p in doc["profiles"] + doc["voiceVariants"]
                        if (p["id"], p["language"], p["voice"]) == (edition, lang, choice)]
            items = [doc["artifacts"][k] for k in profile["artifacts"]]
            if voiced:
                # The C# stand verifies sharing on both roots and aborts below 122 GiB.
                assert max(i["size"] for i in items) < 1400 * 2**20
                items = [i for i in items if i["original"] is not None or i["size"] < 64*2**20
                         or "_MagicLoader/" in i["path"]]
            sizes.append(sum(i["size"] for i in items))
    reserve = (122 << 30) + max(sizes) + 2 * runtime.stat().st_size + (256 << 20) if voiced else (
        (120 << 30) + max(sizes) + max(sizes[::2]) + runtime.stat().st_size + (512 << 20))
    if shutil.disk_usage(WORK).free < reserve:
        raise RuntimeError("Insufficient space for this language")
    build = runpy.run_path(str(prior.PUBLIC / "KrinikOblivionLauncher/build.py"))
    with tempfile.TemporaryDirectory(dir=WORK/"tmp", prefix="switch10_") as folder:
        root = Path(folder)
        assert root.resolve() == root and root.parent == WORK / "tmp"
        (root / "fixture-only").touch()
        shutil.copyfile(runtime, root / "runtime.bin")
        env = dict(os.environ, TEMP=folder, TMP=folder, TMPDIR=folder, KRINIK_LAUNCHER_DRY="1",
                   KRINIK_LAUNCHER_STATE_DIR=str(root / "state"))
        exe = root / "SwitchD10.exe"
        subprocess.run([build["find_csc"](), "-nologo", "-langversion:latest", "-utf8output",
                        "-define:QUALITY159", "-main:SwitchD9", "-out:" + str(exe),
                        *["-r:" + str(build["FRAMEWORK_DIR"] / n) for n in build["REFERENCES"]],
                        *build["SOURCES"], TOOLS / "komp_switch_d9.cs"], cwd=root, env=env, check=True)
        subprocess.run([exe, root, PACKS["d8"], PACKS["d10"], lang, "full" if voiced else "fixed",
                        PINS["d8"], PINS["d10"], "altar" if voiced else "custom"],
                       cwd=root, env=env, check=True, timeout=900 if voiced else 360)
    assert not root.exists()
    print("CLEAN d8 to d10", lang)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=("d9", "d10"), help="d9 is the deliberate negative control")
    parser.add_argument("--switch", choices=("ru", "en"))
    args = parser.parse_args()
    verify(args.target)
    if args.switch:
        switch(args.switch)
