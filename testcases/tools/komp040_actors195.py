"""Check the evidence for issue 188. This verifies a recorded failure, not a fix."""
from pathlib import Path
import re

RUN = Path(__file__).resolve().parents[2] / ".work/komp112/actors195"
PAIRS = {"wolf": (20, 20), "ogre": (26, 26), "fighter": (103, 280), "mage": (77, 217)}


def verify(log, snapshots):
    # The first read after each placement precedes later damage and stamina use.
    readings, bases, pending = {}, {}, None
    for line in log.splitlines():
        placed = re.search(r" comparison ([a-z]+(?:9|37)) OK (64[0-9a-f]{6})$", line)
        if placed:
            pending, base = placed.groups()
            if pending in bases:
                raise ValueError("Repeated spawn")
            bases[pending] = base
        elif " comparison accept OK " in line:
            if not pending or pending in readings:
                raise ValueError("Ambiguous observation")
            actors = dict(item.split("=", 1) for item in line.split(" accept OK ")[1].split("|"))
            name, values = actors[pending].split(":")
            readings[pending] = (name, tuple(map(int, values.split(","))))
            pending = None
    if len(readings) != 8 or len({n for n, v in readings.values()}) != 8 or len(set(bases.values())) != 8:
        raise ValueError("Expected eight distinct actors")
    identities = {}
    for expected, text in snapshots:
        matches = re.findall(r"actor (\w+) base (\w+) cell (\w+) loaded (\d+) lvl (\d+)", text)
        hero, = [int(level) for ref, base, cell, loaded, level in matches if ref == "00000014"]
        if hero != expected or not text.strip().endswith("end"):
            raise ValueError("Incomplete or unexpected session")
        for role, base in bases.items():
            current, = [(ref,int(level)) for ref,b,cell,loaded,level in matches if b == base and loaded=="1"]
            if current != identities.setdefault(role,current) or int(re.search(r"\d+$",role)[0]) != current[1]:
                raise ValueError(f"{role} level changed")
    for role, expected in PAIRS.items():
        low, high = (readings[role + str(level)][1] for level in (9,37))
        if len(low)!=14 or len(high)!=14 or (low[8],high[8])!=expected:
            raise ValueError(f"{role} health or sample changed")
        if (low==high) != (role in ("ogre","wolf")):
            raise ValueError(f"{role} unexpected stat comparison")
        print(role, low[8], high[8], "HP", identities[role+"9"], identities[role+"37"])


if __name__ == "__main__":
    log = (RUN/"weather.log").read_text("utf8")
    runs = [(level,(RUN/name).read_text("utf8")) for level,name in
            ((1,"level1.txt"),(40,"level40.txt"),(40,"before20.txt"),(20,"after20.txt"))]
    verify(log, runs)
    altered = [*runs[:-1], (20,runs[-1][1].replace("lvl 37 ", "lvl 9 "))]
    try:
        verify(log, altered)
    except ValueError as exc:
        print("Rejected changed level", exc)
    else:
        raise ValueError("Corruption accepted")
