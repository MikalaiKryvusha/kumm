"""Independent source inventory for test 232. No imports from the profile compiler.

Read only the actor fields used by the exercise and their typed dependencies.
Keep the original order, repeated edges and list weights. Stop at leaf records.
"""
from pathlib import Path
import json
import runpy
import struct
import sys
import zlib

ROOT = Path(__file__).resolve().parents[4]
fields = runpy.run_path(str(ROOT.parent/"OblivionRemastered/tools/pack040/world96.py"))["fields"]
DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
ITEMS = set(b"INGR MISC KEYM BOOK SLGM ALCH APPA SGST LIGH CLOT WEAP AMMO ARMO".split())
KINDS = ITEMS | set(b"NPC_ CREA LVLI LVSP SPEL PACK FACT SCPT CSTY RACE CLAS".split())
ROOTS = {0x25314: (b"CreatureRat", 86, 3, 1, 2, 0x2F47E),
         0x3DC55: (b"BanditWizardMale3B", 243, 6, 2, 2, 0xCA0D4),
         0x3DB2F: (b"BanditMeleeMale3A", 287, 10, 0, 3, False)}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


class MasterSlots(tuple):
    """Keep ordered slots for the source hash and use the pack's link rule."""
    def __new__(cls, mapping, identity):
        result=super().__new__(cls,mapping)
        result.identity=identity
        return result

    def resolve(self,raw):
        if self.identity is not None:
            return self.identity.link(raw)
        require(raw>>24<len(self),"missing local master")
        return self[raw>>24] | (raw&0xFFFFFF)


def read_records(*, all_actors=False, extra_kinds=(), originals=None, resolver=None, fallbacks=None,
                 data=DATA):
    kinds = KINDS.union(extra_kinds)
    order = (data/"Plugins.txt").read_text("utf-8-sig").splitlines()
    slots = {name.casefold(): i << 24 for i, name in enumerate(order)}
    require(len(slots) == len(order), "duplicate plugin")
    records, unmapped = {}, set()
    resolved_types = {}
    for plugin in order:
        file_size = (data/plugin).stat().st_size
        with (data/plugin).open("rb") as f:
            sig, length = struct.unpack_from("<4sI", f.read(20))
            require(sig == b"TES4", plugin)
            masters = [v[:-1].decode() for k, v in fields(f.read(length)) if k == b"MAST"]
            mapping = [slots[m.casefold()] for m in masters+[plugin]]
            identity = resolver(mapping[-1]>>24,tuple(i>>24 for i in mapping[:-1])) if resolver else None
            mapping = MasterSlots(mapping,identity)
            seen = set()
            while header := f.read(20):
                group, length, label = struct.unpack_from("<4sI4s", header)
                require(group == b"GRUP" and length >= 20, plugin)
                end = f.tell()+length-20
                require(end<=file_size,"truncated group")
                if label not in kinds:
                    f.seek(end)
                    continue
                while f.tell() < end:
                    tag, size, flags, local, _ = struct.unpack("<4sIIII", f.read(20))
                    require(tag == label and f.tell()+size <= end, (plugin, tag))
                    blob = f.read(size)
                    require(len(blob) == size, plugin)
                    if identity:
                        key = identity.header(local)
                        require(key not in seen,("duplicate resolved header",plugin,hex(key)))
                        seen.add(key)
                        # Deletion still has a type. Keep that identity even
                        # after removal so a later override cannot switch it.
                        require(resolved_types.setdefault(key,tag)==tag,
                                ("wrong override type",plugin,hex(key)))
                        if local >> 24 >= len(mapping) and fallbacks is not None:
                            fallbacks.append((plugin,local,key,tag))
                    elif local >> 24 >= len(mapping):
                        unmapped.add(local & 0xFFFFFF)
                        continue
                    else:
                        key = mapping[local >> 24] | (local & 0xFFFFFF)
                    if flags & 0x20:
                        records.pop(key, None)
                        continue
                    if not all_actors and tag in (b"NPC_", b"CREA") and key not in ROOTS:
                        continue
                    if flags & 0x40000:
                        expected, = struct.unpack_from("<I", blob)
                        blob = zlib.decompress(blob[4:])
                        require(len(blob) == expected, key)
                    records[key] = tag, list(fields(blob)), mapping
                    if originals is not None and plugin.casefold()=="oblivion.esm" and tag==b"CREA":
                        originals[key]=records[key]
    print("Unmapped local IDs excluded from source lookups:", len(unmapped))
    return records, unmapped


