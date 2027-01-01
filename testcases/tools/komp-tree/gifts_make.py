"""The heap of presents round the foot of the tree: gifts_make.py   writes gifts_table.lua beside itself.

By the samples of KRINIK, 1 January 2027, 13:54: boxes lie close at the edge of the lowest branches, small ones stand on large ones, red and white lead.
A box takes a circle of half its diagonal, no two circles meet on the ground, neighbours differ in paper. Centimetres from the trunk.
"""
import math
from pathlib import Path
import random

rnd = random.Random(1224)
# paper and ribbon, the numbers of WRAP and BAND in gifts.lua: 1 red brocade, 2 violet blue, 3 green brocade, 4 navy, 5 plain red, 6 white linen; 1 gold, 2 red, 3 white
LOOKS = [(5, 3), (6, 2), (3, 1), (5, 1), (4, 1), (6, 2), (1, 1), (3, 2), (5, 3), (2, 1)]
CHESTS = [("orderedchest", 24, .32, 52), ("jewel", -14, 1.8, 36), ("upper", 66, .64, 46), ("jewel", 40, 1.5, 30)]
NEAR, FAR = 185, 318

taken, boxes, chests = [], [], []


def free(size):
    for _ in range(4000):
        a, r = rnd.random()*2*math.pi, math.sqrt(rnd.uniform(NEAR**2, FAR**2))
        x, y = r*math.cos(a), r*math.sin(a)
        if all(math.hypot(x-t[0], y-t[1]) > size+t[2]+1 for t in taken):
            return x, y
    return None


for name, yaw, scale, size in CHESTS:
    x, y = free(size)
    taken.append((x, y, size, None))
    chests.append((name, x, y, yaw+round(math.degrees(math.atan2(y, x))), scale))
wishes = [(rnd.uniform(66, 84), rnd.uniform(52, 64), rnd.uniform(38, 60)) for _ in range(9)] + [(rnd.uniform(44, 58), rnd.uniform(38, 48), rnd.uniform(26, 42)) for _ in range(14)] \
    + [(rnd.uniform(28, 36), rnd.uniform(24, 32), rnd.uniform(18, 26)) for _ in range(12)]
ground = []
for w, d, h in wishes:
    spot = free(math.hypot(w, d)/2*.86)
    if not spot:
        continue
    near = {t[3] for t in taken if t[3] is not None and math.hypot(spot[0]-t[0], spot[1]-t[1]) < 130}
    look = next((k for k in rnd.sample(range(len(LOOKS)), len(LOOKS)) if LOOKS[k][0] not in near), 0)
    taken.append((*spot, math.hypot(w, d)/2*.86, LOOKS[look][0]))
    ground.append((*spot, rnd.randrange(-45, 45), w, d, h, look))
boxes = list(ground)
for x, y, yaw, w, d, _h, look in ground[:9]:      # a smaller one on most of the large ones, it comes later in the list, its ray finds the lid
    if rnd.random() < .8:
        other = rnd.choice([k for k in range(len(LOOKS)) if LOOKS[k][0] != LOOKS[look][0]])
        boxes.append((x+rnd.uniform(-5, 5), y+rnd.uniform(-5, 5), yaw+rnd.randrange(15, 60), w*.6, d*.62, rnd.uniform(20, 32), other))
rows = ["-- Written by testcases/tools/komp-tree/gifts_make.py of KUMM, do not edit. x, y, turn, width, depth, height, paper, ribbon", "local BOXES = {"]
rows += [f"  {{{x:.0f}, {y:.0f}, {yaw}, {w:.0f}, {d:.0f}, {h:.0f}, {LOOKS[k][0]}, {LOOKS[k][1]}}}," for x, y, yaw, w, d, h, k in boxes]
rows += ["}", "-- mesh, x, y, turn, scale", "local CHESTS = {"] + [f'  {{"{n}", {x:.0f}, {y:.0f}, {yaw}, {s}}},' for n, x, y, yaw, s in chests] + ["}"]
Path(__file__).with_name("gifts_table.lua").write_text("\n".join(rows)+"\n", "utf8", newline="\n")
print(len(ground), "on the ground", len(boxes)-len(ground), "on others", len(chests), "chests")
