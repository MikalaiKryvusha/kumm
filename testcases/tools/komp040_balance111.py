"""Inspect both packaged Full variants and their cooked strings. No installed state changes."""
import hashlib
from pathlib import Path
import re
import runpy
import struct
import subprocess
import tempfile

lib = runpy.run_path(str(Path(__file__).with_name("komp040_world96.py")), run_name="testlib")
K, O, world = lib["K"], lib["O"], lib["world"]
load, edition, records = lib["load"], lib["edition"], lib["records"]
base = O / "_work/review106" / lib["stem"]
trial = O / "_work/balance111" / lib["stem"]
before, after = load(base/"catalog.json"), load(trial/"catalog.json")
plugins = ["BlessingsRework.esp", "UnlimitedShopInvestmentsUORP.esp", "aTruethief.esp"]
goals = [250, 500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 5000]
balance = runpy.run_path(str(O / "tools/pack040/balance111.py"))
review = runpy.run_path(str(O / "tools/pack040/review106.py"))


def source(n, sha, ext):
    path = O / "source" / f"{n}-{sha[:16]}.{ext}"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == sha
    return path


def amounts(rows, expected):
    d = dict(rows)
    code = d[b"SCDA"]
    assert struct.unpack_from("<I", d[b"SCHR"], 8)[0] == len(code)
    found = []
    refs = [int.from_bytes(v, "little") for k,v in rows if k == b"SCRO"]
    ops = lib["script_shape"](code)
    for position, (op, body) in enumerate(ops):
        if op not in (22, 24) or not body[4:].startswith(b" X\xbe\x10\x00\x00 "):
            continue
        assert struct.unpack_from("<H", body, 2)[0] == len(body)-4
        m = re.match(rb" X\xbe\x10\x00\x00 (\d+) >=", body[4:])
        amount = int(m[1])
        assert amount == expected[len(found)], (amount, expected[len(found)])
        index = goals.index(amount)
        found.append(amount)
        # Each successful branch must advance the original quest and stage.
        quest, stage = (0x1ee46, 25 + 10 * index) if len(expected) == 10 else (0x36334 + index - 6, 100)
        ref = refs.index(quest) + 1
        assert ops[position+1] == (0x1039, struct.pack("<HBHBI", 2, 0x72, ref, 0x6e, stage))
        assert [x >= amount for x in (expected[len(found)-1]-1, expected[len(found)-1])] == [False, True]
    assert found == expected, (found, expected)
    assert [int(x) for x in re.findall(rb"GetAmountSoldStolen\s*>=\s*(\d+)", d[b"SCTX"])] == expected


def check_gameplay(paths):
    rows = records(paths[plugins[2]])
    for fid, values in [(0x1ee42, goals), (0xc225, [3000]), (0x14703, [3500]),
                        (0x1482b, [4000]), (0x152f8, [5000])]:
        amounts(rows[fid], values)
    bad = [(k, v.replace(b" 250 >=", b" 251 >=") if k == b"SCDA" else v) for k,v in rows[0x1ee42]]
    try:
        amounts(bad, goals)
    except AssertionError:
        pass
    else:
        raise AssertionError("Corrupt fence threshold accepted")
    wrong_stage = [(k, v.replace(b"\x6e\x19\0\0\0", b"\x6e\x18\0\0\0") if k == b"SCDA" else v)
                   for k,v in rows[0x1ee42]]
    assert wrong_stage != rows[0x1ee42]
    try:
        amounts(wrong_stage, goals)
    except AssertionError:
        pass
    else:
        raise AssertionError("Corrupt packaged SetStage accepted")
    for fid, target in zip([0x34877,0x34e96,0x35dd9,0xa1b5,0x2de1,0x1ee3d], goals[:6], strict=True):
        cond, = [v for k,v in rows[fid] if k == b"CTDA" and world["u32"](v,8) == 190]
        threshold = struct.unpack_from("<f", cond, 4)[0]
        assert cond[0] == 128 and target-1 < threshold <= target and threshold == target
        assert b"LOC_AD_Dialogue_Notification_AmountFenced" in dict(rows[fid])[b"SCDA"]
    journal = [v[:-1].decode() for k,v in rows[0x1ee46] if k == b"CNAM"]
    assert journal == [f"LOC_LE_KR_Stolen_{s}" for s in range(20,120,5)]
    uorp = records(paths[world["UORP"]])
    shop = records(paths[plugins[1]])
    conds = lambda rs: [v for k,v in rs if k == b"CTDA"]
    assert conds(shop[0xaa28c]) == [v for v in conds(uorp[0xaa28c]) if world["u32"](v,8) != 305]
    assert [struct.unpack_from("<f", c,4)[0] for c in conds(shop[0xaa28c])[:2]] == [75,500]
    original = review["extract"](source,3200)
    for kind, fid in ((b"INFO",0xaa28c),(b"SCPT",0x10037df)):
        assert dict(shop[fid])[b"SCDA"] == dict(world["index"](original,kind)[fid])[b"SCDA"]
    assert dict(shop[0x1003eb3])[b"FULL"] == b"LOC_FN_KR_InvestToken\0"
    spells = records(paths[plugins[0]])
    effects = lambda rs: [(k,v) for k,v in rs if k in (b"EFIT",b"EFID")]
    upstream = world["index"](review["extract"](source,4428), b"SPEL")
    assert set(spells) == set(upstream) | {0} and len(upstream) == 23
    game = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
    main = world["index"](balance["group"](game/"AltarESPMain.esp", b"SPEL"), b"SPEL")
    for fid in upstream:
        prior = uorp.get(fid) or main[fid]
        original = [v for k,v in prior if k == b"EFIT"]
        new = [v for k,v in spells[fid] if k == b"EFIT"]
        donor = [v for k,v in upstream[fid] if k == b"EFIT"]
        normal = lambda rs: [(k,v) for k,v in rs if k not in (b"EFIT",b"EFID")]
        assert normal(prior) == normal(spells[fid])
        assert [v for k,v in spells[fid] if k == b"EFID"] == [v[:4] for v in new]
        expect_time, = {v[12:16] for v in donor if any(v[12:16])}
        grants_skill = fid in {0x6a8da, 0x6a8db, 0x6a8d9, 0x66cd6, 0x6a8dc}
        assert len(new) == len(original) + int(grants_skill)
        if len(new) > len(original):
            assert new[-1] == donor[-1] and new[-1][:4] == b"FOSK"
        for a,b in zip(original,new):
            assert (a[:4],a[8:12],a[16:]) == (b[:4],b[8:12],b[16:])
            assert b[12:16] == (expect_time if any(a[12:16]) else a[12:16])
            matches = [v for v in donor if v[:4]==a[:4] and v[20:]==a[20:]]
            expected = max([world["u32"](v,4) for v in matches+[a]])
            if fid == 0x177206 and a[:4]==b"FOAT": expected = 25
            if fid == 0x177204 and a[:4]==b"FOHE": expected = 100
            assert world["u32"](b,4) == expected, hex(fid)
    assert {i for i in upstream if effects(spells[i]) != effects(upstream[i])} == {
        0x17720a, 0x177206, 0x177204, 0x6a8da, 0x6a8dc, 0x6b69e, 0x6b6a1, 0x6b6a2}
    base_script = world["index"](balance["group"](game/"Oblivion.esm", b"SCPT"), b"SCPT")[0x1ee42]
    mutation = [(k,v.replace(b"\x6e\x19\0\0\0",b"\x6e\x18\0\0\0") if k==b"SCDA" else v) for k,v in base_script]
    assert mutation != base_script
    try:
        balance["thresholds"](world, 0x1ee42, mutation, balance["GOALS"])
    except ValueError as ex:
        assert "changed script" in str(ex)
    else:
        raise AssertionError("Corrupt stage operand accepted")
    return journal


