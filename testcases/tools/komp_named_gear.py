"""Which kinds of weapons and armours are named by a script, a quest or a talk of the whole pack, for the quality of things.

komp_named_gear.py <folder of a composed pack> <Data folder of the game> [profile order-full-ru]

A record of its own for a quality has another form, so whatever asks for the old form does not see it. The load order of the edition is
read as the game reads it: the last plugin with a record wins. For each kind that is left:
- named: its form stands in the list of forms of a script or in a condition, whatever is done with it
- asked: the script text counts it, takes it away or asks whether it is worn, or a condition does. These break, a thing that is only given does not
Read only, no game is needed.
"""
import json
from pathlib import Path
import re
import struct
import sys
import zlib

GEAR = ("WEAP", "ARMO")
TALK = ("SCPT", "QUST", "INFO")
# functions of a condition that take a kind of thing: GetItemCount, GetIsID, GetEquipped
ASKS = {47, 72, 182}
VERBS = rb"(getitemcount|getequipped|removeitem|removeme|getisid|isequipped|unequipitem|equipitem|dropme|drop)\s+\"?([a-z0-9_]+)"


def records(data):
    at = 0
    while at + 20 <= len(data):
        kind, size, flags, form = struct.unpack_from("<4sIII", data, at)
        if kind == b"GRUP":
            at += 20
            continue
        body = data[at + 20:at + 20 + size]
        if flags & 0x40000 and size > 4:
            body = zlib.decompress(body[4:])
        yield kind.decode("latin1"), form, flags, body
        at += 20 + size


def fields(body):
    at, big = 0, None
    while at + 6 <= len(body):
        name, size = struct.unpack_from("<4sH", body, at)
        at += 6
        if name == b"XXXX":
            big = struct.unpack_from("<I", body, at)[0]
            at += size
            continue
        size, big = big or size, None
        yield name, body[at:at + size]
        at += size


def order(pack, game, profile):
    """The plugins of an edition with their bytes, in the order of the game: masters first, then Plugins.txt."""
    catalog = json.loads((pack / "catalog.json").read_text("utf8"))
    arts = catalog["artifacts"]
    mine = next(p for p in catalog["profiles"] if profile in p["artifacts"])
    files = {Path(arts[a]["path"]).name.lower(): pack / arts[a]["source"] for a in mine["artifacts"]
             if arts[a]["path"].lower().endswith((".esp", ".esm"))}
    lines = [l.strip() for l in (pack / arts[profile]["source"]).read_text("utf8", "replace").splitlines()]
    for name in (l.lstrip("*") for l in lines if l and not l.startswith("#")):
        path = files.get(name.lower()) or game / name
        if path.exists():
            yield name, path.read_bytes()
        else:
            print("not found:", name)


def read(plugins):
    gear, talk, names = {}, {}, {}
    for name, data in plugins:
        masters = []
        for kind, form, flags, body in records(data):
            if kind == "TES4":
                masters = [v.rstrip(b"\0").decode("latin1").lower() for n, v in fields(body) if n == b"MAST"] + [name.lower()]
                continue
            if kind not in GEAR + TALK:
                continue
            home = lambda raw: (masters[min(raw >> 24, len(masters) - 1)], raw & 0xFFFFFF)
            key = home(form)
            parts = list(fields(body))
            if kind in GEAR:
                edid = next((v for n, v in parts if n == b"EDID"), b"").rstrip(b"\0").lower()
                gear[key] = dict(kind=kind, name=edid, script=any(n == b"SCRI" for n, _ in parts), by=name, playable=not flags & 0x20)
                names[edid] = key
                continue
            forms = {home(struct.unpack("<I", v)[0]) for n, v in parts if n == b"SCRO" and len(v) == 4}
            asked = set()
            for n, v in parts:
                if n == b"CTDA" and len(v) >= 16:
                    function, first = struct.unpack_from("<HxxI", v, 8)
                    if function in ASKS:
                        asked.add(home(first))
            text = b"\n".join(v.lower() for n, v in parts if n == b"SCTX")
            talk[(kind, key)] = dict(forms=forms | asked, asked=asked, verbs={w for _, w in re.findall(VERBS, text)}, by=name, text=bool(text))
    return gear, talk, names


def main():
    pack, game = Path(sys.argv[1]), Path(sys.argv[2])
    gear, talk, names = read(order(pack, game, sys.argv[3] if len(sys.argv) > 3 else "order-full-ru"))
    named, asked, who = set(), set(), {}
    for (kind, _), t in talk.items():
        here = t["forms"] & gear.keys()
        named |= here
        sure = (t["asked"] & gear.keys()) | {names[w] for w in t["verbs"] if w in names}
        # a script without its text says only which forms it holds, so it counts as one that asks
        sure |= set() if t["text"] or kind != "SCPT" else here
        asked |= sure
        for key in sure:
            who.setdefault(t["by"], set()).add(key)
    scripted = {k for k, g in gear.items() if g["script"]}
    free = gear.keys() - scripted
    print(f"{len(gear)} kinds of weapons and armours, {len(scripted)} of them with a script of their own")
    print(f"named by a script, a quest or a talk: {len(named)}, of them without a script of their own {len(named & free)}")
    print(f"asked for, counted or taken away:     {len(asked)}, of them without a script of their own {len(asked & free)}")
    print(f"left for a quality when every asked and every scripted kind stays ordinary: {len(free - asked)} of {len(gear)}, "
          f"{100 * len(free - asked) / len(gear):.0f} %. With every named one ordinary: {len(free - named)}, {100 * len(free - named) / len(gear):.0f} %")
    for plugin, keys in sorted(who.items(), key=lambda x: -len(x[1]))[:14]:
        print(f"  {len(keys):4}  {plugin}")
    print("asked, some names:", ", ".join(sorted(gear[k]["name"].decode("latin1") for k in asked & free)[:40]))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    main()
