"""Existing-reference path in 240. A successful transfer does not imply isolation."""
from collections import Counter
import runpy
from pathlib import Path

base = runpy.run_path(str(Path(__file__).with_name("readback240.py")))
require = base["require"]


def transfers(rows):
    counts = Counter()
    seen = set()
    for i, (ptr, tid, stage, key, species, site, _) in enumerate(rows):
        if stage != 31 or not ptr:
            continue
        require(i >= 9 and site == 0x6713FC4 and key and species and key not in seen, "entry")
        seen.add(key)
        ctor = rows[i-9][2]
        require(ctor in (10,12) and rows[i-9][:2] == (ptr,tid) and
                rows[i-1] == (ptr,tid,ctor+1,0xFF000829,0,0,1), "prior constructor")
        # readback240 verifies the prior constructor's lookup and process head.
        j = i + 1
        require(rows[j] == (ptr,tid,33,key,1,0,1), "inventory")
        j += 1
        while rows[j][2] == 28:
            require(rows[j][1] == tid and rows[j][5] == 0x6641D3F, "selection")
            j += 1
        counts[ctor,j-i-2] += 1
        require(rows[j] == (ptr,tid,34,key,1,0,1) and
                rows[j+1][:5] == (ptr,tid,35,key,1) and rows[j+1][5] and
                rows[j+2] == (ptr,tid,32,key,species,0,1), "handoff")
        require(any(r[2:6] == (36,key,species,1) and r[0] == ptr for r in rows[j+3:]), "pair")
    require(counts == {(10,0):17, (10,1):11, (12,10):1, (12,11):1}, "coverage")
    return counts


if __name__ == "__main__":
    capture = base["trace"]()
    base["verify"](capture)
    print(transfers(capture))
    for index, field, reason in [(66354,3,"inventory"), (66355,4,"inventory"),
                                 (66357,2,"handoff"), (66358,0,"handoff"),
                                 (66633,5,"selection"), (87166,4,"pair")]:
        damaged = capture.copy()
        row = list(damaged[index])
        row[field] ^= 1
        damaged[index] = tuple(row)
        try:
            transfers(damaged)
        except ValueError as exc:
            require(exc.args[0] == reason, exc)
        else:
            raise ValueError(("accepted change", index, field))
    print("6 targeted mutations rejected")
