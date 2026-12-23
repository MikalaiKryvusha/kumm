"""Where in the world of Oblivion does a thing stand: komp_find_placed.py <regex on the editor id or the model of the base> [<regex on the cell>] [--most n]

Reads Oblivion.esm of the installed game, no game run. A line is: how many, cell or world with its grid, base, the first of them with its place and heading in degrees.
A cell with a name is reached by `coc <name>`, a place outside by `positionworld x y z heading <world>`.
Cells the game never opens for the player stand in the list too: names with «test» or «zz».
"""
from collections import defaultdict
import math
from pathlib import Path
import re
import struct
import sys
import zlib

ESM = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")
BASES = {b"STAT", b"ACTI", b"CONT", b"LIGH", b"FLOR", b"MISC", b"APPA", b"FURN", b"DOOR", b"SOUN", b"CLOT", b"ARMO", b"WEAP", b"BOOK", b"INGR", b"ALCH"}


def fields(body):
    at = big = 0
    while at + 6 <= len(body):
        tag, size = struct.unpack_from("<4sH", body, at)
        at += 6
        if tag == b"XXXX":
            big = struct.unpack_from("<I", body, at)[0]
        else:
            size, big = big or size, 0
            yield tag, body[at:at + size]
        at += size


def text(value):
    return value.rstrip(b"\0").decode("cp1252")


def places(base, cell="."):
    """({form: words about a base}, {(cell, base): [(reference, x, y, z, heading)]})"""
    d = ESM.read_bytes()
    wanted, found, world, where = {}, defaultdict(list), "", ""
    at = 20 + struct.unpack_from("<I", d, 4)[0]
    while at < len(d):
        tag, size, flags, form = struct.unpack_from("<4sIII", d, at)
        if tag == b"GRUP":
            if form == 0 and flags not in [struct.unpack("<I", t)[0] for t in (*BASES, b"CELL", b"WRLD")]:
                at += size                      # a group of records nobody asked for
                continue
            at += 20
            continue
        body = d[at + 20:at + 20 + size]
        at += 20 + size
        if tag not in BASES and tag not in (b"CELL", b"WRLD", b"REFR"):
            continue
        if flags & 0x40000:
            body = zlib.decompress(body[4:])
        if tag in BASES:
            f = dict(fields(body))
            name, model = text(f.get(b"EDID", b"")), text(f.get(b"MODL", b""))
            if re.search(base, name, re.I) or re.search(base, model, re.I):
                wanted[form] = f"{name} {form:08X} {model}"
        elif tag == b"WRLD":
            world = text(dict(fields(body)).get(b"EDID", b""))
        elif tag == b"CELL":
            f = dict(fields(body))
            grid = f.get(b"XCLC")
            where = (f"{world} {struct.unpack('<ii', grid[:8])} " if grid else "") + text(f.get(b"EDID", b""))
        else:
            f = dict(fields(body))
            number = struct.unpack("<I", f[b"NAME"])[0]
            if number in wanted and re.search(cell, where, re.I):
                x, y, z, _, _, turn = struct.unpack("<6f", f[b"DATA"])
                found[where, wanted[number]].append((form, x, y, z, math.degrees(turn)))
    return wanted, found


def main(base, cell=".", most=40):
    wanted, found = places(base, cell)
    print(len(wanted), "bases,", sum(map(len, found.values())), "placed")
    for (place, thing), rows in sorted(found.items(), key=lambda x: -len(x[1]))[:most]:
        form, *spot = rows[0]
        print(len(rows), place, "|", thing, "|", f"{form:08X}", " ".join(f"{v:.0f}" for v in spot))
    if not found:
        print("\n".join(list(wanted.values())[:most]))


if __name__ == "__main__":
    words = sys.argv[1:]
    limit = int(words.pop(words.index("--most") + 1)) if "--most" in words else 40
    words = [w for w in words if w != "--most"]
    if not words:
        raise SystemExit(__doc__)
    main(*words[:2], most=limit)
