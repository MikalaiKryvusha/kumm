"""What a camera could see of the road lanterns and of the White-Gold Tower over the bare land of Tamriel. Reads the plugins, no game. Units are those of the game, 70 to a metre, 0 is north.

  sight.py build                                   land, lanterns and trees once into .work/film4/sight.npz, the other commands take seconds
  sight.py hills [metres over the ground]          heights around the lake with the most lanterns in one frame of 70 degrees, the Tower in the same frame
  sight.py road                                    places on the ground beside a lantern, the hero before the lens, with the most lanterns one behind the other
  sight.py from x,y[,metres] yaw                   what stands in the frame of 80 degrees from there: lanterns with their distance and angle, the Tower, water
  sight.py map x,y metres                          the land around a point as numbers, 9 x 9

Bare land: walls, houses and the grass of the remaster are not in it, trees are those of the old plugin and only counted. It finds candidates, the eye decides.
[NOT-TESTED in the game]
"""
import math
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
STORE = HERE.parents[2] / ".work/film4/sight.npz"
STEP, CELL, METRE = 128, 4096, 70
BOX = (-15, -8, 27, 34)                         # cells around the lake: west, south, east, north
TOWER = (28000, 63460)                          # looked at from the west in the take s03, x is the point the camera aimed at


def build():
    import places
    import komp_open_ground as ground
    raw = ground.ESM.read_bytes()
    out = {"cell": None, "land": {}, "bodies": [], "alive": [], "lists": set()}
    ground.walk(raw, 20 + ground.struct.unpack_from("<I", raw, 4)[0], len(raw), None, out)
    x0, y0, x1, y1 = BOX
    land = np.full(((y1 - y0 + 1) * 32 + 1, (x1 - x0 + 1) * 32 + 1), np.nan)
    for (x, y), h in out["land"].items():
        if x0 <= x <= x1 and y0 <= y <= y1:
            land[(y - y0) * 32:(y - y0) * 32 + 33, (x - x0) * 32:(x - x0) * 32 + 33] = h
    pack = places.Pack(places.ESM, "AltarESPMain.esp")
    lamps = np.array([p[3:6] for p in places.road(pack)])
    kinds = {form[1]: kind[0] for form, kind in pack.base.items() if form[0] == "oblivion.esm"}
    trees = np.array([b[:3] for b in out["bodies"] if kinds.get(b[3] & 0xFFFFFF) == "TREE"])
    inside = (trees[:, 0] > x0 * CELL) & (trees[:, 0] < (x1 + 1) * CELL) & (trees[:, 1] > y0 * CELL) & (trees[:, 1] < (y1 + 1) * CELL)
    STORE.parent.mkdir(parents=True, exist_ok=True)
    np.savez(STORE, land=land, lamps=lamps, trees=trees[inside])
    print("land", land.shape, "holes", int(np.isnan(land).sum()), "lamps", len(lamps), "trees", int(inside.sum()))


class Sight:
    def __init__(self):
        d = np.load(STORE)
        self.land, self.lamps, self.trees = d["land"], d["lamps"], d["trees"]
        x0, y0, x1, y1 = BOX
        keep = (self.lamps[:, 0] > x0 * CELL) & (self.lamps[:, 0] < (x1 + 1) * CELL) & (self.lamps[:, 1] > y0 * CELL) & (self.lamps[:, 1] < (y1 + 1) * CELL)
        self.lamps = self.lamps[keep]

    def height(self, x, y):
        col, row = (np.asarray(x) - BOX[0] * CELL) / STEP, (np.asarray(y) - BOX[1] * CELL) / STEP
        c, r = np.clip(col.astype(int), 0, self.land.shape[1] - 2), np.clip(row.astype(int), 0, self.land.shape[0] - 2)
        u, v, g = col - c, row - r, self.land
        return (g[r, c] * (1 - u) + g[r, c + 1] * u) * (1 - v) + (g[r + 1, c] * (1 - u) + g[r + 1, c + 1] * u) * v

    def clear(self, eyes, target, steps=120):
        """For each eye: is the straight line to the target over the land and over the water. The last three metres before the target do not count."""
        k = np.linspace(.01, 1, steps)[None, :]
        way = np.hypot(target[0] - eyes[:, 0], target[1] - eyes[:, 1])[:, None]
        x, y = (eyes[:, i:i + 1] + (target[i] - eyes[:, i:i + 1]) * k for i in (0, 1))
        z = eyes[:, 2:3] + (target[2] - eyes[:, 2:3]) * k
        return ((z > np.maximum(self.height(x, y), 0)) | (way * (1 - k) < 3 * METRE)).all(1)

    def woods(self, eye, target):
        """Trees within two metres of the line, counted from 6 m before the eye."""
        a, b = np.array(eye[:2]), np.array(target[:2])
        d = b - a
        long = np.hypot(*d)
        rel = self.trees[:, :2] - a
        along, off = rel @ d / long, np.abs(rel[:, 0] * d[1] - rel[:, 1] * d[0]) / long
        z = eye[2] + (target[2] - eye[2]) * along / long
        return int(((along > 6 * METRE) & (along < long) & (off < 2 * METRE) & (z < self.trees[:, 2] + 10 * METRE)).sum())


def bearing(a, b):
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360


def apart(a, b):
    return (b - a + 180) % 360 - 180