def inventory(records, unmapped, root):
    reached, stack, thresholds = set(), set(), set()

    def visit(fid, allowed):
        require((fid & 0xFFFFFF) not in unmapped, ("ambiguous source", hex(fid)))
        tag, rows, mapping = records[fid]
        require(tag in allowed and fid not in stack, (hex(fid), tag))
        reached.add(fid)
        stack.add(fid)

        def link(data, offset=0):
            low, high, index = struct.unpack_from("<HBB", data, offset)
            return mapping[index] | high << 16 | low

        def links(field, kind):
            ids = [link(v) for k, v in rows if k == field]
            for i in ids:
                visit(i, {kind})
            return ids

        def single(field, kind, required=False):
            ids = links(field, kind)
            require(len(ids) == 1 if required else len(ids) <= 1, field)
            return ids[0] if ids else False

        def slot(i, count, spell):
            choices = {b"LVSP", b"SPEL"} if spell else ITEMS | {b"LVLI"}
            require(count > 0, (i, count))
            child = visit(i, choices)
            if child is None:
                return dict(kind="spell" if spell else "item", id=i, count=count,
                            tag=records[i][0].decode())
            require(count == 1 or root != 0x25314, "unsupported list multiplicity")
            child.update(id=i, count=count, tag=records[i][0].decode())
            return child

        obj = None
        d = dict(rows)
        def fixed(field, size):
            require([len(v) for k,v in rows if k == field] == [size], (fid, field))

        if tag in (b"LVLI", b"LVSP"):
            fixed(b"LVLD", 1)
            if b"LVLF" in d:
                fixed(b"LVLF", 1)
            spell = tag == b"LVSP"
            entries = []
            for k, v in rows:
                if k != b"LVLO":
                    continue
                level, _, n = struct.unpack("<H2xIH2x", v)
                thresholds.add(level)
                entries.append(dict(minimum=level, value=slot(link(v, 4), n, spell)))
            require(entries and len(d[b"LVLD"]) == 1 and d[b"LVLD"][0] <= 100, fid)
            if root == 0x25314:
                require(d[b"LVLF"] == b"\x03", fid)
            flags = d.get(b"LVLF", b"\0")
            require(len(flags) == 1, fid)
            obj = dict(kind="spellList" if spell else "itemList", none=d[b"LVLD"][0],
                       allEligible=bool(flags[0] & 1), choices=entries)
            obj["flags"] = flags[0]
        elif tag in (b"CREA", b"NPC_"):
            require(b"INAM" not in d, "unhandled death item")
            fixed(b"AIDT", 12)
            fixed(b"DATA", 20 if tag == b"CREA" else 33)
            fixed(b"ACBS", 16)
            require(sum(k == b"EDID" for k,v in rows) == 1, fid)
            for k, v in rows:
                if k in (b"SNAM", b"CNTO"):
                    require(len(v) == 8, (fid, k, len(v)))
                if k in (b"PKID", b"ZNAM", b"SPLO", b"SCRI") or (tag == b"NPC_" and k in (b"RNAM", b"CNAM")):
                    require(len(v) == 4, (fid, k, len(v)))
            obj = dict(id=fid, combatStyle=single(b"ZNAM", b"CSTY"),
                       packages=links(b"PKID", b"PACK"), factions=links(b"SNAM", b"FACT"),
                       ranks=[int.from_bytes(v[4:5], "little", signed=True) for k,v in rows if k == b"SNAM"],
                       script=single(b"SCRI", b"SCPT"), behavior=list(d[b"AIDT"]),
                       spells=[slot(link(v), 1, True) for k,v in rows if k == b"SPLO"],
                       inventory=[slot(link(v), struct.unpack_from("<i", v, 4)[0], False)
                                  for k,v in rows if k == b"CNTO"], death=[])
            if tag == b"NPC_":
                obj.update(race=single(b"RNAM", b"RACE", True), role=single(b"CNAM", b"CLAS", True))
            else:
                _, combat, magic, stealth, soul, health, _, attack, *attrs = struct.unpack("<4B4H8B", d[b"DATA"])
                flags, mp, ft, _, anchor, _, _ = struct.unpack("<IHHHhHH", d[b"ACBS"])
                obj.update(combat=combat, magic=magic, stealth=stealth, soul=soul, health=health,
                           attack=attack, attributes=attrs, magicka=mp, fatigue=ft, anchor=anchor,
                           automatic=bool(flags & 128), equipment="none")
        stack.remove(fid)
        return obj

    obj = visit(root, {b"CREA"} if root == 0x25314 else {b"NPC_"})
    actual = (dict(records[root][1])[b"EDID"].rstrip(b"\0"), len(reached), len(obj["inventory"]),
              len(obj["spells"]), len(obj["packages"]), obj["combatStyle"])
    require(actual == ROOTS[root], actual)
    if obj["combatStyle"]:
        names = [v for k, v in records[obj["combatStyle"]][1] if k == b"EDID"]
        expected = b"DefaultRat\0" if root == 0x25314 else b"NPCBanditMage\0"
        require(names == [expected], ("combat style", names))
    print(hex(root), actual, "levels", sorted(thresholds))
    return obj


