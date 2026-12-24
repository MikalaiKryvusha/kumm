"""Whom a hero meets in a dungeon of Full, read from the finished load order: the points that roll a levelled list and what the list gives.

  komp_dungeon_points.py <composed pack> <en|ru> <level of the hero> <cell> [<cell> ...]     about eight seconds, the cells by their names, Vilverin03

The threat level of the cell, XTLI, is added as the game does it: easy -3, medium 0, hard +3, never below 1, KUMM bug 290. In front of an arrow stands who comes
without it. A list without «all levels» gives its highest step alone, so such a point leaves nothing to chance. A creature «hero-1» follows the hero by itself.
[TESTED: 2026-12-24 · the creatures of Veyond04 and FortFacian02 foretold and met · testcases/reports/2026-12-24_komp046_threat.md]
"""
from collections import Counter
from pathlib import Path
import runpy
import struct
import sys

GONE = runpy.run_path(str(Path(__file__).resolve().parent / "komp_plugin_gone.py"))
FILE, text = GONE["FILE"], GONE["text"]
STEP, WORD = {1: -3, 3: 3}, {1: "easy", 2: "medium", 3: "hard"}
GRUP, CHILDREN, COMPRESSED, DELETED, ALL_LEVELS = b"GRUP", (6, 8, 9, 10), 0x40000, 0x20, 1


def places(data, form):
    """(cell, reference, base) of every placed thing that stands in a cell. A group of a cell carries the number of the cell in its head."""
    def inside(at, end, cell):
        while at < end:
            tag, size, flags, raw, _ = FILE["HEAD"].unpack_from(data, at)
            if tag == GRUP:
                yield from inside(at + 20, at + size, form(flags) if raw in CHILDREN else cell)
                at += size
                continue
            if tag == b"REFR" and cell and not flags & COMPRESSED:
                name = data.find(b"NAME", at + 20, at + 20 + size)
                if name >= 0:
                    yield cell, form(raw), None if flags & DELETED else form(struct.unpack_from("<I", data, name + 6)[0])
            at += 20 + size
    yield from inside(0, len(data), None)


def read(pack, language):
    lists, actors, cells, points = {}, {}, {}, {}
    for name, path in GONE["load"](pack, language):
        data = path.read_bytes()
        form = FILE["resolver"](data, name)
        points.update({ref: (cell, base) for cell, ref, base in places(data, form)})
        for r in FILE["walk"](data, name):
            if r.tag not in (b"LVLC", b"CREA", b"NPC_", b"CELL"):
                continue
            rows, first = list(FILE["fields"](r.body)), {}
            for t, v, _ in rows:
                first.setdefault(t, v)
            label = text(first.get(b"EDID", b"?"))
            if r.tag == b"CELL":
                cells[label] = r.form, int.from_bytes(first.get(b"XTLI", b""), "little")
            elif r.tag == b"LVLC":
                steps = [(struct.unpack_from("<h", v)[0], form(struct.unpack_from("<I", v, 4)[0])) for t, v, _ in rows if t == b"LVLO"]
                lists[r.form] = label, first.get(b"LVLF", b"\0")[0], first.get(b"LVLD", b"\0")[0], steps
            elif b"ACBS" in first:
                bits, _, _, _, level, _, _ = struct.unpack("<IHHHhHH", first[b"ACBS"])
                actors[r.form] = f"{label} ({f'hero{level:+d}' if bits & 0x80 else level})"
    return lists, actors, cells, points


def pick(lists, actors, form, level, depth=0):
    if form in actors:
        return {actors[form]}
    if form not in lists or depth > 8:
        return {"?"}
    fit = [(n, f) for n, f in lists[form][3] if n <= level]
    if not lists[form][1] & ALL_LEVELS and fit:
        top = max(n for n, _ in fit)
        fit = [(n, f) for n, f in fit if n == top]
    return set().union(*(pick(lists, actors, f, level, depth + 1) for _, f in fit)) if fit else {"nobody"}


def main(pack, language, level, *wanted):
    lists, actors, cells, points = read(pack, language)
    for name in wanted:
        cell, threat = cells[name]
        here = Counter(base for where, base in points.values() if where == cell and base in lists)
        print(name, WORD.get(threat, "no threat level"), "·", sum(here.values()), "points")
        for base, n in here.most_common():
            label, _, nothing, _ = lists[base]
            before, now = (sorted(pick(lists, actors, base, max(1, int(level) + step))) for step in (0, STEP.get(threat, 0)))
            print(f"  {n} x {label}{f', {nothing} in 100 stay empty' if nothing else ''}: {', '.join(before)}" + (f"\n      -> {', '.join(now)}" if now != before else ""))


if __name__ == "__main__":
    if len(sys.argv) < 5:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
