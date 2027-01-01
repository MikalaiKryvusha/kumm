"""How the game ties points of a path grid to a thing, PGRL of a PGRD, and which scripts switch them: pgrl.py

EnableLinkedPathPoints and DisableLinkedPathPoints are commands of a reference. KRINIK on 1 January 2027, 14:40: the grid of Bruma has to know
the tree of this year and to be the original one again when the tree is gone.
"""
import struct
import zlib

import paths


def records(b, want):
    """Kind, number, cell and fields of every record of the kinds in want."""
    out = []

    def walk(i, end, cell, world):
        while i < end:
            kind, size, flags, number = struct.unpack_from("<4sIII", b, i)
            if kind == b"GRUP":
                t = struct.unpack_from("<I", b, i+12)[0]
                walk(i+20, i+size, flags if t in (6, 8, 9, 10) else cell, flags if t == 1 else world)
                i += size
                continue
            if kind in want:
                d = b[i+20:i+20+size]
                if flags & 0x40000:
                    d = zlib.decompress(d[4:])
                out.append((kind, number, cell, world, list(paths.fields(d))))
            i += size+20
    walk(0, len(b), 0, 0)
    return out


if __name__ == "__main__":
    grids, scripts = [], []
    for kind, number, cell, world, f in records(paths.ESM.read_bytes(), (b"PGRD", b"SCPT")):
        if kind == b"PGRD":
            tied = [(f"{struct.unpack_from('<I', v)[0]:X}", list(struct.unpack_from(f"<{len(v)//4-1}I", v, 4))) for k, v in f if k == b"PGRL"]
            if tied:
                grids.append((f"{number:X}", f"{cell:X}", f"{world:X}", tied))
        else:
            for k, v in f:
                if k == b"SCTX" and b"linkedpathpoints" in v.lower():
                    scripts.append((dict(f)[b"EDID"].rstrip(bytes(1)).decode("latin1"), [row.strip().decode("latin1") for row in v.splitlines() if b"linkedpathpoints" in row.lower()][:3]))
    print(len(grids), "grids with tied points", *grids[:5], sep="\n  ")
    print("in Tamriel", sum(g[2] == "3C" for g in grids), "in Bruma", [g for g in grids if g[2] == "1C318"])
    print(len(scripts), "scripts", *scripts[:10], sep="\n  ")
