"""Plan 132, phase 1. Check the installed Full actor payload against both catalogues.
This guard targets the fixed-template wolf regression, not live automatic NPC stats.
"""
from collections import defaultdict
from pathlib import Path
import hashlib
import json
import os
import runpy
import struct

ROOT = Path(__file__).resolve().parents[2]
PACK = ROOT.parent / "OblivionRemastered"
GAME = Path(os.environ.get("OBLIVION_GAME_DIR", "D:/Games/Oblivion/Oblivion_Remastered"))
W = runpy.run_path(str(PACK / "tools/pack040/world96.py"))


def installed():
    receipt = json.loads((GAME / ".komp/installation.json").read_bytes())
    pin = receipt["recipeId"].lower()
    directory = PACK / "_work" / ("menu125-" + pin[:12]) / "Krinik_Oblivion_Mod_Pack_0_4_0"
    raw = (directory / "catalog.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != pin or receipt["profile"] != "full":
        raise ValueError("Check Full receipt and catalogue")
    catalog = json.loads(raw)
    for name in ("KrinikOblivionLevelingSystem.esp", "KrinikOblivionLevelingSystem.ini"):
        seen = set()
        for profile in catalog["profiles"]:
            rows = [catalog["artifacts"][k] for k in profile["artifacts"]]
            match = [r for r in rows if r["path"].endswith("/" + name)]
            if profile["id"] == "fixed":
                if match:
                    raise ValueError("Fixed includes actor generator")
                continue
            row, = match
            data = (GAME / row["path"]).read_bytes()
            if hashlib.sha256(data).hexdigest() != row["sha256"] or (directory / row["source"]).read_bytes() != data:
                raise ValueError(name)
            seen.add(profile["language"])
        if seen != {"ru", "en"}:
            raise ValueError(seen)
        print(name, hashlib.sha256(data).hexdigest())
        if name.endswith(".esp"):
            plugin = data
    return plugin, data.decode("utf-8-sig")


def inspect(plugin, mapping):
    expected = {}
    for kind in (b"CREA", b"NPC_"):
        types = defaultdict(dict)
        for fid, fields in W["index"](plugin, kind).items():
            record = dict(fields)
            key = record[b"EDID"].rstrip(b"\0").decode()
            role, suffix = key.rsplit("L", 1)
            level = struct.unpack_from("<h", record[b"ACBS"], 10)[0]
            if level != int(suffix) or level in types[role] or record[b"ACBS"][0] & 128:
                raise ValueError(key)
            types[role][level] = record[b"DATA"]
            key = fid & 0xFFFFFF
            if key in expected or not role.startswith("KOLS"):
                raise ValueError(f"Unexpected actor {fid:x}")
            name = role[4:]
            group = "creature" if kind == b"CREA" else "npc"
            expected[key] = f"/Game/Forms/actors/{group}/{name}.{name}"
        if len(types) < (24 if kind == b"CREA" else 88) or any(set(g) != set(range(1,125)) for g in types.values()):
            raise ValueError("Missing roles or levels in generated templates")
        same = sum(len(set(group.values())) == 1 for group in types.values())
        print(kind.decode(), len(types), "roles", sum(map(len, types.values())), "actors", same, "constant DATA")
        if kind == b"CREA":
            wolves = types["KOLSCreatureWolf"]
    entries = mapping.splitlines()
    actual = {}
    if entries[0] != "[Meshes]":
        raise ValueError("Expected Meshes section")
    for line in entries[1:]:
        key, value = line.split("=", 1)
        if int(key,16) in actual:
            raise ValueError(f"Duplicate SyncMap key {key}")
        actual[int(key,16)] = value
    if actual != expected:
        raise ValueError("SyncMap mismatch")
    hp = [struct.unpack_from("<H", wolves[n], 6)[0] for n in (9,37)]
    print("wolf template health L9/L37", *hp)
    if hp[1] <= hp[0]:
        raise ValueError("Bug 188: fixed wolf health does not grow from L9 to L37")


if __name__ == "__main__":
    inspect(*installed())
