"""List spells with Invisibility or Chameleon in Oblivion.esm, and the creatures and NPC that own them. Read only, one pass over four record groups."""
import collections
import struct
import zlib

ESM = "D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm"
WANT = {b"INVI", b"CHML"}
RANGE = ("self", "touch", "target")


def fields(body):
    at, big = 0, 0
    while at < len(body):
        kind, size = body[at:at + 4], struct.unpack_from("<H", body, at + 4)[0]
        at += 6
        if kind == b"XXXX":
            big = struct.unpack_from("<I", body, at)[0]
            at += size
            continue
        size, big = big or size, 0
        yield kind, body[at:at + size]
        at += size


def records(data, start, end):
    at = start
    while at < end:
        kind, size, flags, form = struct.unpack_from("<4sIII", data, at)
        if kind == b"GRUP":
            yield from records(data, at + 20, at + size)
            at += size
            continue
        body = data[at + 20:at + 20 + size]
        if flags & 0x40000:
            body = zlib.decompress(body[4:])
        yield kind, form, body
        at += 20 + size


data = open(ESM, "rb").read()
at = 20 + struct.unpack_from("<I", data, 4)[0]
groups = {}
while at < len(data):
    size, label = struct.unpack_from("<I4s", data, at + 4)
    groups[label] = (at + 20, at + size)
    at += size
spells = {}
for label in (b"SPEL", b"ENCH", b"ALCH", b"SGST"):
    for kind, form, body in records(data, *groups[label]):
        name, hits = "", []
        for k, v in fields(body):
            if k == b"EDID":
                name = v[:-1].decode("cp1252")
            elif k == b"EFIT" and v[:4] in WANT:
                mag, area, dur, how = struct.unpack_from("<IIII", v, 4)
                hits.append((v[:4].decode(), mag, dur, RANGE[how]))
        if hits:
            spells[form] = (label.decode(), name, hits)
print("other than self:")
for form, row in spells.items():
    if any(h[3] != "self" for h in row[2]):
        print(f"  {form:08X}", *row)
owners = collections.defaultdict(list)
for label in (b"CREA", b"NPC_"):
    for kind, form, body in records(data, *groups[label]):
        name, own = "", []
        for k, v in fields(body):
            if k == b"EDID":
                name = v[:-1].decode("cp1252")
            elif k in (b"SPLO", b"CNTO") and struct.unpack_from("<I", v)[0] in spells:
                own.append(struct.unpack_from("<I", v)[0])
        for s in own:
            owners[s].append((label.decode(), f"{form:08X}", name))
print("owners:")
for s, who in owners.items():
    print(f"  {s:08X}", *spells[s], len(who), who[:5])
