"""List what a soul test needs from the installed load order: soul trap spells, creatures by soul size, soul gems. Read only.

Usage: python komp_soul_records.py [spells|creatures|gems]
The last plugin that carries a record wins, as in the game. Form IDs are printed for the console, with the plugin's place
in the load order as the first byte.
"""
from pathlib import Path
import struct
import sys
import zlib

DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")


def fields(raw, at):
    size, flags = struct.unpack_from("<II", raw, at + 4)
    body = raw[at + 20:at + 20 + size]
    if flags & 0x40000:
        body = zlib.decompress(body[4:])
    out, p, long = [], 0, None
    while p < len(body):
        tag, n = struct.unpack_from("<4sH", body, p)
        if tag == b"XXXX":
            long = struct.unpack_from("<I", body, p + 6)[0]
        else:
            n, long = long or n, None
            out.append((tag, body[p + 6:p + 6 + n]))
        p += 6 + n
    return out


def records(wanted):
    """form -> (plugin, fields) after the whole load order."""
    order = [x.strip() for x in (DATA / "Plugins.txt").read_text("utf-8-sig").splitlines() if x.strip() and x[0] != "#"]
    place, found = {n.lower(): i for i, n in enumerate(order)}, {}
    for name in order:
        raw = (DATA / name).read_bytes()
        at = 20 + struct.unpack_from("<I", raw, 4)[0]
        masters = [v.rstrip(b"\0").decode("latin1") for t, v in fields(raw, 0) if t == b"MAST"] + [name]
        while at < len(raw):
            _, size, label = struct.unpack_from("<4sI4s", raw, at)
            if label == wanted:
                p = at + 20
                while p < at + size:
                    length, _, form = struct.unpack_from("<III", raw, p + 4)
                    owner = masters[min(form >> 24, len(masters) - 1)]
                    found[place[owner.lower()] << 24 | form & 0xffffff] = name, fields(raw, p)
                    p += 20 + length
            at += size
    return found


def text(row, tag):
    return next((v.rstrip(b"\0").decode("cp1252", "replace") for t, v in row if t == tag), "")


def main(what):
    if what == "spells":
        for form, (plugin, row) in sorted(records(b"SPEL").items()):
            effects = [v for t, v in row if t == b"EFIT"]
            if any(v[:4] == b"STRP" for v in effects):
                kind, cost, level = struct.unpack_from("<III", next(v for t, v in row if t == b"SPIT"))
                print(f"{form:08X} {text(row, b'EDID'):32} type {kind} cost {cost:4} level {level}",
                      *(f"{v[:4].decode()} mag {m} area {a} s {s} range {r}" for v in effects for m, a, s, r in [struct.unpack_from("<IIII", v, 4)]), plugin)
    elif what == "creatures":
        for form, (plugin, row) in sorted(records(b"CREA").items(), key=lambda x: (next(v for t, v in x[1][1] if t == b"DATA")[4], x[0])):
            data = next(v for t, v in row if t == b"DATA")
            print(f"soul {data[4]} {form:08X} {text(row, b'EDID'):40} health {struct.unpack_from('<H', data, 6)[0]:4} {plugin}")
    elif what == "gems":
        for form, (plugin, row) in sorted(records(b"SLGM").items()):
            value = {t: v[0] for t, v in row if t in (b"SOUL", b"SLCP")}
            print(f"{form:08X} {text(row, b'EDID'):32} soul {value.get(b'SOUL')} capacity {value.get(b'SLCP')} {plugin}")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) == 2 else "")
