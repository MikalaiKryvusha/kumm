"""Plan 132, phase 1. Check the installed Full actor payload against both catalogues.
Check the native calculation inputs. Actual HP requires the paired game test.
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
    spells = W["index"](plugin, b"SPEL")
    linked = set()
    anchors = runpy.run_path(str(Path(__file__).with_name("komp040_curve206.py")))["ANCHORS"]
    for kind in (b"CREA", b"NPC_"):
        types = defaultdict(dict)
        group_rows = W["index"](plugin, kind)
        creature_data = {dict(rows)[b"EDID"]:dict(rows)[b"DATA"] for rows in group_rows.values()} if kind==b"CREA" else {}
        for fid, fields in group_rows.items():
            record = dict(fields)
            key = record[b"EDID"].rstrip(b"\0").decode()
            role, suffix = key.rsplit("L", 1)
            acbs = record[b"ACBS"]
            level = int(suffix)
            auto = role in {"KOLSCreatureWolf", "KOLSCreatureOgre", "KOLSCreatureImp",
                            "KOLSCreatureXivilai", "KOLSCreatureXivilaiWeapon"}
            bounds = (0, level, level) if auto else (level, 0, 0)
            if (struct.unpack_from("<hHH", acbs, 10) != bounds or level in types[role]
                    or bool(acbs[0] & 128) != auto):
                raise ValueError(key)
            if auto and kind != b"CREA":
                raise ValueError("Unexpected automatic NPC " + key)
            corrections = [W["u32"](v) for t,v in fields if t == b"SPLO" and W["u32"](v) in spells]
            needed = {}
            if kind==b"CREA":
                anchor = 0 if auto else anchors[role.removeprefix("KOLSCreature")]
                source = record[b"DATA"] if auto else creature_data[f"{role}L{anchor}\0".encode()]
                for av, base in zip((14,22,31),source[1:4],strict=True):
                    total = base + (level-anchor) * 2
                    if total > 255:
                        needed[av] = total - (total & 255)
            if len(corrections) != int(bool(needed)):
                raise ValueError((key, "wrong skill ability count"))
            if corrections:
                spell, = corrections
                linked.add(spell)
                rows = spells[spell]
                if W["u32"](dict(rows)[b"SPIT"]) != 4:
                    raise ValueError("Not a constant ability")
                effects = [(t,v) for t,v in rows if t in (b"EFID",b"EFIT")]
                want = []
                for av, amount in needed.items():
                    want.extend([(b"EFID", b"FOSK"),
                                 (b"EFIT", struct.pack("<4s5I", b"FOSK", amount,0,0,0,av))])
                if effects != want:
                    raise ValueError((key, "incorrect creature skill adjustment"))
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
            for role, base in (("CreatureWolf",20), ("CreatureOgre",26)):
                for lvl, data in types["KOLS"+role].items():
                    if struct.unpack_from("<H", data, 6)[0] != base:
                        raise ValueError((role, lvl, "health coefficient"))
                print(role, "native HP inputs L9/L37", base, (0,9,9), (0,37,37))
    if linked != set(spells):
        raise ValueError("Unreferenced skill ability")
    print(len(linked), "shared creature skill abilities")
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


if __name__ == "__main__":
    inspect(*installed())
