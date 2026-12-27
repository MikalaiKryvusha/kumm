"""Places, lamps, weathers and spells for the shots of film 4, read from plugins. Read only, no game. Units are those of the game, 70 to a metre.

  places.py places             outdoor clusters of new objects of Little Locations and the ruins of Sutch: size, own lights, people, the way to the nearest road lantern
  places.py lamps              the lanterns along the roads in rows, gaps under 128 m
  places.py streets            the straight street of up to 90 m with the most new lamps, for each world of the towns
  places.py halls              the largest rooms of Ayleid ruins by their own room pieces
  places.py arena              the fighters of ArenaInfinitum.esp with class and spells
  places.py weather            the weathers for the console line `fw`, and the cells of the Arena
  places.py spells             fire, frost and shock at a target: form, strength, area
  places.py counts <pack>      the numbers in the captions, counted in the files of a pack (catalog.json and payload) and not in the installed game

A road lantern is an activator, base 000011F9 `AnvilDockLampSound01`: a search for «lantern» or for LIGH records misses it.
[TESTED: 27 December 2026 · all commands on Oblivion.esm and the plugins of f17. The 418 lights of the check of 12 December come out again · no place was seen in the game]
"""
import collections
import json
import math
from pathlib import Path
import struct
import sys
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "OblivionRemastered/tools/pack050"))
import plugin_file as P  # noqa: E402

DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
TAMRIEL, LANTERN, METRE = ("oblivion.esm", 0x3C), "AnvilDockLampSound01", 70
PLACED = (b"REFR", b"ACHR", b"ACRE")
DELETED, HIDDEN = 0x20, 0x800
ESM, TOWNS = "Oblivion.esm", ("RealLightsImperialCity.esp", "RRL - Skingrad.esp", "RRL - Cheydinhal.esp", "RRL - Bruma.esp")


def row(body):
    out = {}
    for key, value, _ in P.fields(body):
        out.setdefault(key, value)
    return out


def word(fields, key=b"EDID"):
    return fields.get(key, b"").split(b"\0")[0].decode("cp1252", "replace")


def number(value, at=0):
    return struct.unpack_from("<I", value, at)[0]


def nodes(data, name):
    """(world, tag, form, flags, body) of every record, world is the form of the world space it lies in or None. And the resolver of this plugin."""
    form = P.resolver(data, name)

    def inside(at, end, world):
        while at < end:
            tag, size, flags, raw, _ = P.HEAD.unpack_from(data, at)
            if tag == b"GRUP":
                yield from inside(at + P.HEAD.size, at + size, form(flags) if raw == 1 else world)
                at += size
                continue
            body = data[at + P.HEAD.size:at + P.HEAD.size + size]
            yield world, tag, form(raw), flags, zlib.decompress(body[4:]) if flags & P.COMPRESSED else body
            at += P.HEAD.size + size
    return inside(0, len(data), None), form


class Pack:
    """Bases of all plugins read so far: form -> (type, editor id, model)."""

    def __init__(self, *names):
        self.base = {}
        for name in names:
            self.read(name)

    def read(self, name, file=None):
        """The objects this plugin adds: (world, form, base form, x, y, z, fields, flags)."""
        records, form = nodes(Path(file or DATA / name).read_bytes(), Path(name).name)
        found = []
        for world, tag, own, flags, body in records:
            if tag in PLACED:
                f = row(body)
                if own[0] == Path(name).name.lower() and b"DATA" in f and b"NAME" in f and not flags & DELETED:
                    found.append((world, own, form(number(f[b"NAME"])), *struct.unpack("<3f", f[b"DATA"][:12]), f, flags))
            elif tag not in (b"CELL", b"LAND", b"PGRD", b"DIAL", b"INFO", b"TES4", b"WRLD"):
                f = row(body)
                self.base[own] = (tag.decode(), word(f), word(f, b"MODL"))
        return found

    def kind(self, thing):
        return self.base.get(thing[2], ("?", "?", ""))

    def lamp(self, thing):
        kind, name, _ = self.kind(thing)
        return "light" if kind == "LIGH" else "lantern" if name == LANTERN else ""