def hills(up=4.0):
    s = Sight()
    xs, ys = np.meshgrid(np.arange(BOX[0] * CELL + 600, (BOX[2] + 1) * CELL - 600, 512), np.arange(BOX[1] * CELL + 600, (BOX[3] + 1) * CELL - 600, 512))
    ground = s.height(xs, ys)
    ok = np.isfinite(ground) & (ground > 100)
    eyes = np.stack([xs[ok], ys[ok], ground[ok] + up * METRE], 1)
    tower = np.degrees(np.arctan2(TOWER[0] - eyes[:, 0], TOWER[1] - eyes[:, 1]))
    sees, far = [], []
    for lamp in s.lamps:                       # a lantern further than 700 m is not a light any more
        d = np.hypot(lamp[0] - eyes[:, 0], lamp[1] - eyes[:, 1]) / METRE
        a = np.degrees(np.arctan2(lamp[0] - eyes[:, 0], lamp[1] - eyes[:, 1]))
        near = (d < 700) & (d > 25) & (np.abs((a - tower + 180) % 360 - 180) < 33)
        hit = np.zeros(len(eyes), bool)
        if near.any():
            hit[near] = s.clear(eyes[near], lamp + [0, 0, 150])
        sees.append(hit)
        far.append(d)
    sees, far = np.array(sees), np.array(far)
    worth = (sees * np.clip(1.3 - far / 700, 0, 1)).sum(0)
    found = []
    for i in np.argsort(-worth)[:4000]:
        if all(math.dist(eyes[i][:2], f[:2]) > 2500 for f in found):
            found.append(eyes[i])
            seen = sees[:, i]
            top = s.clear(eyes[i:i + 1], np.array([*TOWER, 12000]))[0]
            print(f"{eyes[i][0]:7.0f} {eyes[i][1]:7.0f} ground {eyes[i][2] - up * METRE:6.0f}  lanterns {seen.sum():2d} at {' '.join(f'{d:.0f}' for d in sorted(far[seen, i])[:9])} m  "
                  f"Tower {math.dist(eyes[i][:2], TOWER) / METRE:5.0f} m at {tower[i] % 360:3.0f} {'seen' if top else 'HIDDEN'}  worth {worth[i]:.1f}")
            if len(found) == 14:
                break


def road():
    s = Sight()
    found = []
    for n, lamp in enumerate(s.lamps):
        near = np.argsort(np.hypot(*(s.lamps[:, :2] - lamp[:2]).T))[1:12]
        for turn in range(0, 360, 10):
            eye = np.array([lamp[0] - 18 * METRE * math.sin(math.radians(turn)), lamp[1] - 18 * METRE * math.cos(math.radians(turn)), 0.0])
            if not np.isfinite(h := s.height(eye[0], eye[1])) or h < 60:
                continue
            eye[2] = h + 1.6 * METRE
            seen = []
            for m in near:
                other = s.lamps[m]
                d = math.dist(eye[:2], other[:2]) / METRE
                if d < 350 and abs(apart(turn, bearing(eye, other))) < 34 and s.clear(eye[None], other + [0, 0, 150])[0] and s.woods(eye, other) < 2:
                    seen.append((d, apart(turn, bearing(eye, other))))
            found.append((sum(1.2 - d / 350 for d, _ in seen), len(seen), n, turn, eye, sorted(seen)))
    found.sort(key=lambda f: -f[0])
    used = []
    for _, _, n, turn, eye, seen in found:
        if n in used:
            continue
        used.append(n)
        t = bearing(eye, TOWER)
        print(f"lantern {s.lamps[n].round()}  eye {eye[0]:.0f},{eye[1]:.0f},{eye[2]:.0f} yaw {turn}  behind it {' '.join(f'{d:.0f}m/{a:+.0f}' for d, a in seen)}  Tower {apart(turn, t):+.0f} deg, {math.dist(eye[:2], TOWER) / METRE:.0f} m")
        if len(used) == 16:
            break


def view(point, yaw, wide="80"):
    s = Sight()
    x, y, *up = map(float, point.split(","))
    eye = np.array([x, y, float(s.height(x, y)) + (up[0] if up else 1.6) * METRE])
    print("eye", eye.round())
    for lamp in s.lamps:
        d, a = math.dist(eye[:2], lamp[:2]) / METRE, apart(float(yaw), bearing(eye, lamp))
        if d < 900 and abs(a) < float(wide) / 2:
            print(f"  lantern {lamp.round()} {d:4.0f} m at {a:+3.0f} deg, {'seen' if s.clear(eye[None], lamp + [0, 0, 150])[0] else 'hidden'}, trees on the way {s.woods(eye, lamp)}")
    print(f"  Tower {math.dist(eye[:2], TOWER) / METRE:.0f} m at {apart(float(yaw), bearing(eye, TOWER)):+.0f} deg, top {'seen' if s.clear(eye[None], np.array([*TOWER, 12000]))[0] else 'hidden'}")


def around(point, metres):
    s = Sight()
    x, y = map(float, point.split(","))
    step = float(metres) * METRE / 4
    for j in range(4, -5, -1):
        print(" ".join(f"{float(s.height(x + i * step, y + j * step)):6.0f}" for i in range(-4, 5)))


if __name__ == "__main__":
    what, *rest = sys.argv[1:] or [""]
    if what in ("build", "road"):
        {"build": build, "road": road}[what]()
    elif what == "hills":
        hills(*map(float, rest))
    elif what == "from":
        view(*rest)
    elif what == "map":
        around(*rest)
    else:
        raise SystemExit(__doc__)
