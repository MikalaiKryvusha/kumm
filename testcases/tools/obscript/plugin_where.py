"""where.py PLUGIN NUMBER ...   place of references of an installed plugin: record, base, cell or world, x y z and the turn. Reads the file only."""
import math, struct, sys, zlib
from pathlib import Path

DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
plugin, wanted = sys.argv[1], {int(x, 16) & 0xffffff for x in sys.argv[2:]}
raw = (DATA/plugin).read_bytes() if (DATA/plugin).is_file() else b""
HEAD = struct.Struct("<4sIIII")


def fields(body):
    at = 0
    while at + 6 <= len(body):
        tag, size = struct.unpack_from("<4sH", body, at)
        yield tag.decode("latin1"), body[at+6:at+6+size]
        at += 6 + size


def walk(at, end, world, cell):
    while at < end:
        tag, size, flags, key, _ = HEAD.unpack_from(raw, at)
        if tag == b"GRUP":
            kind = key
            w = flags if kind == 1 else world
            c = flags if kind in (6, 8, 9, 10) else cell
            yield from walk(at + 20, at + size, w, c)
            at += size
            continue
        if key & 0xffffff in wanted:
            body = raw[at+20:at+20+size]
            if flags & 0x40000:
                body = zlib.decompress(body[4:])
            yield tag.decode(), key, world, cell, dict(fields(body))
        at += 20 + size


for tag, key, world, cell, f in walk(0, len(raw), None, None):
    line = f"{key:08X} {tag} {f.get('EDID', b'').rstrip(bytes(1)).decode('latin1')} {f.get('FULL', b'').rstrip(bytes(1)).decode('cp1251', 'replace')}"
    if "NAME" in f and len(f["NAME"]) == 4:
        line += f" base {struct.unpack('<I', f['NAME'])[0]:08X}"
    if "DATA" in f and len(f["DATA"]) == 24:
        x, y, z, *_, turn = struct.unpack("<6f", f["DATA"])
        line += f" at {x:.0f} {y:.0f} {z:.0f} turn {math.degrees(turn):.0f} cell {int(x//4096)} {int(y//4096)}"
    print(line, "world", world and f"{world:08X}", "in", cell and f"{cell:08X}")
