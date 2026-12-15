"""Inventory of actor sources in an installed KOMP Full, independent of generator filters.
Read-only. Resolve references by each record owner's master list, last override wins.
"""
from pathlib import Path
from collections import Counter
import json
import mmap
import os
import re
import runpy
import struct
import zlib

KUMM = Path(__file__).resolve().parents[2]
GAME = Path(os.environ.get("OBLIVION_GAME_DIR", "D:/Games/Oblivion/Oblivion_Remastered"))
DATA = GAME / "OblivionRemastered/Content/Dev/ObvData/Data"
W = runpy.run_path(str(KUMM.parent / "OblivionRemastered/tools/pack040/world96.py"))
ACTORS = {b"NPC_", b"CREA"}
PLACED = {b"ACRE", b"ACHR", b"REFR"}
KINDS = ACTORS | PLACED | {b"LVLC", b"LVLI", b"SCPT", b"QUST", b"INFO"}
LEVELS = "KrinikOblivionLevelingSystem.esp"


def records(data, start, end):
    while start < end:
        kind, size, flags, fid, stamp = struct.unpack_from("<4sIIII", data, start)
        stop = start + size + (0 if kind == b"GRUP" else 20)
        if not start + 20 <= stop <= end:
            raise ValueError((start, kind, size))
        if kind == b"GRUP":
            yield from records(data, start + 20, stop)
        elif kind in KINDS:
            body = data[start+20:stop]
            if flags & 0x40000:
                body = zlib.decompress(body[4:])
            yield kind, fid, flags, list(W["fields"](body))
        start = stop


def inventory():
    order = (DATA/"Plugins.txt").read_text("utf-8-sig").splitlines()
    slots = {name.lower(): i for i, name in enumerate(order)}
    if len(slots) != len(order) or LEVELS not in order:
        raise ValueError("Check Full order")
    active = {}
    placed_refs = {}
    seen = Counter()
    unresolved = Counter()
    for plugin in order:
        with (DATA/plugin).open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as data:
            head = 20 + W["u32"](data, 4)
            names = [v.rstrip(b"\0").decode() for k,v in W["fields"](data[20:head]) if k == b"MAST"] + [plugin]
            indices = [slots[n.lower()] for n in names]

            def absolute(i):
                if not i:
                    return 0
                if i >> 24 >= len(indices):
                    # Keep an out-of-range file-local ID isolated from live slots.
                    unresolved[(plugin, kind, i >> 24)] += 1
                    return -((slots[plugin.lower()] << 32) + i)
                return indices[i >> 24] << 24 | (i & 0xffffff)

            for kind, fid, flags, fields in records(data, head, len(data)):
                fid = absolute(fid)
                if kind == b"REFR":
                    if flags & 32:
                        placed_refs.pop(fid, None)
                    else:
                        value = dict(fields).get(b"NAME")
                        if value:
                            placed_refs[fid] = (absolute(W["u32"](value)), plugin)
                    continue
                if flags & 32:
                    active.pop(fid, None)
                    continue
                tag = kind.decode()
                seen[tag] += 1
                values = dict(fields)
                name = values.get(b"EDID", b"").rstrip(b"\0").decode("latin1")
                row = dict(tag=tag, plugin=plugin, name=name)
                if kind in ACTORS:
                    acbs = values.get(b"ACBS", b"")
                    if len(acbs) == 16:
                        f, mp, stamina, gold, level, lo, hi = struct.unpack("<IHHHhHH", acbs)
                        row.update(flags=f, level=level, min=lo, max=hi, mp=mp, stamina=stamina)
                    row["data"] = values.get(b"DATA", b"").hex()
                    row["links"] = [(k.decode(), absolute(W["u32"](v))) for k,v in fields
                                    if k in {b"CNTO", b"INAM", b"SPLO", b"SCRI"} and len(v) >= 4]
                elif kind in PLACED:
                    row["base"] = absolute(W["u32"](values[b"NAME"])) if b"NAME" in values else 0
                elif kind in (b"LVLC", b"LVLI"):
                    row["entries"] = [(int.from_bytes(v[:2],"little"), absolute(W["u32"](v,4))) for k,v in fields if k == b"LVLO"]
                    row["flags"] = int.from_bytes(values.get(b"LVLF", b"\0"),"little")
                else:
                    # A quest can contain several script blocks. Source searches
                    # are leads only, not a bytecode or condition verdict.
                    scripts = [v for k,v in fields if k == b"SCTX"]
                    code = "\n".join(v.decode("latin1") for v in scripts)
                    code = re.sub(r";[^\r\n]*", "", code)
                    row["tokens"] = sorted(set(re.findall(
                        r"\b(?:get(?:pc)?level|setlevel|placeatme|resurrect|getiscreature|getisreference)\b",
                        code.lower())))
                    row["compiled"] = sum(k == b"SCDA" for k,v in fields)
                    row["sources"] = len(scripts)
                    row["conditions"] = sum(k in (b"CTDA", b"CTDT") for k,v in fields)
                active[fid] = row
    for fid, (ref, owner) in placed_refs.items():
        if active.get(ref, {}).get("tag") in {"LVLC", "NPC_", "CREA"}:
            active[fid] = dict(tag="REFR", base=ref, plugin=owner)
    print("unresolved file indices", unresolved.most_common(12), "total", sum(unresolved.values()))
    return order, active, seen


