"""The new gates, lamps, inns, wayshrines and wells of 0.4.7 for the eye, cases G1, G2, L1 to L3, L5, I1 to I4, W1 of the roads and W1 to W3 of the wells, .work/team047/QUEUE.md. [NOT-TESTED]

  komp_look047.py list                                  the starts and what each one shows
  komp_look047.py go <lock name> <start>[,<start>...]   the caller holds the lock, a Full edition is installed, the game is closed. One start on the hidden desktop for each, six to nine minutes
  komp_look047.py sheets <run folder>                   the stills four by four once more, no game

A start makes at most three journeys, after four the game held 21.5 GB, run tour_0948. A journey goes to a point of the ground, its spots lie within 9000 units of it, so their cells are there.
The stills come from the free camera around the spot: x y z in units of Tamriel, the distance and the height of the camera in units of Unreal. Nothing is saved, nobody fights.
Numbers beside the pictures: how far the hero stands from the point of the journey, and height and roughness of the discs in the wells. In 0.4.6 the case W1 has to be red, the disc is dull there.
"""
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
import json  # noqa: E402

import komp_session as session  # noqa: E402
import komp_tour as tour  # noqa: E402
import turn  # noqa: E402
from run import UNREAL  # noqa: E402

WORK = tour.KUMM / ".work/look047"
# kind: distance, height, the turns of the camera
SIGN, LAMP, INN, SHRINE, WELL, NEAR, ROOFED = (520, 230, (0, 90, 180, 270)), (560, 260, (45, 225)), (2300, 850, (30, 150, 270)), (620, 260, (0, 120, 240)), (260, 330, (20, 200)), (330, 170, (0, 180)), (125, 180, (20, 110, 200))      # a castle well has a roof, the camera of WELL looked at its shingles
# start: [(name of the journey, the point, [(spot, place, kind, hours)])]
STARTS = {
    "bruma": [
        ("bruma", (35100, 108000, 4800), [("G1_bruma", (35336, 108474, 4657), SIGN, (12,)), ("L3_bruma", (32290, 103222, 2750), LAMP, (22,))]),
        ("cheydinhal", (93600, 84100, 4850), [("G1_cheydinhal", (93849, 84434, 4751), SIGN, (12,))]),
        ("roxey", (47500, 102200, 3250), [("I1_roxey", (47924, 102949, 3103), INN, (12, 22)), ("I3_roxey_lamp", (47924, 102949, 3103), LAMP, (22,))]),
    ],
    "west": [
        ("kvatch_anvil", (-178800, -13700, 7450), [("G1_kvatch", (-174789, -11727, 8091), SIGN, (12,)), ("G1_anvil", (-179069, -13995, 7303), SIGN, (12,)), ("I1_brina", (-186575, -9807, 7102), INN, (12, 22)),
                                                  ("I2_board", (-186575, -9807, 7102), NEAR, (12,))]),
        ("gottshaw", (-160600, -14700, 7200), [("I1_gottshaw", (-161061, -15302, 7084), INN, (12, 22))]),
        ("leyawiin", (82200, -70700, 750), [("G1_leyawiin", (82394, -71066, 599), SIGN, (12,))]),
    ],
    "south": [
        ("ill_omen", (29500, -2700, 4000), [("I1_ill_omen", (30410, -2494, 3982), INN, (12, 22)), ("I3_ill_omen_lamp", (30394, -2389, 4019), LAMP, (22,)), ("I4_fence", (28953, -3305, 3574), SHRINE, (12,)),
                                           ("G1_bravil", (28379, -1864, 3536), SIGN, (12,)), ("I1_faregyl", (22082, 1698, 1553), INN, (12, 22)), ("W2_stone_well", (22446, 876, 1450), WELL, (12, 22))]),
        ("imperial_bridge", (134500, -21500, 1050), [("I1_imperial_bridge", (134975, -21963, 887), INN, (12, 22))]),
        ("drunken_dragon", (128100, -88100, 6500), [("I1_drunken_dragon", (128467, -88638, 6373), INN, (12, 22))]),
    ],
    "middle": [
        ("weye", (-2100, 62600, 1400), [("L1_weye", (-2392, 62911, 1268), LAMP, (12, 22))]),
        ("chorrol", (-26600, 74600, 8080), [("G1_chorrol", (-26755, 74941, 7968), SIGN, (12,))]),
        ("skingrad", (-20000, 28200, 2880), [("G1_skingrad", (-20143, 27857, 2765), SIGN, (12,))]),
    ],
    "shrines": [
        ("shrine_a", (50700, 6900, 2500), [("W1_shrine_a", (50948, 7408, 2244), SHRINE, (12,))]),
        ("shrine_b", (-50200, 3000, 8800), [("W1_shrine_b", (-50469, 2555, 8561), SHRINE, (12,))]),
        ("shrine_c", (121700, -108300, 3600), [("W1_shrine_c", (122000, -108907, 3370), SHRINE, (12,))]),
    ],
    "east": [
        ("stables", (111400, 90900, 7400), [("L2_post", (111834, 91761, 7258), LAMP, (12, 22)), ("L2_way", (111130, 91384, 7212), LAMP, (12,))]),
        ("lamp_east", (119900, 600, 3900), [("L1_sign_east", (120246, 20, 3669), LAMP, (12, 22))]),
    ],
    "wells": [
        ("stone_well", (122300, 128300, 14850), [("W2_stone_well_north", (122456, 128591, 14734), WELL, (12, 22))]),
        ("castle_well", (27400, 118600, 9950), [("W2_castle_well", (27220, 118827, 9836), ROOFED, (12, 22))]),
        ("bridge", (123300, -22500, 1180), [("L5_bridge", (123418, -22814, 1056), LAMP, (12, 22))]),
    ],
}
WELLS = """local o={} for _,k in ipairs({"BP_StoneWallWell01_C","BP_CastleWell01_C","BP_CheydinhalWell01_C","BP_ICHStonewallWell01_C","BP_KvatchStoneWell01_C"}) do
 for _,a in ipairs(FindAllOf(k) or {}) do local ok,said=pcall(function() local c=k:find("ICH") and a.Cylinder or k:find("StoneWallWell") and a.Cube or a.StaticMesh
  local m=c:GetMaterial(0) local rough="none" m.ScalarParameterValues:ForEach(function(_,e) local v=e:get() if v.ParameterInfo.Name:ToString()=="RoughnessMax" then rough=("%.2f"):format(v.ParameterValue) end end)
  return k.." "..("%.1f"):format(c.RelativeLocation.Z).." "..m:GetFName():ToString().." rough "..rough end) o[#o+1]=ok and said or k.." ?" end end return table.concat(o,"; ")"""