def literal(value):
    if isinstance(value, dict):
        return "{"+",".join(k+"="+literal(v) for k,v in value.items())+"}"
    if isinstance(value, list):
        return "{"+",".join(map(literal, value))+"}"
    if isinstance(value, str):
        return '"'+value+'"'
    return str(value).lower()


def check_edges(records, unmapped, original):
    for fid, field, root in ((0x2F47E, b"EDID", 0x25314), (0x3DC55, b"SNAM", 0x3DC55),
                             (0x3DB2F, b"AIDT", 0x3DB2F)):
        tag, rows, mapping = records[fid]
        changed = [(k, v[:4] if k == field else v) for k,v in rows]
        try:
            inventory({**records, fid:(tag, changed, mapping)}, unmapped, root)
        except ValueError:
            continue
        raise ValueError(("accepted truncated field", fid, field))
    # Mutate only in-memory copies of the rat's meat and the mage's potion list.
    tag, rows, mapping = records[0x3368F]
    require(tag == b"INGR", tag)
    diff = inventory({**records, 0x3368F:(b"MISC", rows, mapping)}, unmapped, 0x25314)
    require(diff != original[0x25314], "lost item type")
    for fid, field in ((0x3DC55, b"CNTO"), (0xBC2F, b"LVLF")):
        tag, rows, mapping = records[fid]
        changed = list(rows)
        i = next(i for i, (k, _) in enumerate(rows) if k == field)
        v = rows[i][1]
        if field == b"CNTO":
            changed[i] = field, v[:4]+struct.pack("<i", struct.unpack_from("<i", v, 4)[0]+1)
        else:
            changed[i] = field, bytes([v[0] ^ 2])
        diff = inventory({**records, fid:(tag, changed, mapping)}, unmapped, 0x3DC55)
        require(diff != original[0x3DC55], ("lost edge", field))


if __name__ == "__main__":
    records, unmapped = read_records()
    inventory_by_id = {i: inventory(records, unmapped, i) for i in ROOTS}
    check_edges(records, unmapped, inventory_by_id)
    target = Path(sys.argv[1])
    target.parent.mkdir(exist_ok=True, parents=True)
    target.with_suffix(".json").write_text(json.dumps(inventory_by_id, indent=2), "ascii")
    target.write_text("return "+literal(inventory_by_id[0x25314])+"\n", "ascii")
