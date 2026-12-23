"""Greetings of one single placed person whose line ends the talk by itself (flag Goodbye of INFO DATA). Oblivion.esm, read only."""
import struct
import zlib
from pathlib import Path

data = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm").read_bytes()
people, placed, found, topics = {}, set(), [], {}


def fields(at, size, flags):
    raw = data[at:at + size]
    raw = zlib.decompress(raw[4:]) if flags & 0x40000 else raw
    p = 0
    while p + 6 <= len(raw):
        n = int.from_bytes(raw[p + 4:p + 6], "little")
        yield raw[p:p + 4], raw[p + 6:p + 6 + n]
        p += 6 + n


def plain(v):
    return v.rstrip(bytes(1)).decode("cp1252", "replace")


def walk(at, end, dial=0):
    while at < end:
        tag, size, flags, form, _ = struct.unpack_from("<4sIIII", data, at)
        if tag == b"GRUP":
            kind = struct.unpack_from("<i", data, at + 12)[0]
            if kind != 0 or data[at + 8:at + 12] in (b"NPC_", b"DIAL", b"CELL", b"WRLD"):
                walk(at + 20, at + size, flags if kind == 7 else dial)
            at += size
            continue
        if tag == b"NPC_":
            people[form] = plain(dict(reversed(list(fields(at + 20, size, flags))))[b"EDID"])
        elif tag == b"ACHR":
            for k, v in fields(at + 20, size, flags):
                if k == b"NAME":
                    placed.add(struct.unpack("<I", v)[0])
        elif tag == b"DIAL":
            topics[form] = plain(next((v for k, v in fields(at + 20, size, flags) if k == b"EDID"), b""))
        elif tag == b"INFO":
            rows = list(fields(at + 20, size, flags))
            info = next((v for k, v in rows if k == b"DATA"), bytes(3))
            conds = [(v[0], struct.unpack_from("<f", v, 4)[0], struct.unpack_from("<H", v, 8)[0], struct.unpack_from("<I", v, 12)[0])
                     for k, v in rows if k in (b"CTDA", b"CTDT")]
            who = [c[3] for c in conds if c[2] == 72 and c[1] == 1]
            text = [plain(v) for k, v in rows if k == b"NAM1"]
            if len(info) > 2 and info[2] & 1 and len(who) == 1:
                found.append((dial, form, who[0], [c for c in conds if c[2] != 72], text))
        at += 20 + size


walk(20 + struct.unpack_from("<I", data, 4)[0], len(data))
print(len(found), "goodbye lines of one person")
greet = [f for f in found if topics.get(f[0]) == "GREETING" and f[2] in placed]
free = [f for f in greet if all(c[2] in (203, 50) and c[1] == 0 for c in f[3])]
print(len(free), "greetings without another condition, person placed")


def show(rows, count):
    for dial, form, who, rest, text in sorted(rows, key=lambda f: -sum(map(len, f[4])))[:count]:
        print("%08X" % who, people.get(who), "%08X" % form, rest, len(text), "|", " ".join(text)[:130])


show(free, 30)
print("--- one more condition")
show([f for f in greet if len(f[3]) == 1 and f not in free], 25)
