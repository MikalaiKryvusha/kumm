"""Compile pinned, unarmed CREA profiles for the isolated native trial."""
from hashlib import sha256
from pathlib import Path
import runpy
import re
import struct
import sys

reader = runpy.run_path(str(Path(__file__).resolve().parents[1]/"actor229/source.py"))
require = reader["require"]
# Full RU ac7dd6c7c5c5. Includes winning bytes, mapping, order and all list leaves.
PINS = {
    0x25314: "a57651ce23a2647ed2d56e73abf20e24cc32ef4a1e944e1f75e3b8ca28c92d46",
    0x6E912: "fc8b7e6fd4d1315137168ef1e783b968da612f5286d56db0caced6134fae69b1",
    0x1E5F6: "caadb32c664aa0b866947700d05a3678dccb95ec471edd9a41611410842314f5",
    0x1E649: "309150c469b495bf989d3d88aa36fa6f76e30b0f31c2b79e96642acfd388e15b",
    0x25E55: "75e4c7e1b6119dce5a3b3f6cc758b079a100289577f5708e15f1760af682f0f5",
    0x2AAC3: "92557e3f14d5e4ae634197f605fd2bb6c67e9c6f1cf7b7f2c988720d5537ebdf",
    0x25E4C: "e0a98286e82d73d02492ebfd3bfeb6e0014873459f9cb01ce3a494f965aea0fa",
}


def u(value):
    return int.from_bytes(value, "little")


def emit(value):
    if isinstance(value, int):
        return str(int(value))
    return "{" + ",".join(emit(v) for v in value) + "}"


def item_scripts(items, records, ambiguous):
    """Verify the actual script closure separately from the actor record pins."""
    digest = sha256()
    result = {}
    for fid in sorted(items):
        tag, rows, mapping = records[fid]
        links = [raw for key,raw in rows if key == b"SCRI"]
        require(len(links) == int(tag == b"CLOT"), "unexpected item script count")
        if not links:
            continue
        local, = struct.unpack("<I",links[0])
        script = mapping[local >> 24] | (local & 0xFFFFFF)
        require(script in records and (script & 0xFFFFFF) not in ambiguous, "missing item script")
        kind, data, masters = records[script]
        fields = dict(data)
        require(kind == b"SCPT" and fields.get(b"EDID") == f"KRing{fid:X}\0".encode() and
                fields.get(b"SCDA"), "wrong item script")
        require(re.findall(rb"(?im)^\s*begin +([^\r\n]+)",fields[b"SCTX"]) ==
                [b"OnEquip player",b"OnUnequip player"], "unexpected ring events")
        digest.update(struct.pack("<II",fid,script))
        for key,raw in data:
            digest.update(key+struct.pack("<I",len(raw))+raw)
        for master in masters:
            digest.update(struct.pack("<I",master))
        result[fid] = script
    require(len(result)==22 and digest.hexdigest()==
            "c1d9d8378d2b5985ea22f0ff4631bf865f19760280cdebc72d74e50c8840584f","item script pin")
    return result


