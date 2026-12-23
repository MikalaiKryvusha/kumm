"""Who lives in Oblivion and how they get into the world: komp_world_actors.py <Oblivion.esm> [another plugin ...]. Reads the files only.

Three ways into the world: a point of the world that rolls a list (REFR on LVLC), a creature or a person placed by name (ACRE, ACHR), and
everything else, that is quests, scripts and spells. For each kind: records, how the level is set, how many places. A list leads to its
members through lists inside it. Later plugins replace records of earlier ones only when the number is the same file's, so give one file for
clean numbers. Known answer to compare with: 2482 persons in Oblivion.esm, 251 guards at hero + 10.
"""
from collections import Counter, defaultdict
from pathlib import Path
import struct
import sys
import zlib

KIND = {0: "animals and monsters", 1: "daedra", 2: "undead", 3: "humanoids: goblins, ogres, minotaurs", 4: "horses", 5: "giants"}
actors, lists, placed, points = {}, {}, Counter(), Counter()


def fields(body):
    at = big = 0
    while at + 6 <= len(body):
        tag, size = body[at:at + 4], struct.unpack_from("<H", body, at + 4)[0]
        at += 6
        if tag == b"XXXX":
            big = struct.unpack_from("<I", body, at)[0]
        else:
            size, big = big or size, 0
            yield tag, body[at:at + size]
        at += size


def text(x):
    return x.rstrip(bytes(1)).decode("latin1")


def read(path):
    data = Path(path).read_bytes()
    at = 20 + struct.unpack_from("<I", data, 4)[0]
    while at < len(data):  # a flat walk: a group is entered by stepping over its header
        tag, size = data[at:at + 4], struct.unpack_from("<I", data, at + 4)[0]
        if tag == b"GRUP":
            at += 20
            continue
        if tag in (b"NPC_", b"CREA", b"ACHR", b"ACRE", b"LVLC", b"REFR"):
            flags, form = struct.unpack_from("<II", data, at + 8)
            body = data[at + 20:at + 20 + size]
            if flags & 0x40000:
                body = zlib.decompress(body[4:])
            if tag == b"REFR":  # the base stands near the front, no need to split a million of them
                i = body.find(b"NAME")
                points[struct.unpack_from("<I", body, i + 6)[0]] += 1
            else:
                rows = list(fields(body))
                first = dict(reversed(rows))
                if tag in (b"ACHR", b"ACRE"):
                    placed[struct.unpack("<I", first[b"NAME"])[0]] += 1
                elif tag == b"LVLC":
                    lists[form] = [struct.unpack_from("<hHI", x)[2] for t, x in rows if t == b"LVLO"]
                else:
                    bits, _, _, _, level, _, _ = struct.unpack("<IHHHhHH", first[b"ACBS"])
                    actors[form] = dict(id=text(first.get(b"EDID", b"")), person=tag == b"NPC_", kind=first[b"DATA"][0] if tag == b"CREA" else None,
                                        essential=bool(bits & 2), back=bool(bits & 8), follows=bool(bits & 0x80), level=level, script=b"SCRI" in first)
        at += 20 + size


for name in sys.argv[1:]:
    read(name)


def members(form, seen=()):
    if form in lists:
        return set().union(*(members(x, (*seen, form)) for x in lists[form] if x not in seen)) if form not in seen else set()
    return {form} if form in actors else set()


rolled, points_of = Counter(), defaultdict(set)
for form, n in points.items():
    for x in members(form) if form in lists else ():
        rolled[x] += n
        points_of[x].add(form)


def group(a):
    if not a["person"]:
        return KIND.get(a["kind"], str(a["kind"]))
    e = a["id"].lower()
    for word, names in (("guards, legion", ("guard", "legion")), ("bandits, marauders", ("bandit", "marauder")),
                        ("necromancers, conjurers, vampires", ("necromancer", "conjurer", "vampire")), ("Mythic Dawn", ("mythicdawn",)), ("arena", ("arena",))):
        if any(w in e for w in names):
            return word
    return "other persons"


table = defaultdict(Counter)
for form, a in actors.items():
    t = table[group(a)]
    t["records"] += 1
    t["follow the hero"] += a["follows"]
    t["fixed level"] += not a["follows"]
    t["scripted or essential"] += a["script"] or a["essential"]
    t["in a list of the world"] += rolled[form] > 0
    t["placed by name"] += placed[form]
    t["of them come back"] += placed[form] if a["back"] else 0
    t["neither"] += not rolled[form] and not placed[form]
of_points = Counter()
for form, n in points.items():
    if form in lists:
        who = members(form)
        people = sum(actors[x]["person"] for x in who)
        of_points["persons" if people == len(who) and who else "creatures" if not people and who else "both" if who else "empty"] += n
print("points that roll a list:", sum(of_points.values()), dict(of_points))
for name, t in sorted(table.items(), key=lambda x: -x[1]["records"]):
    print(f"{name}: " + ", ".join(f"{k} {v}" for k, v in t.items()))
for kind in (0, 1, 2, 3, 5):
    fixed = Counter(a["level"] for f, a in actors.items() if a["kind"] == kind and not a["follows"] and rolled[f])
    print(KIND[kind], "· fixed levels in lists", sorted(fixed)[:12], "…", max(fixed, default=None), "·", ", ".join(sorted({a["id"] for f, a in actors.items() if a["kind"] == kind and rolled[f]})[:60])[:900])
