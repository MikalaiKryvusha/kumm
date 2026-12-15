"""Verify the winning actor index against the real, pinned pre-constructor trace."""
from collections import Counter
from pathlib import Path
import hashlib
import runpy
import struct

ROOT = Path(__file__).resolve().parents[4]
SOURCE = runpy.run_path(str(ROOT/"testcases/tools/komp040_actor_sources.py"))
PluginIDs = SOURCE["PluginIDs"]


def check(ok, label):
    if not ok:
        raise ValueError(label)


def boundaries():
    ids = PluginIDs(12, (0, 3, 1))
    for raw, header, link in (
            (0, 0, 0), (1, 1, 1), (0x7FF, 0x7FF, 0x7FF), (0x800, 0x800, 0x800),
            (0x01000001, 0x03000001, 0x03000001), (0x02001457, 0x01001457, 0x01001457),
            (0x03000800, 0x0C000800, 0x0C000800), (0x0D014E1D, 0x0C014E1D, 0x0C014E1D),
            (0x0D0007FF, 0x7FF, 0x0C0007FF), (0xFF000001, 0x0C000001, 0x0C000001)):
        check((ids.header(raw), ids.link(raw)) == (header, link), hex(raw))
    for raw in (-1, 1 << 32, 1.0, False):
        for read in (ids.header, ids.link):
            try:
                read(raw)
            except ValueError:
                continue
            raise ValueError(("invalid form accepted", raw))
    for args in ((255, ()), (2, (0,0)), (1, (2,)), (3, (3,))):
        try:
            PluginIDs(*args)
        except ValueError:
            continue
        raise ValueError(("bad mapping accepted", args))


def capture():
    data = (ROOT/".work/komp112/actor234/events_32584.bin").read_bytes()
    check(hashlib.sha256(data).hexdigest() ==
          "824878262fdff9e50bb9fe380741cb8c6232bb3c595b422e5e8750cbc97c73cd", "trace hash")
    check(struct.unpack_from("<4I", data) == (79975,32584,234,17), "trace header")
    headers, points = {}, {}
    for _, _, event, fid, base, site, complete in struct.iter_unpack("<Q6I", data[16:16+79975*32]):
        check(complete == 1 and event < 90, "invalid observation")
        if event == 37:
            tag = base.to_bytes(4,"little").decode("ascii")
            check(fid not in headers and (tag, site) in (("ACRE",51),("ACHR",50)), fid)
            headers[fid] = tag
        if event == 39 and site == 0x6656981:
            check(fid not in points, "ambiguous point")
            points[fid] = base
    check(len(headers) == 3975 and len(points) == 13, "incomplete capture")
    return headers, points


def verify(index, headers, points):
    flags = Counter()
    for fid, tag in headers.items():
        row = index.get(fid, {})
        check(row.get("tag") == tag, ("missing placement", hex(fid)))
        expected = "CREA" if tag == "ACRE" else "NPC_"
        check(index.get(row["base"], {}).get("tag") == expected, ("wrong target", hex(fid)))
        flags[row["placementFlags"] & 0xC00] += 1
    check(flags == {0:18, 0x400:2408, 0xC00:1549}, flags)
    deluxe = [fid for fid in headers if fid >> 24 == 12]
    check(len(deluxe) == 25 and all(index[k]["plugin"]=="AltarDeluxe.esp" for k in deluxe), "AltarDeluxe")
    check(index[index[0x0C014E1D]["base"]]["name"] == "DEM02Soldier", "story control")
    check(all(index[k]["base"] == 0x25314 and index[k]["placementFlags"] == 0
              for k in range(0x65060,0x65065)), "rat placements")
    for fid, base in points.items():
        check(index[fid]["tag"]=="REFR" and index[fid]["base"]==base and index[base]["tag"]=="LVLC", hex(fid))


if __name__ == "__main__":
    boundaries()
    headers, points = capture()
    order, active, _ = SOURCE["inventory"]()
    check(order[12] == "AltarDeluxe.esp", "wrong order for this fixture")
    verify(active, headers, points)
    for fid, delta in ((0x0C014E1D, {"tag":"ACRE"}), (0x65060, {"base":7}),
                       (0x37F4A, {"base":0x340B5}), (0x65061, {"placementFlags":0x800})):
        original = active[fid]
        active[fid] = {**original, **delta}
        try:
            verify(active, headers, points)
        except ValueError:
            pass
        else:
            raise ValueError(("mutation missed", fid))
        finally:
            active[fid] = original
    print("PASS", Counter(headers.values()), len(points), "list points, 25 Deluxe, four mutations")