def compile_profiles(records, ambiguous):
    profiles, lists, items, spells = {}, {}, {}, {}
    settings = [dict(rows)[b"DATA"] for tag,rows,_ in records.values()
                if tag==b"GMST" and dict(rows).get(b"EDID")==b"iLevItemLevelDifferenceMax\0"]
    require(settings == [struct.pack("<i",1000)], "item selection range")

    def record(fid, kinds):
        tag, rows, mapping = records[fid]
        require(fid and (fid & 0xFFFFFF) not in ambiguous and tag in kinds, hex(fid))
        visited.add(fid)

        def link(data, offset=0):
            local, = struct.unpack_from("<I", data, offset)
            return mapping[local >> 24] | (local & 0xFFFFFF)

        return tag, rows, dict(rows), link

    def slot(fid, n, spell, stack=()):
        require(n > 0 and fid not in stack and len(stack) < 32, "invalid list")
        allowed = {b"LVSP", b"SPEL"} if spell else {b"LVLI", b"MISC", b"SLGM", b"INGR", b"CLOT", b"ALCH"}
        tag, rows, fields, link = record(fid, allowed)
        if tag in (b"LVLI", b"LVSP"):
            require(n == 1 and fields[b"LVLF"] in (b"\x02",b"\x03"), "unsupported mode")
            chance, = fields[b"LVLD"]
            entries = []
            for key, raw in rows:
                if key == b"LVLO":
                    minimum, count = struct.unpack("<H6xH2x", raw)
                    entries.append((minimum, slot(link(raw,4), count, spell, stack+(fid,))))
            require(entries and chance <= 100, "invalid selection")
            levels = [m for m,_ in entries]
            require(levels==sorted(levels) and levels[0]>0 and levels[-1]-levels[0]<=1000,
                    "unsupported tier span")
            lists[fid] = (chance,fields[b"LVLF"]==b"\x03",entries)
        elif spell:
            kind = u(fields[b"SPIT"][:4])
            names = [u(v) for k,v in rows if k == b"EFID"]
            effects = [struct.unpack("<6I",v) for k,v in rows if k == b"EFIT"]
            require(n == 1 and kind in (0,1,4) and b"SCIT" not in fields and effects and
                    names == [e[0] for e in effects], "unsupported spell")
            if kind == 4:
                require(set(names) <= {u(code) for code in b"WAWA RSFR RSDI RSPO RSMA WKFI WABR".split()},
                        "unsupported ability")
            spells[fid] = (fid, kind, effects)
        else:
            require(b"ENAM" not in fields, "enchanted item")
            soul, capacity = (u(fields[b"SOUL"]), u(fields[b"SLCP"])) if tag == b"SLGM" else (0,0)
            effects = [struct.unpack("<6I",v) for k,v in rows if k==b"EFIT"]
            headers = [u(v) for k,v in rows if k==b"EFID"]
            require(len(effects)==len(headers)=={b"ALCH":1,b"INGR":4}.get(tag,0)
                    and b"SCIT" not in fields,"item effects")
            for index,(code,effect) in enumerate(zip(headers,effects)):
                # 249: the installed Wolfmeat loads SLNC from EFIT. The full
                # dependency pin below rejects changes to either source field.
                observed = (0x50000840,3,u(b"RSSH"),(u(b"SLNC"),0,0,5,0,49))
                require(code==effect[0] or (fid,index,code,effect)==observed,"item effect conflict")
            items[fid] = (fid, 1, u(tag), soul, capacity, effects)
        return fid, n

    for root, pin in PINS.items():
        visited = set()
        _, rows, fields, link = record(root, {b"CREA"})
        flags, mp, ft, _, anchor, _, _ = struct.unpack("<IHHHhHH", fields[b"ACBS"])
        _, combat, magic, stealth, soul, hp, _, attack, *attrs = struct.unpack("<4B4H8B", fields[b"DATA"])
        automatic = bool(flags & 128) or fields[b"EDID"] == b"CreatureWolf\0"
        if automatic:
            anchor = 1
        require(anchor > 0 and hp and b"INAM" not in fields and len(fields[b"AIDT"]) == 12, "invalid profile")

        def typed(raw, kind):
            fid = link(raw)
            record(fid, {kind})
            return fid

        packages = []
        for k, v in rows:
            if k == b"PKID":
                package = typed(v, b"PACK")
                p = dict(records[package][1])
                location, target, radius = struct.unpack("<III", p[b"PLDT"])
                require(not target and location in (2,3) and b"PTDT" not in p, "unsupported package")
                packages.append((package, location, target, radius))
        factions = [(typed(v,b"FACT"), struct.unpack("<4xb3x", v)[0]) for k,v in rows if k == b"SNAM"]
        script = typed(fields[b"SCRI"], b"SCPT") if b"SCRI" in fields else 0
        # A life carries a fixed personal level. Keep scaling only in the formula.
        traits = (typed(fields[b"ZNAM"], b"CSTY"), script, flags & ~128, soul, u(fields[b"RNAM"]),
                  attrs, fields[b"AIDT"], packages, factions)
        inventory = [slot(link(v),struct.unpack("<4xi",v)[0],False) for k,v in rows if k == b"CNTO"]
        magic_list = [slot(link(v),1,True) for k,v in rows if k == b"SPLO"]
        profiles[root] = (traits, anchor, automatic, (hp,mp,ft), combat, magic, stealth, attack,
                          inventory, magic_list, [])
        digest = sha256()
        for fid in sorted(visited):
            tag, data, mapping = records[fid]
            digest.update(struct.pack("<I",fid)+tag)
            for k,v in data:
                digest.update(k+struct.pack("<I",len(v))+v)
            digest.update(struct.pack("<I",len(mapping)))
            for master in mapping:
                digest.update(struct.pack("<I",master))
        require(digest.hexdigest() == pin, ("source changed", hex(root)))
    scripts = item_scripts(items, records, ambiguous)
    return profiles, lists, {k: (*v[:-1],scripts.get(k,0),v[-1]) for k,v in items.items()}, spells


