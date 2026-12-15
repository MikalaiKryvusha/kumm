"""Compile pinned CREA profiles for the isolated native trial."""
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
    0x9D6D: "12a0f96c97ede2ddb160e5377942617d23ad9ef9bacc3b37d9f07ab9c413f02c",
    0x24DDB: "b40b7bbe48c1907d289633888f485158a73914af90e114c5ea3115b3d666f730",
    0x1E5F4: "df8098b224f9d0bf9af6b31791a307835917e08c431dd0773d6608612b604ed9",
    0x1E5F2: "4c1628ac418af160bdd4830d575441f6782f46106e85a5ca6c7d6edac081a480",
    0x5D2BC: "127778f1cdd33d11088ef7d5216e8ebcbe2667e5dccf1af424bdd99a5fc07c98",
}


def u(value):
    return int.from_bytes(value, "little")


def emit(value):
    if isinstance(value, int):
        return str(int(value))
    return "{" + ",".join(emit(v) for v in value) + "}"


def dependencies(items, records, ambiguous, field, pin):
    """Pin each resolved dependency separately from its referring record."""
    digest = sha256()
    result = {}
    for fid in sorted(items):
        tag, rows, mapping = records[fid]
        links = [raw for key,raw in rows if key == field]
        require(len(links)<=1, "duplicate dependency")
        if not links:
            continue
        local, = struct.unpack_from("<I",links[0])
        target = mapping.resolve(local)
        require(target in records and (target & 0xFFFFFF) not in ambiguous, "missing dependency")
        kind, data, masters = records[target]
        fields = dict(data)
        if field==b"ENAM":
            names = [u(v) for k,v in data if k==b"EFID"]
            values = [struct.unpack("<6I",v) for k,v in data if k==b"EFIT"]
            require(kind==b"ENCH" and names and names==[e[0] for e in values] and
                    b"SCIT" not in fields and u(fields[b"ENIT"][:4]) ==
                    {b"BOOK":0,b"WEAP":2,b"CLOT":3}[tag],"wrong enchantment")
        else:
            require(kind==b"SCPT" and fields.get(b"SCDA"),"missing script code")
            if tag==b"CLOT":
                require(fields.get(b"EDID")==f"KRing{fid:X}\0".encode(),"wrong item script")
                events = re.findall(rb"(?m)^\s*begin +([^\r\n]+)",fields[b"SCTX"].lower())
                require(events in ([b"onequip player",b"onunequip player"],
                                   [b"onequip player",b"onunequip player",b"ondrop"]),
                        "unexpected ring events")
        digest.update(struct.pack("<II",fid,target))
        for key,raw in data:
            digest.update(key+struct.pack("<I",len(raw))+raw)
        for master in masters:
            digest.update(struct.pack("<I",master))
        result[fid] = target
    require(digest.hexdigest()==pin,("dependency pin",field))
    return result


LINK_PINS = {
    b"SCRI": "791417f393ea0947fdb30bddafd64adc4959f6842bcb89cdcd3ce6e73bfe49e2",
    b"ENAM": "b1e0e59b12159db9a77a0677adb767bcada03279f1eb380d06714be5becb54f7",
    b"SCIT": "85b34517417c31bf9c4bccb07d38d12b02403413aad2408b1c40dc5efc1983f9",
}


