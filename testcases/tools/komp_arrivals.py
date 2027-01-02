"""Doors that put the hero on something the ground does not know: komp_arrivals.py PACK PLUGIN...   PACK is .work/komp051/dNN, GAME the stock folder

Behind a door the game sets the hero down on its navigation mesh, 497E050 on 1.512.105.0. A quay or a balcony a mod has built is not on that mesh, so the hero
lands below it: in the water behind the inn of Anvil, bug 327, on the ground under a balcony, bug 353. The files show who is in danger: the marker of the door stands
higher over the ground than a threshold. For every door of the named plugins that leads outdoors into Tamriel this prints the marker, the height of the ground under it
by the LAND records (the last plugin of the order wins) and the difference, the highest first. What stands high has to be walked through once in the game.
An arrival in another open world, a district of the capital, has no height here and is named apart.
One walk over Oblivion.esm and one over every plugin, about a minute. [TESTED: 2027-01-02 · d62 · testcases/reports/2027-01-02_coord75.md#arrivals]
"""
import json
import os
import runpy
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
F = runpy.run_path(str(ROOT / ".work/ft_060_d16/tools/pack050/plugin_file.py"))
DATA = "OblivionRemastered/Content/Dev/ObvData/Data/"
TAMRIEL, HIGH = ("oblivion.esm", 0x3C), 48


def rows(record):
    return {k: v for k, v, _ in F["fields"](record.body)}


def outdoors(data, name, wanted=None):
    """(ground, doors): {cell x y: LAND heights}, {door: (its target, where it puts the hero, the world it stands in, None indoors)}. The groups tell the world and the cell."""
    ground, doors, head = {}, {}, F["HEAD"]
    resolve = F["resolver"](data, name)

    def inside(at, end, world, cell):
        while at < end:
            tag, size, flags, raw, _ = head.unpack_from(data, at)
            if tag == b"GRUP":
                inside(at + head.size, at + size, resolve(flags) if raw == 1 else world, cell)
                at += size
                continue
            stop = at + head.size + size
            if tag in (b"CELL", b"LAND", b"REFR"):
                body = data[at + head.size:stop]
                if flags & F["COMPRESSED"]:
                    body = F["zlib"].decompress(body[4:])
                if tag == b"CELL":
                    d = {k: v for k, v, _ in F["fields"](body)}
                    cell = struct.unpack_from("<ii", d[b"XCLC"]) if b"XCLC" in d else None
                elif tag == b"LAND" and world == TAMRIEL and cell and (wanted is None or cell in wanted):
                    d = {k: v for k, v, _ in F["fields"](body)}
                    if b"VHGT" in d:
                        ground[cell] = heights(d[b"VHGT"])
                elif tag == b"REFR" and b"XTEL" in body:
                    d = {k: v for k, v, _ in F["fields"](body)}
                    if b"XTEL" in d:
                        doors[resolve(raw)] = resolve(struct.unpack_from("<I", d[b"XTEL"])[0]), struct.unpack_from("<3f", d[b"XTEL"], 4), world
            at = stop
    inside(0, len(data), None, None)
    return ground, doors


def heights(v):
    """33 x 33 heights of a cell: a start, then steps, each row begins from the one before. One step is 8 units."""
    base, at, table = struct.unpack_from("<f", v)[0], 4, []
    for _ in range(33):
        row, here = [], base
        for column in range(33):
            here += struct.unpack_from("b", v, at)[0]
            if column == 0:
                base = here
            row.append(here * 8)
            at += 1
        table.append(row)
    return table


def height(ground, x, y):
    cell = int(x // 4096), int(y // 4096)
    if cell not in ground:
        return None
    u, v = (x - cell[0] * 4096) / 128, (y - cell[1] * 4096) / 128
    i, j = min(int(u), 31), min(int(v), 31)
    u, v, t = u - i, v - j, ground[cell]
    return t[j][i] * (1 - u) * (1 - v) + t[j][i + 1] * u * (1 - v) + t[j + 1][i] * (1 - u) * v + t[j + 1][i + 1] * u * v


def main(pack, names):
    catalog = json.loads((pack / "catalog.json").read_bytes())
    files = {v["path"].rsplit("/", 1)[-1].lower(): v for v in catalog["artifacts"].values() if v["path"].startswith(DATA)}
    doors, lands = {}, []
    for name in names:
        ground, found = outdoors((pack / files[name.lower()]["source"]).read_bytes(), name)
        doors.update(found)
        lands.append(ground)
    points = [(door, target, at) for door, (target, at, _) in doors.items() if target in doors and doors[target][2] == TAMRIEL]
    for door, (target, at, _) in doors.items():
        if target in doors and doors[target][2] not in (None, TAMRIEL):
            print(f"{door[0]}:{door[1]:06X} -> {target[1]:06X}  {at[0]:.0f} {at[1]:.0f} {at[2]:.0f}  another world {doors[target][2][1]:06X}")
    wanted = {(int(x // 4096), int(y // 4096)) for _, _, (x, y, _) in points}
    ground = outdoors((Path(os.environ["GAME"]) / DATA / "Oblivion.esm").read_bytes(), "Oblivion.esm", wanted)[0]
    for more in lands:
        ground.update(more)
    table = [(z - h if (h := height(ground, x, y)) is not None else None, door, target, (x, y, z), h) for door, target, (x, y, z) in points]
    for over, door, target, (x, y, z), h in sorted(table, key=lambda r: -(r[0] if r[0] is not None else 1e9)):
        mark = "no ground" if over is None else "HIGH" if over > HIGH else ""
        print(f"{door[0]}:{door[1]:06X} -> {target[1]:06X}  {x:.0f} {y:.0f} {z:.0f}  ground {'-' if h is None else round(h)}  over {'-' if over is None else round(over)}  {mark}")
    print(len(table), "arrivals outdoors,", sum(r[0] is None or r[0] > HIGH for r in table), "to be walked")


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2:])
