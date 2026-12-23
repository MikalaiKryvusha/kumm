"""Where does a person stand in the game data, and which greetings does he have, with quest and stage? greetings.py <base form hex> [<info form hex> ...]"""
import struct
import sys
import zlib
from pathlib import Path

data = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm").read_bytes()
base, wanted = int(sys.argv[1], 16), {int(x, 16) for x in sys.argv[2:]}
cell, topic, topics, quests = [None], [None], {}, {}
infos = []


def fields(at, size, flags):
    raw = data[at:at + size]
    raw = zlib.decompress(raw[4:]) if flags & 0x40000 else raw
    p, big = 0, 0
    while p + 6 <= len(raw):
        k, n = raw[p:p + 4], int.from_bytes(raw[p + 4:p + 6], "little")
        if k == b"XXXX":
            big = int.from_bytes(raw[p + 6:p + 10], "little")
            p += 6 + n
            continue
        n, big = big or n, 0
        yield k, raw[p + 6:p + 6 + n]
        p += 6 + n


def name_of(d):
    return d.get(b"EDID", b"").rstrip(b"\0").decode("cp1252")


def walk(at, end):
    while at < end:
        tag, size, flags, form, _ = struct.unpack_from("<4sIIII", data, at)
        if tag == b"GRUP":
            kind = struct.unpack_from("<i", data, at + 12)[0]
            if kind != 0 or data[at + 8:at + 12] in (b"DIAL", b"CELL", b"WRLD", b"QUST"):
                walk(at + 20, at + size)
            at += size
            continue
        if tag in (b"CELL", b"DIAL", b"QUST"):
            d = dict(reversed(list(fields(at + 20, size, flags))))
            if tag == b"CELL":
                cell[0] = (form, name_of(d), d.get(b"FULL", b"")[:60])
            elif tag == b"DIAL":
                topic[0] = name_of(d)
            else:
                quests[form] = name_of(d)
        elif tag == b"ACHR":
            d = dict(reversed(list(fields(at + 20, size, flags))))
            if struct.unpack_from("<I", d[b"NAME"])[0] == base:
                print("STANDS", "%08X" % form, name_of(d), "flags %X" % flags, "in cell %08X %s %r" % cell[0],
                      "TES %.0f %.0f %.0f" % struct.unpack_from("<3f", d[b"DATA"]), "parent" if b"XESP" in d else "")
        elif tag == b"INFO":
            f = list(fields(at + 20, size, flags))
            conds = [(v[0], round(struct.unpack_from("<f", v, 4)[0], 1), struct.unpack_from("<H", v, 8)[0],
                      "%X" % struct.unpack_from("<I", v, 12)[0], struct.unpack_from("<I", v, 16)[0]) for k, v in f if k in (b"CTDA", b"CTDT") and len(v) >= 20]
            mine = any(c[2] == 72 and int(c[3], 16) == base for c in conds)
            if form in wanted or mine and topic[0] in ("GREETING", "HELLO"):
                quest = next((struct.unpack_from("<I", v)[0] for k, v in f if k == b"QSTI"), 0)
                infos.append((form in wanted, topic[0], "%08X" % form, quest, [c for c in conds if c[2] != 72]))
        at += 20 + size


walk(20 + struct.unpack_from("<I", data, 4)[0], len(data))
print("functions: 58 GetStage, 59 GetStageDone, 50 GetTalkedToPC, 67 GetInCell, 203 GetIsPlayableRace?, 74 GetGlobalValue, 79 GetQuestVariable")
for special, t, form, quest, conds in sorted(infos, key=lambda x: (not x[0], len(x[4])))[:26]:
    print("WANTED" if special else "      ", t, form, quests.get(quest, "%08X" % quest), conds)