if not __debug__:
    raise SystemExit("Assertions required")
import argparse
parser = argparse.ArgumentParser()
parser.add_argument("--installed", action="store_true")
installed = parser.parse_args().installed
if installed:
    game_root = Path("D:/Games/Oblivion/Oblivion_Remastered")
    receipt = load(game_root/".komp/installation.json")
    pin = receipt["recipeId"].lower()
    assert receipt["language"] in ("ru", "en")
    assert receipt["profile"] == "full" and re.fullmatch("[0-9a-f]{64}",pin)
    trial = O/"_work"/("menu125-"+pin[:12])/lib["stem"]
    assert hashlib.sha256((trial/"catalog.json").read_bytes()).hexdigest() == pin
    after = load(trial/"catalog.json")
for lang in ("en", "ru"):
    assert edition(before,"fixed",lang) == edition(after,"fixed",lang)
    profile, assets = edition(after, "full", lang)
    expected = edition(before, "full", lang)[0]["plugins"] + plugins
    if installed:
        assert profile["plugins"][:len(expected)] == expected
        assert all(profile["plugins"].count(n) == 1 for n in plugins)
        for n in plugins:
            rel, = [k for k in assets if k.endswith("/"+n)]
            digest = assets[rel]
            assert hashlib.sha256((trial/"payload"/digest).read_bytes()).hexdigest() == digest
            if lang == receipt["language"]:
                assert hashlib.sha256((game_root/rel).read_bytes()).hexdigest() == digest
    else:
        assert profile["plugins"] == expected
    paths = {Path(p).name:trial/"payload"/sha for p,sha in assets.items()}
    assert paths["Plugins.txt"].read_text("utf8").splitlines() == profile["plugins"]
    listing = paths[f"Krinik_Modified_111_{lang}.md"].read_text("utf8")
    assert listing.count("**Krinik Modified**") == 3
    for number, author in [(732,"LameJames"), (3200,"TheDaveNexus"), (4428,"Bob")]:
        line, = [l for l in listing.splitlines() if f"mods/{number})" in l]
        assert author in line and "**Krinik Modified**" in line
    journal = check_gameplay(paths)
    keys = {}
    for plugin in plugins[1:]:
        mod = load(paths[plugin[:-4] + "_" + lang + ".json"])
        assert mod["RequiresActivePlugin"] == [plugin]
        keys.update(mod["NewStrings"])
    assert len(keys) == 21
    for i, key in enumerate(journal):
        assert re.findall(r"\d+",keys[key]) == [str(goals[i//2])]
    with tempfile.TemporaryDirectory(dir=K/".work/tmp") as tmp:
        dst = Path(tmp)/"unpacked"
        subprocess.run([K.parent/"_tools/repak/repak.exe","unpack",paths["ML_LocRes_P.pak"],"-o",dst,"-q"],check=True)
        read = lib["strings"]
        read.__globals__["all_keys"] = keys
        actual = read(next(dst.rglob(lang + "/Game.locres")))
        assert actual == keys, (lang, list(keys.keys()-actual.keys())[:3])
    print(lang, len(assets), "files", len(profile["plugins"]), "plugins. All 21 resource strings match.")
print("PASS balance111 · spell effects, investment, fence thresholds, journal, negative control, Fixed parity")