def compile_profiles(records, ambiguous, *, pins=PINS, anchors=None, links=LINK_PINS,
                     school_lists=frozenset(), archers=False):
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
            return mapping.resolve(local)

        return tag, rows, dict(rows), link

    def slot(fid, n, spell, stack=()):
        require(n > 0 and fid not in stack and len(stack) < 32, "invalid list")
        allowed = {b"LVSP", b"SPEL"} if spell else reader["ITEMS"] | {b"LVLI"}
        tag, rows, fields, link = record(fid, allowed)
        if tag in (b"LVLI", b"LVSP"):
            require(len(fields[b"LVLF"])==1 and u(fields[b"LVLF"])<=3,"unsupported mode")
            chance, = fields[b"LVLD"]
            entries = []
            for key, raw in rows:
                if key == b"LVLO":
                    minimum, count = struct.unpack("<H6xH2x", raw)
                    entries.append((minimum, slot(link(raw,4), count, spell, stack+(fid,))))
            require(entries and chance <= 100, "invalid selection")
            if n!=1:
                # The only verified repeated selections are flat, unenchanted
                # stacks with one independent draw per copy. Never multiply
                # the quantity of one resolved draw by the list count.
                require(archers and not spell and n<=7 and fields[b"LVLF"]==b"\x02" and
                        len(entries)==1 and chance==25 and
                        all(records[i][0]==b"AMMO" and count==minimum==1 for minimum,(i,count) in entries),
                        "unsupported repetition")
            levels = [m for m,_ in entries]
            require(levels==sorted(levels) and levels[0]>0 and levels[-1]-levels[0]<=1000,
                    "unsupported tier span")
            lists[fid] = (chance,bool(u(fields[b"LVLF"])&1),entries)
            if spell and levels[-1]>1:
                require(fid in school_lists,"unverified school tier")
                # The verified 259 case is a flat list of unit spells with
                # one Drain Skill effect in school 2. Reject a mixed list.
                setting,rows_effect,_=records[0x186E]
                effect=dict(rows_effect)
                require(setting==b"MGEF" and effect[b"EDID"]==b"DRSK\0" and
                        u(effect[b"DATA"][12:16])==2,"school mismatch")
                for _,(target,amount) in entries:
                    child,parts,_=records[target]
                    require(child==b"SPEL" and amount==1 and
                            [v for k,v in parts if k==b"EFID"]==[b"DRSK"] and
                            [v[:4] for k,v in parts if k==b"EFIT"]==[b"DRSK"],"mixed schools")
                lists[fid] += (True,)
        elif spell:
            kind = u(fields[b"SPIT"][:4])
            names = [u(v) for k,v in rows if k == b"EFID"]
            effects = [struct.unpack("<6I",v) for k,v in rows if k == b"EFIT"]
            require(n == 1 and kind in (0,1,2,3,4) and effects and
                    names == [e[0] for e in effects], "unsupported spell")
            require((b"SCIT" in fields)==(names==[u(b"SEFF")]),"unresolved script effect")
            if kind == 4:
                require(set(names) <= {u(code) for code in
                        b"WAWA RSFR RSDI RSPO RSMA WKFI WABR RSPA RSNW SEFF REHE WKPO RSSH CHML".split()},
                        "unsupported ability")
            spells[fid] = (fid, kind, effects)
        else:
            durability = weapon = rating = 0
            charge = u(fields.get(b"ANAM",b""))
            if tag==b"WEAP":
                weapon, durability = struct.unpack("<I16xI6x",fields[b"DATA"])
                require(durability and n==1,"gear state")
            if tag==b"ARMO":
                rating, durability = struct.unpack("<H4xI4x",fields[b"DATA"])
                require(durability and n==1 and u(fields[b"BMDT"][:2])==0x2000,"shield state")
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
            score=0
            if tag==b"AMMO":
                require(archers and b"ENAM" not in fields and b"SCRI" not in fields,"ammunition")
                score,=struct.unpack("<16xH",fields[b"DATA"])
                require(score,"missing score")
            items[fid] = (fid, 1, u(tag), soul, capacity, effects, charge, durability, weapon, rating,score)
        return fid, n

    for root, pin in pins.items():
        visited = set()
        _, rows, fields, link = record(root, {b"CREA"})
        flags, mp, ft, _, anchor, _, _ = struct.unpack("<IHHHhHH", fields[b"ACBS"])
        _, combat, magic, stealth, soul, hp, _, attack, *attrs = struct.unpack("<4B4H8B", fields[b"DATA"])
        automatic = bool(flags & 128) or (root==0x6E912 and anchor==1 and fields[b"EDID"]==b"CreatureWolf\0")
        if automatic:
            anchor = 1
        if anchors is not None:
            verified, mode = anchors[root]
            require(mode==automatic and (anchor<=0 or anchor==verified),"anchor conflict")
            anchor=verified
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
        magic_list = []
        for k,v in rows:
            if k!=b"SPLO":
                continue
            fid=link(v)
            kind, spell_rows, spell_fields, resolve = record(fid,{b"SPEL",b"LVSP"})
            if kind==b"LVSP" and u(spell_fields[b"LVLF"]) & 4:
                # Only a flat, guaranteed set of direct unit spells, all
                # available from L1. Preserve the source order for the trial.
                require(spell_fields[b"LVLF"]==b"\x07" and spell_fields[b"LVLD"]==b"\0",
                        "unsupported all-spell list")
                entries=[raw for field,raw in spell_rows if field==b"LVLO"]
                require(entries,"empty all-spell list")
                for raw in entries:
                    minimum,count=struct.unpack("<H6xH2x",raw)
                    target=resolve(raw,4)
                    require(minimum==count==1 and records[target][0]==b"SPEL","nested all-spell")
                    magic_list.append(slot(target,1,True))
            else:
                magic_list.append(slot(fid,1,True))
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
    scripts = dependencies(items,records,ambiguous,b"SCRI",links[b"SCRI"])
    enchants = dependencies(items,records,ambiguous,b"ENAM",links[b"ENAM"])
    shaders = dependencies(spells,records,ambiguous,b"SCIT",links[b"SCIT"])
    return (profiles, lists,
            {k: (*v[:5],scripts.get(k,0),v[5],enchants.get(k,0),*v[6:]) for k,v in items.items()},
            {k: (*v,shaders.get(k,0)) for k,v in spells.items()})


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
    reader["KINDS"].update({b"GMST",b"ENCH"})
    records, bad = reader["read_records"]()
    tables = compile_profiles(records, bad)
    for fid, field in [(0x38348,b"ENAM"),(0x7001CA0,b"SCRI"),(0xC768B,b"SCIT")]:
        partial = records.copy()
        del partial[fid]
        try:
            compile_profiles(partial,bad)
        except ValueError as exc:
            require(exc.args[0]=="missing dependency",(field,exc))
        else:
            raise ValueError(("accepted missing link",field))
    print("3 rejected missing dependencies on enchanted gear, book and skeleton")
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
    for bad_record, label in [(None,"missing dependency"),(records[ring+1],"wrong item script"),
                              ((tag,changed,masters),("dependency pin",b"SCRI"))]:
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
    print(sum(bool(row[5]) for row in tables[2].values()),
          "item script dependencies, 3 rejected script mutations")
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
