"""LOD 0 of a cooked skeletal mesh of UE 5.3: bones, sections, weights and the triangles that hang on two bones which a broken link lets apart.
The buffers are found by their own counts, this is no full reader. komp_skin_over_bodies.py <mesh.uasset> <physics.uasset>"""
import struct
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, "D:/work/ai_sandbox/KUMM/testcases/tools")
from komp_cooked_read import Asset, exports


def ints(d, at, n):
    return struct.unpack_from("<%di" % n, d, at)


def every(d, piece, start=0, end=None):
    q = d.find(piece, start)
    while q >= 0 and (end is None or q < end):
        yield q
        q = d.find(piece, q + 1)


def skeleton(d, names):
    """count, then (name, number, parent): the first parent is -1, every other one stands before its child."""
    for q in every(d, struct.pack("<i", -1)):
        p = q - 12
        if p < 0:
            continue
        c = ints(d, p, 1)[0]
        if not 20 < c < 400 or p + 4 + 12 * c > len(d):
            continue
        rows = [ints(d, p + 4 + 12 * i, 3) for i in range(c)]
        if all(0 <= r[0] < len(names) and (r[2] == -1 if i == 0 else 0 <= r[2] < i) for i, r in enumerate(rows)):
            return [names[r[0]] + ("_%d" % (r[1] - 1) if r[1] else "") for r in rows], [r[2] for r in rows], p + 4 + 12 * c
    raise SystemExit("no skeleton found")


def positions(d):
    for q in every(d, struct.pack("<i", 12)):
        if q + 16 <= len(d):
            s, v, e, c = ints(d, q, 4)
            if e == 12 and v == c and v > 1000 and q + 16 + 12 * v <= len(d):
                yield q, v


def indices(d, before, vertices):
    """The index buffer ends a few bytes before the positions: element, count, data, strip flags."""
    for size in (2, 4):
        for q in every(d, struct.pack("<i", size), max(0, before - 4 * 3 * 20 * vertices), before):
            c = ints(d, q + 4, 1)[0] if q + 8 <= len(d) else 0
            if c > 300 and c % 3 == 0 and 0 <= before - (q + 8 + size * c) <= 16:
                return q + 8, c, size
    return None


def weights(d, after, vertices):
    for q in every(d, struct.pack("<i", vertices), after):
        # variable, influences, bones, vertices, 16 bit index, 16 bit weight, element, bytes
        if q < 12 or q + 20 > len(d):
            continue
        var, inf, nb, nv, bi, bw, e, c = ints(d, q - 12, 8)
        if inf in range(1, 13) and nb == inf * vertices and bi in (0, 1) and bw in (0, 1) and e == 1 and c == nb * ((2 if bi else 1) + (2 if bw else 1)):
            return q + 20, inf, bi, bw
    return None


def sections(d, start, end, bones, vertices):
    """A bone map, behind it the number of vertices and of influences, before it the cloth array (empty) and the first vertex."""
    out, q = [], start
    while q < end - 16:
        c = ints(d, q, 1)[0]
        if 1 <= c <= bones and q + 4 + 2 * c + 8 < end:
            m = struct.unpack_from("<%dH" % c, d, q + 4)
            nv, inf = ints(d, q + 4 + 2 * c, 2)
            if max(m) < bones and len(set(m)) == c and 100 < nv <= vertices and 1 <= inf <= 12:
                base = ints(d, q - 8, 1)[0]
                if 0 <= base < vertices:
                    out.append((base, nv, m, inf))
                    q += 4 + 2 * c + 8
                    continue
        q += 1
    return out


def main():
    a = Asset(Path(sys.argv[1]))
    d = a.body
    bones, parent, at = skeleton(d, a.names)
    print(len(bones), "bones", len(d), "bytes")
    lods = [(q, v) for q, v in positions(d) if q > at]
    print("vertex buffers", lods)
    if not lods:
        return
    q, v = lods[0]
    idx, w = indices(d, q, v), weights(d, q + 16 + 12 * v, v)
    print("indices", idx, "weights", w)
    if not idx or not w:
        return print("before", d[q - 40:q].hex())
    sec = sections(d, at, idx[0], len(bones), v)
    print("sections", [(s[0], s[1], len(s[2]), s[3]) for s in sec])
    total = sum(s[1] for s in sec)
    print("vertices in sections", total, "of", v)
    if total != v:
        return
    # bone and weight of every vertex
    wat, inf, bi, bw = w
    step = inf * ((2 if bi else 1) + (2 if bw else 1))
    held = []
    for base, nv, m, _ in sec:
        for i in range(base, base + nv):
            p = wat + step * i
            b = struct.unpack_from("<%d%s" % (inf, "H" if bi else "B"), d, p)
            g = struct.unpack_from("<%d%s" % (inf, "H" if bw else "B"), d, p + inf * (2 if bi else 1))
            s = sum(g) or 1
            held.append({m[x]: y / s for x, y in zip(b, g) if y})
    # which body carries a bone: itself, or the nearest parent that has a body
    bodies, broken = {}, set()
    for kind, title, val, whole in exports(sys.argv[2]):
        if kind == "SkeletalBodySetup":
            bodies[str(val.get("BoneName")).lower()] = val.get("PhysicsType")
        if kind == "PhysicsConstraintTemplate":
            t = val["DefaultInstance"]
            if t.get("ProfileInstance", {}).get("bLinearBreakable"):
                broken.add((t["ConstraintBone1"].lower(), t["ConstraintBone2"].lower()))
    low = [b.lower() for b in bones]

    def carrier(i):
        while i >= 0 and low[i] not in bodies:
            i = parent[i]
        return low[i] if i >= 0 else None
    carry = [carrier(i) for i in range(len(bones))]
    print("bones with skin but without a body of their own:", Counter(bones[b] + " by " + str(carry[b]) for h in held for b in h if low[b] != carry[b]).most_common(30))
    tris = struct.unpack_from("<%d%s" % (idx[1], "H" if idx[2] == 2 else "I"), d, idx[0])
    rigid = sum(len({carry[b] for b in h}) == 1 for h in held)
    print("vertices on one body:", rigid, "of", len(held))
    span, pairs, every_pair = 0, Counter(), Counter()
    for t in range(0, len(tris), 3):
        s = set()
        for i in tris[t:t + 3]:
            s |= {carry[b] for b, g in held[i].items() if g > 0.02}
        if len(s) > 1:
            span += 1
            every_pair["+".join(sorted(s))] += 1
            for x in s:
                for y in s:
                    if x != y and (x, y) in broken:
                        pairs[x + " > " + y] += 1
    print("triangles over more than one body:", span, "of", len(tris) // 3)
    print("breakable links", len(broken), sorted(broken)[:6], "bodies", len(bodies))
    print("the pairs", every_pair.most_common(45))
    print("of them over a link that may break:", sum(pairs.values()), pairs.most_common(40))


main()