def captured():
    replay = runpy.run_path(str(Path(__file__).resolve().parents[1]/"actor233/readback240.py"))
    rows = replay["trace"]()
    replay["verify"](rows)
    sources = {point:src for _,_,stage,point,src,_,_ in rows if stage == 29}
    points = {}
    for i, (phase,_,stage,point,parent,count,_) in enumerate(rows):
        if stage != 53 or phase != 51:
            continue
        require(point not in points and point in sources and count, "request")
        members = []
        for uid,_,kind,key,species,packed,_ in rows[i+1:i+1+count]:
            require(kind == 54 and key == point, "member")
            members.append((uid,species,packed >> 16,packed & 65535))
        points[point] = (point,sources[point],parent,members)
    require(len(points) == 24 and sum(len(p[3]) for p in points.values()) == 29, "capture")
    return emit(points.values())


if __name__ == "__main__":
    reader["ROOTS"].update(dict.fromkeys(PINS))
    reader["KINDS"].add(b"GMST")
    records, bad = reader["read_records"]()
    tables = compile_profiles(records, bad)
    for fid, occurrence in [(0x50000840,0),(0x50000840,3),(0x3368F,3)]:
        kind, data, masters = records[fid]
        changed = list(data)
        i = [i for i,row in enumerate(changed) if row[0]==b"EFID"][occurrence]
        changed[i] = (b"EFID",b"RSSH" if fid!=0x50000840 or not occurrence else b"WAWA")
        try:
            compile_profiles({**records,fid:(kind,changed,masters)},bad)
        except ValueError as exc:
            require(exc.args[0]=="item effect conflict",exc)
        else:
            raise ValueError(("accepted unexpected effect conflict",fid,occurrence))
    print("3 rejected unverified ingredient conflicts")
    for fid, remove, expected in [(0x2B53D,b"EFIT","unsupported spell"),
                                  (0x51000809,b"LVLF",("source changed","0x2aac3"))]:
        kind, data, masters = records[fid]
        changed = list(data)
        i = next(i for i,row in enumerate(changed) if row[0]==remove)
        if remove==b"EFIT":
            del changed[i]
        else:
            changed[i] = (remove,b"\x03")
        try:
            compile_profiles({**records,fid:(kind,changed,masters)},bad)
        except ValueError as exc:
            require(exc.args[0]==expected,exc)
        else:
            raise ValueError(("accepted undead mutation",fid))
    print("2 rejected undead mutations")
    ring = 0x70006419
    tag, data, masters = records[ring]
    changed = [(k,raw[:-1]+bytes([raw[-1]^1]) if k == b"SCDA" else raw) for k,raw in data]
    for bad_record, label in [(None,"missing item script"),(records[ring+1],"wrong item script"),
                              ((tag,changed,masters),"item script pin")]:
        edited = records.copy()
        if bad_record is None:
            del edited[ring]
        else:
            edited[ring] = bad_record
        try:
            compile_profiles(edited,bad)
        except ValueError as exc:
            require(exc.args[0] == label, exc)
        else:
            raise ValueError(("accepted ring mutation",label))
    print("22 script dependencies, 3 rejected script mutations")
    for root, key in [(0x25314,b"PKID"), (0x1E649,b"SPLO"), (0x6E912,b"CNTO"),
                      (0x3FAEE,b"LVLO"), (0x2B554,b"EFIT"), (0x1E5F6,b"SNAM")]:
        tag, data, slots = records[root]
        changed = list(data)
        del changed[next(i for i,row in enumerate(data) if row[0] == key)]
        try:
            compile_profiles({**records,root:(tag,changed,slots)}, bad)
        except ValueError as exc:
            require(exc.args[0] in ("unsupported spell", ("source changed","0x25314"),
                    ("source changed","0x1e649"), ("source changed","0x6e912"),
                    ("source changed","0x1e5f6")), exc)
        else:
            raise ValueError(("missing dependency accepted",root,key))
    target = Path(sys.argv[1])
    target.parent.mkdir(exist_ok=True,parents=True)
    target.write_text("namespace komp::birth { const Catalogue& compiledProfiles(){\n"
                      "static const Catalogue data{\n"+",\n".join(emit(t.items()) for t in tables)
                      +"};\nreturn data;\n}}\n"
                      +"const std::vector<Captured> points="+captured()+";\n","ascii")
    print("profiles/lists/items/spells", *(len(t) for t in tables), "6 changed inventories rejected")
