"""Who is in the street at which hour, by the schedules of the game: komp_who_is_outside.py [PLUGIN]   Oblivion.esm of the installed game by default

For every town and every village: the people whose packages lead into its streets at all, and how many of them stand outside at noon and in the evening. The package of an
hour is the first one of the person without a condition whose schedule holds that hour, a package with a condition is left out, a quest may change the day. A place is the
world of a town, or in Tamriel the nearest marker of the map. Guards are counted apart.
Work: one pass over the plugin, about three seconds, nothing is written. The counts of 2 January 2027 were not compared with people seen in the game. [NOT-TESTED]
"""
from collections import defaultdict
import math
import struct
import sys
import zlib

PLUGIN = sys.argv[1] if len(sys.argv) > 1 else "D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm"
HOURS = (12, 18, 19, 20, 21)
HEAD = struct.Struct("<4sIIII")
WANT = {b"NPC_", b"PACK", b"ACHR", b"REFR", b"CELL", b"WRLD"}
TAMRIEL = 0x3C


def fields(body):
    at, big = 0, None
    while at < len(body):
        tag, size = struct.unpack_from("<4sH", body, at)
        at += 6
        if tag == b"XXXX":
            big = struct.unpack_from("<I", body, at)[0]
            at += size
            continue
        size, big = (size if big is None else big), None
        yield tag, body[at:at + size]
        at += size


def word(value):
    return value.rstrip(b"\0").decode("cp1252")


data = open(PLUGIN, "rb").read()
people, packs, placed, spots, cells, worlds, marks = {}, {}, {}, {}, {}, {}, []


def keep(tag, form, body, world):
    row = list(fields(body))
    get = dict(reversed(row))
    if tag == b"NPC_":
        people[form] = word(get.get(b"EDID", b"")), word(get.get(b"FULL", b"")), [struct.unpack("<I", v[:4])[0] for t, v in row if t == b"PKID"]
    elif tag == b"PACK":
        packs[form] = get.get(b"PKDT"), get.get(b"PLDT"), get.get(b"PSDT"), any(t in (b"CTDA", b"CTDT") for t, _ in row)
    elif tag == b"CELL":
        cells[form] = world
    elif tag == b"WRLD":
        worlds[form] = word(get.get(b"FULL", b"")) or word(get.get(b"EDID", b""))
    else:
        x, y = struct.unpack_from("<2f", get[b"DATA"]) if b"DATA" in get else (0, 0)
        spots[form] = world, x, y
        if tag == b"ACHR":
            placed.setdefault(struct.unpack("<I", get[b"NAME"][:4])[0], form)
        elif b"XMRK" in get and world == TAMRIEL:
            marks.append((x, y, word(get.get(b"FULL", b""))))


def read(at, end, world):
    while at < end:
        tag, size, flags, form, _ = HEAD.unpack_from(data, at)
        if tag == b"GRUP":      # its label stands in the place of the flags, its kind in that of the form
            if form or data[at + 8:at + 12] in WANT:
                read(at + 20, at + size, flags if form == 1 else world)
            at += size
            continue
        if tag in WANT:
            body = data[at + 20:at + 20 + size]
            keep(tag, form, zlib.decompress(body[4:]) if flags & 0x40000 else body, world)
        at += 20 + size


read(0, len(data), None)


def place(pack, body):
    """The street a package leads to, or None for a room and for a place nobody can name."""
    where = pack[1]
    if not where:
        return None
    kind, form = struct.unpack_from("<iI", where)
    if kind == 3:
        form, kind = body, 0
    if kind == 0 and form in spots:
        world, x, y = spots[form]
        if world == TAMRIEL and marks:
            far, name = min((math.hypot(x - a, y - b), n) for a, b, n in marks)
            return f"{name} · Tamriel" if far < 6000 else None
        return worlds.get(world)
    return worlds.get(cells[form]) if kind == 1 and cells.get(form) else None


def holds(pack, hour):
    if pack[3] or not pack[2]:
        return False
    start, length = struct.unpack_from("<b", pack[2], 3)[0], struct.unpack_from("<i", pack[2], 4)[0]
    return start < 0 or length <= 0 or (hour - start) % 24 < length


live, out = defaultdict(set), defaultdict(lambda: defaultdict(set))
for person, (name, full, list_) in people.items():
    body = placed.get(person)
    if body is None:
        continue
    own = [packs[p] for p in list_ if p in packs]
    for pack in own:
        if street := place(pack, body):
            live[street].add(person)
    for hour in HOURS:
        now = next((p for p in own if holds(p, hour)), None)
        if now and (street := place(now, body)):
            out[street][hour].add(person)


def guard(person):
    return any(w in (people[person][0] + people[person][1]).lower() for w in ("guard", "watch", "legion"))


def both(group):
    return f"{sum(not guard(p) for p in group)}+{sum(map(guard, group))}"


print(len(people), "people,", len(packs), "packages,", len(placed), "placed persons,", len(marks), "markers")
print("place | people who come into the street at all + guards |", " | ".join(f"{h}:00" for h in HOURS))
for street in sorted(live, key=lambda s: -sum(1 for h in HOURS[1:] for p in out[s][h] if not guard(p)))[:26]:
    print(street, "|", both(live[street]), "|", " | ".join(both(out[street][h]) for h in HOURS))
