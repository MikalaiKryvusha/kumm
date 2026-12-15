"""Stock counterexample only. Validate each lifetime, never join by reusable ID."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from struct import iter_unpack, unpack_from

TRACE = Path(__file__).resolve().parents[4]/".work/komp112/actor240/events_35624.bin"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def trace():
    data = TRACE.read_bytes()
    require(sha256(data).hexdigest() == "e3cb7163ed053b43b0a46445516ac97446073fbc064674f457a2c4de57c58b1d", "digest")
    n, pid, version, hooks = unpack_from("<4I", data)
    require((n, pid, version, hooks) == (90532, 35624, 240, 18), "header")
    return list(iter_unpack("<Q6I", data[16:16+32*n]))


def verify(rows):
    require(all(r[6] == 1 and r[2] < 90 for r in rows), "loss")
    counts = Counter()
    seen = set()
    fresh = {}
    tid = 34632
    # The low process list address is pinned to this capture only.
    low = 0x7FF73D1D4130
    for i, (ptr, thread, ctor, *_) in enumerate(rows):
        if ctor not in (10,12,14,16,18,20):
            continue
        require(thread == tid and ptr, "constructor")
        counts[ctor] += 1
        ref = rows[i+1][3]
        j = i

        def take(stage, obj=ptr, key=ref, base=0, detail=0):
            nonlocal j
            require(j < len(rows) and j not in seen and
                    rows[j] == (obj,tid,stage,key,base,detail,1), (j, stage))
            seen.add(j)
            j += 1

        take(ctor, key=0)
        if ctor in (14,18):
            require(ref == 0, "load id")
        else:
            require(ref, "missing id")
            take(22)
            take(23)
            take(62, base=ref, detail=1)
        if ctor not in (16,20):
            take(24)
            take(25)
            take(63, obj=low, base=1)
            take(64)
        take(ctor+1)
        if not i or rows[i-1][2] != 31 or rows[i-1][5] != 0x693E842:
            continue
        request = rows[i-1]
        species = request[4]
        require(ctor == 10 and species and request == (0,tid,31,0,species,0x693E842,1)
                and ref not in fresh, "factory")
        fresh[ref] = species
        take(33, base=1)
        while j < len(rows) and rows[j][2] == 28:
            require(rows[j][1] == tid and rows[j][5] == 0x6641D3F, "inventory")
            j += 1
        take(34, base=1)
        take(35, base=1, detail=0x2EE57 if ref < 0xFF000836 else 0x1663F)
        take(32, base=species)

    require(counts == {10:57,12:3,14:1154,18:2803,16:26,20:241}, "constructor counts")
    require(len(fresh) == sum(r[2] == 31 and r[5] == 0x693E842 for r in rows) == 29 and
            fresh[0xFF000829] == 0x1E649 and fresh[0xFF00083E] == 0x25314, "encounters")
    require(all(i in seen for i,r in enumerate(rows) if 10 <= r[2] <= 25 or 62 <= r[2] <= 64),
            "orphan")
    return counts, len(fresh)


if __name__ == "__main__":
    rows = trace()
    print(verify(rows))
    # Each damaged event must fail at its own stage.
    for i, field in [(87590,0),(87590,3),(87590,4),(87590,5),(87593,0),(87593,4),
                     (87594,0),(87594,4),(87595,4),(87596,4),(87600,4),(88749,0),
                     (14,0),(15,0),(88489,1),(87590,2)]:
        copy = list(rows)
        row = list(rows[i])
        row[field] ^= 1
        copy[i] = tuple(row)
        try:
            verify(copy)
        except ValueError as exc:
            require(exc.args[0] == (i, rows[i][2]), ("unexpected rejection", exc))
        else:
            raise ValueError(("accepted mutation",i,field))
    print("16 targeted mutations rejected")