# Where the disc of a well lies below its rim with the new pack, wells.py. In 0.4.6 the discs of a castle and of Cheydinhal lie at -155, out of sight.
DISC = {"BP_StoneWallWell01_C": -78.5, "BP_CastleWell01_C": -118.0, "BP_CheydinhalWell01_C": -118.0, "BP_KvatchStoneWell01_C": -136.3}


def dry(wells):
    """What is wrong with the wells the game has named, an empty list when all are right. No well at a place that has one is wrong as well."""
    if not wells:
        return ["no well was found here"]
    bad = []
    for row in wells.split("; "):
        kind, *rest = row.split(" ")
        if len(rest) != 4 or rest[1] != "MIC_WellWaterDepthPlane_01" or rest[3] != "0.05":
            bad.append("no water: " + row)
        elif kind in DISC and abs(float(rest[0]) - DISC[kind]) > 0.2:
            bad.append(f"the disc lies at {rest[0]}, wanted {DISC[kind]}: {row}")
    return bad


class Look(tour.Tour):
    def journey(self, name, point, spots):
        x, y, z = point
        self.travel(f"player.positionworld {x} {y} {z} 0 Tamriel", (x * UNREAL, -y * UNREAL), 47)
        self.calm(True)
        for hour in (12, 22):
            here = [s for s in spots if hour in s[3]]
            if not here:
                continue
            self.con(f"set gamehour to {hour}")
            time.sleep(6)
            for label, spot, (distance, height, turns), _ in here:
                self.around(f"{label}_{hour}", spot, distance, height, turns)
        wells = self.g.ask(WELLS)
        if wells:
            session.say("wells", name, wells)
        if any(label.startswith("W2") for label, *_ in spots):
            bad = dry(wells)
            self.check(f"W1 {name}: the discs of the wells are wet and lie at their height", not bad, "; ".join(bad)[:300] or wells[:300])


def inside(name, start):
    look = None
    folder, language = WORK / "runs" / name, json.loads(turn.RECEIPT.read_text("utf-8-sig"))["language"]
    try:
        session.start(folder, turn.WHO, turn.SAVES["full", language], language)
        look = Look(folder)
        look.g.ready()
        look.god(True)
        look.calm(True)
        look.con("set timescale to 0", "set gamehour to 12")
        for name_, point, spots in STARTS[start]:
            look.case(name_, lambda n=name_, p=point, s=spots: look.journey(n, p, s))
        session.say("RESULT", start, "FAILED: " + "; ".join(look.bad) if look.bad else "nothing failed")
    finally:
        if folder.exists():
            session.stop(folder)
    sys.exit(1 if look.bad else 0)


def go(who, starts):
    red = 0
    os.environ["KOMP_TOUR_WHO"] = turn.WHO = who
    turn.mine()
    assert json.loads(turn.RECEIPT.read_text("utf-8-sig"))["profile"] == "full", "a Full edition has to be installed"
    (WORK / "runs").mkdir(parents=True, exist_ok=True)
    for start in starts.split(","):
        assert start in STARTS and not session.running(), f"{start}: no such start, or a game is open"
        name = f"{start}_{time.strftime('%H%M')}"
        output = WORK / f"{name}.out"
        code = subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / "komp_hidden.py"), str(output), sys.executable, "-B", "-X", "utf8", __file__, "inside", name, start]).returncode
        print("\n".join(x for x in output.read_text("utf8", "replace").splitlines() if re.search(r" (PASS|FAIL|RESULT|wells|at) |Error|GONE", x)), "\nexit", code, "·", output, flush=True)
        code = code if " RESULT " in output.read_text("utf8", "replace") else 2        # it has not come to its end: the queue must not go on behind it
        red = red or code
        if (WORK / "runs" / name).exists():
            tour.sheets(WORK / "runs" / name)
        if session.running():
            raise SystemExit("the game is still open, the starts behind it do not begin")
    return red


def table():
    for start, journeys in STARTS.items():
        stills = sum(len(kind[2]) * len(hours) for _, _, spots in journeys for _, _, kind, hours in spots)
        far = max(math.dist(point[:2], place[:2]) for _, point, spots in journeys for _, place, _, _ in spots)
        print(f"{start:8} {len(journeys)} journeys, {stills} stills, the farthest spot {far:.0f} units from its journey: " + ", ".join(label for _, _, spots in journeys for label, *_ in spots))
        assert len(journeys) <= 3 and far < 9500


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    steps = {"list": table, "go": go, "inside": inside, "sheets": tour.sheets}
    if step not in steps:
        raise SystemExit(__doc__)
    sys.exit(steps[step](*rest) or 0)
