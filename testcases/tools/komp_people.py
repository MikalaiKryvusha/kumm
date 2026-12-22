"""People of Oblivion.esm as targets for a test: form, name, health, level, arrows they carry. Read only.

Usage: python komp_people.py <start of the editor ID, or *> [lowest health] [highest health]
Health is the number of the record. A person who levels with the hero gets another one in the game (level column «hero+n»).
"""
from pathlib import Path
import struct
import sys
import zlib

PLUGIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")
raw = PLUGIN.read_bytes()


def fields(body):
    at, long = 0, None
    while at + 6 <= len(body):
        tag, n = struct.unpack_from("<4sH", body, at)
        at += 6
        if tag == b"XXXX":
            long = struct.unpack_from("<I", body, at)[0]
            at += n
            continue
        n, long = long or n, None
        yield tag, body[at:at + n]
        at += n


def records(at, end, wanted):
    while at < end:
        tag, size = struct.unpack_from("<4sI", raw, at)
        if tag == b"GRUP":
            label, kind = struct.unpack_from("<4sI", raw, at + 8)
            if kind or label in wanted:
                yield from records(at + 20, at + size, wanted)
            at += size
            continue
        flags, form = struct.unpack_from("<II", raw, at + 8)
        body = raw[at + 20:at + 20 + size]
        yield tag, form, list(fields(zlib.decompress(body[4:]) if flags & 0x40000 else body))
        at += 20 + size


def name(row):
    return dict(row).get(b"EDID", b"").rstrip(b"\0").decode("latin1")


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    start = 20 + struct.unpack_from("<I", raw, 4)[0]
    arrows, people = {}, []
    for tag, form, row in records(start, len(raw), (b"NPC_", b"AMMO")):
        if tag == b"AMMO":
            arrows[form] = name(row)
        elif tag == b"NPC_":
            people.append((form, row))
    low, high = (int(x) for x in (sys.argv[2:4] if len(sys.argv) > 3 else (0, 1 << 30)))
    for form, row in people:
        parts = dict(row)
        data, stats = parts.get(b"DATA", b""), parts.get(b"ACBS", b"")
        if len(data) < 25 or len(stats) < 16:
            continue
        health = struct.unpack_from("<I", data, 21)[0]
        flags, level = struct.unpack_from("<I", stats)[0], struct.unpack_from("<h", stats, 10)[0]
        if not low <= health <= high or sys.argv[1] != "*" and not name(row).lower().startswith(sys.argv[1].lower()):
            continue
        items = [struct.unpack("<Ii", v) for t, v in row if t == b"CNTO"]
        print(f"{form:08X} {name(row)} health={health} level={'hero' if flags & 0x80 else ''}{level:+d}",
              f"{'essential ' if flags & 2 else ''}arrows={[arrows[i] for i, _ in items if i in arrows]}")


if __name__ == "__main__":
    main()