def main():
    receipt = json.loads((GAME/".komp/installation.json").read_bytes())
    order, active, seen = inventory()
    print("order", len(order), "input records", seen)
    print("candidate records (isolated IDs included)", Counter(x["tag"] for x in active.values()))
    print("script source leads", Counter(t.lower() for row in active.values() for t in row.get("tokens", [])))
    actors = {i:r for i,r in active.items() if r["tag"] in ("CREA","NPC_")}
    groups = sorted({row["name"].rsplit("L",1)[0][4:] for row in actors.values() if row["plugin"] == LEVELS})
    print("generated roles",len(groups))
    origins = {i:r for i,r in actors.items() if r["plugin"] != LEVELS}
    print("all source actors", len(origins), "unique matching roles", len(groups))
    for role in groups:
        matches = [r for r in origins.values() if r["name"] == role]
        if len(matches) != 1:
            raise ValueError(f"Ambiguous source for {role}")
        r = matches[0]
        if r and r["tag"] == "CREA":
            print(role,r["plugin"],"offset" if r["flags"] & 128 else "fixed",r["level"],r["min"],r["max"],
                  "hp field",int.from_bytes(bytes.fromhex(r["data"])[6:8],"little"),"fatigue",r["stamina"],"mp",r["mp"])
    placements = Counter()
    for row in active.values():
        if "base" in row:
            base = active.get(row["base"], {})
            placements[(row["tag"], base.get("tag","missing"), base.get("plugin")==LEVELS)] += 1
    print("placed",placements)
    actor_lists = {k:v for k,v in active.items() if v["tag"] == "LVLC"}
    def targets(root):
        seen, pending, result = set(), [root], set()
        while pending:
            k = pending.pop()
            if k in seen:
                continue
            seen.add(k)
            if k in actor_lists:
                pending.extend(t for _,t in actor_lists[k]["entries"])
            else:
                result.add(k)
        return result
    roots = {v["base"] for v in active.values() if v.get("base") in actor_lists}
    def category(k):
        obj = active.get(k,{})
        if obj.get("plugin") == LEVELS:
            return "generated"
        if obj.get("tag") in ("NPC_", "CREA"):
            return "other"
        return "missing"
    placed_ids = {row["base"] for row in active.values() if "base" in row}
    leaves = {i for root in roots for i in targets(root)}
    print("source actors by route", Counter((i in placed_ids, i in leaves) for i in origins))
    print("compiled blocks without matched source count",sum(max(0,v.get("compiled",0)-v.get("sources",0)) for v in active.values()))
    print("placement roots", len(roots), Counter(tuple(sorted({category(k) for k in targets(root)})) for root in roots))
    names = set(groups)
    direct = Counter(active[r["base"]]["name"] for r in active.values() if
                     "base" in r and active.get(r["base"], {}).get("name") in names)
    print("direct coverage leads",sum(direct.values()),direct.most_common(10))
    bypass = {i: sorted(active[j]["name"] for j in targets(i)
                       if active.get(j,{}).get("name") in names) for i in roots}
    bypass = {hex(i): v for i, v in bypass.items() if v}
    print("roots with unconverted roles",len(bypass))
    print("script sources",Counter(x["plugin"] for x in active.values() if "getlevel" in [y.lower() for y in x.get("tokens",[])]).most_common(8))
    if not re.fullmatch(r"[a-fA-F0-9]{64}", receipt["recipeId"]):
        raise ValueError("Invalid catalogue hash")
    out = KUMM / ".work/komp112" / ("actors-" + receipt["recipeId"][:12])
    out.mkdir(exist_ok=True)
    (out/"bypass.json").write_text(json.dumps(bypass,indent=2),"utf8")
    (out/"records.json").write_text(json.dumps(active, separators=(",",":")),"utf8")
    print(out)


if __name__ == "__main__":
    main()