def clusters(points, link):
    """Single link over a grid, each object looks at nine squares."""
    grid = collections.defaultdict(list)
    for i, p in enumerate(points):
        grid[int(p[3] // link), int(p[4] // link)].append(i)
    seen, out = set(), []
    for start in range(len(points)):
        if start in seen:
            continue
        seen.add(start)
        heap, group = [start], []
        while heap:
            i = heap.pop()
            group.append(points[i])
            x, y = points[i][3:5]
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    for j in grid.get((int(x // link) + a, int(y // link) + b), ()):
                        if j not in seen and math.dist((x, y), points[j][3:5]) < link:
                            seen.add(j)
                            heap.append(j)
        out.append(group)
    return sorted(out, key=len, reverse=True)


def middle(group):
    return [sum(p[k] for p in group) / len(group) for k in (3, 4, 5)]


def span(group):
    return max(max(p[k] for p in group) - min(p[k] for p in group) for k in (3, 4)) / METRE


def road(pack):
    """One point for each lantern of the roads, a light on the same post does not count again."""
    out = []
    for name in ("Lanterns of Cyrodiil.esp", "Lumiere.esp"):
        for p in pack.read(name):
            if p[0] == TAMRIEL and pack.lamp(p) and not any(math.dist(p[3:5], q[3:5]) < 300 for q in out):
                out.append(p)
    return out


def places():
    pack = Pack(ESM, "DLCShiveringIsles.esp", "Knights.esp", "AltarESPMain.esp")
    lamps = road(pack)
    for name in ("LittleLocations.esp", "SutchRuins.esp"):
        groups = clusters([p for p in pack.read(name) if p[0] == TAMRIEL and not p[7] & HIDDEN], 2500)
        print(f"\n{name}: {sum(map(len, groups))} new outdoor objects in {len(groups)} places")
        for g in groups[:45]:
            x, y, z = middle(g)
            kinds, names = collections.Counter(pack.kind(p)[0] for p in g), collections.Counter(pack.kind(p)[1] for p in g)
            print(f"{len(g):4d} at {x:8.0f} {y:8.0f} {z:6.0f}  span {span(g):4.0f} m  lights {kinds['LIGH']:2d} people {kinds['NPC_']} beasts {kinds['CREA'] + kinds['LVLC']}  "
                  f"lantern {min(math.dist((x, y), q[3:5]) for q in lamps) / METRE:4.0f} m  {', '.join(f'{n} {c}' for n, c in names.most_common(5))}")


def lamps():
    points = road(Pack(ESM, "AltarESPMain.esp"))
    print("lanterns along the roads:", len(points))
    for g in clusters(points, 9000)[:12]:
        print(f"{len(g):4d} over {span(g):5.0f} m around {' '.join(f'{v:.0f}' for v in middle(g))}  " + " ".join(f"({p[3]:.0f},{p[4]:.0f},{p[5]:.0f})" for p in g[:6]))


def streets():
    pack = Pack(ESM, "AltarESPMain.esp")
    worlds = {own: word(row(body)) for _, tag, own, _, body in nodes((DATA / ESM).read_bytes(), ESM)[0] if tag == b"WRLD"}
    rows = collections.defaultdict(list)
    for name in TOWNS:
        for p in pack.read(name):
            if p[0] and pack.lamp(p):
                rows[worlds.get(p[0], str(p[0]))].append(p)
    for world, points in sorted(rows.items(), key=lambda r: -len(r[1])):
        best = (0,)
        for a in points:
            for b in points:
                d = math.dist(a[3:5], b[3:5])
                if 1800 < d < 6300 and abs(a[5] - b[5]) < 900:
                    ux, uy = (b[3] - a[3]) / d, (b[4] - a[4]) / d
                    on = sum(1 for p in points if -50 <= (p[3] - a[3]) * ux + (p[4] - a[4]) * uy <= d + 50 and abs((p[4] - a[4]) * ux - (p[3] - a[3]) * uy) < 420)
                    if (on, -d) > best[:2]:
                        best = (on, -d, a, b)
        if best[0] > 3:
            print(f"{world:26s} {len(points):3d} lamps, {best[0]:2d} of them in {-best[1] / METRE:3.0f} m from " + " to ".join(" ".join(f"{v:.0f}" for v in p[3:6]) for p in best[2:]))


def halls():
    pack, found = Pack(ESM), collections.defaultdict(list)
    records, form = nodes((DATA / ESM).read_bytes(), ESM)
    cell = None
    for world, tag, _, _, body in records:
        if tag == b"CELL":
            f = row(body)
            cell = word(f) if world is None and f.get(b"DATA", b"\0")[0] & 1 else None
        elif tag == b"REFR" and cell:
            f = row(body)
            base = pack.base.get(form(number(f[b"NAME"])), ("?", "?", "")) if b"NAME" in f else ("?", "?", "")
            if base[1].startswith(("ARRm", "ARWHall")) and b"DATA" in f:
                found[cell].append((0, 0, base[1], *struct.unpack("<3f", f[b"DATA"][:12])))
    out = []
    for name, parts in found.items():
        near = [p for p in parts if math.dist(p[3:6], max(parts, key=lambda q: sum(math.dist(q[3:6], o[3:6]) < 2200 for o in parts))[3:6]) < 2200]
        out.append((sum("Column" in p[2] for p in near), len(near), name, middle(near)))
    for columns, n, name, at in sorted(out, reverse=True)[:12]:
        print(f"{name:24s} {columns:3d} columns, {n:3d} pieces around {' '.join(f'{v:.0f}' for v in at)}")


def arena():
    names = {own: word(row(body)) for _, tag, own, _, body in nodes((DATA / ESM).read_bytes(), ESM)[0] if tag in (b"CLAS", b"SPEL")}
    records, form = nodes((DATA / "ArenaInfinitum.esp").read_bytes(), "ArenaInfinitum.esp")
    records = [(tag, own, list(P.fields(body))) for _, tag, own, _, body in records if tag in (b"SPEL", b"NPC_")]
    names.update({own: next(v.rstrip(b"\0").decode("cp1252") for k, v, _ in f if k == b"EDID") for tag, own, f in records if tag == b"SPEL"})
    for tag, own, f in records:
        if tag == b"NPC_":
            one = {k: v for k, v, _ in f}
            print("%06X" % own[1], word(one), "·", names.get(form(number(one[b"CNAM"])), ""), "·", ", ".join(names.get(form(number(v)), "?") for k, v, _ in f if k == b"SPLO"))


def weather():
    for _, tag, own, _, body in nodes((DATA / ESM).read_bytes(), ESM)[0]:
        f = row(body) if tag in (b"WTHR", b"CELL") else {}
        if tag == b"WTHR":
            print(f"fw {own[1]:08X}  {word(f):30s} wind {f[b'DATA'][0]:3d}")
        elif tag == b"CELL" and "arena" in word(f).lower() and f.get(b"DATA", b"\0")[0] & 0x81 == 0x81:
            print(f"cell {own[1]:08X}  {word(f)}, inside, behaves like outdoor", "climate %08X" % number(f[b"XCCM"]) if b"XCCM" in f else "")


def spells():
    for _, tag, own, _, body in nodes((DATA / ESM).read_bytes(), ESM)[0]:
        if tag == b"SPEL":
            f = list(P.fields(body))
            effects = [struct.unpack_from("<4s5I", v) for k, v, _ in f if k == b"EFIT"]
            one = {k: v for k, v, _ in f}
            if effects and effects[0][0] in (b"FIDG", b"FRDG", b"SHDG") and effects[0][4] == 2 and word(one).startswith("Standard"):
                print(f"{own[1]:08X}  {word(one):44s} {effects[0][0].decode()} strength {effects[0][1]:3d} area {effects[0][2]:2d} for {effects[0][3]} s")


def counts(folder):
    folder = Path(folder)
    catalog = json.loads((folder / "catalog.json").read_text("utf-8-sig"))
    files = catalog["artifacts"]
    for profile in catalog["profiles"]:
        if profile["id"] != "full":
            continue
        pack, lit = Pack(*(n for n in catalog["stockPlugins"] if (DATA / n).exists())), collections.Counter()
        for key in profile["artifacts"]:
            path = files[key]["path"]
            if path.lower().endswith((".esp", ".esm")):
                things = pack.read(Path(path).name, folder / files[key]["source"])
                lit.update(pack.lamp(p) for p in things if not p[7] & HIDDEN and b"XESP" not in p[6])
                if path.endswith("/LittleLocations.esp"):
                    places = clusters([p for p in things if p[0] == TAMRIEL and not p[7] & HIDDEN], 2500)
        print(profile["language"], "· lights", lit["light"], "· lanterns", lit["lantern"], "· together", lit["light"] + lit["lantern"],
              "· new places", len(places), "· of three objects or more", sum(len(g) >= 3 for g in places))


if __name__ == "__main__":
    commands = {f.__name__: f for f in (places, lamps, streets, halls, arena, weather, spells, counts)}
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]](*sys.argv[2:])
