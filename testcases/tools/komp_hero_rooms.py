"""The rooms of the hero hold nothing of a stranger: komp_hero_rooms.py PACK   PACK is .work/komp051/dNN. Exit 1 when a thing has to lose its owner.

Authors build houses out of pieces copied from other houses, and a copied reference keeps its owner. The owner of a thing goes before the owner of the room, so the buyer of
Hillridge Manor stole from his own jewelry box and could not sleep in his own bed, KUMM bug 354. This reads every plugin of both Full languages once, the last of the order
wins, and names each thing with another owner than the hero in a room that belongs to him by its own record. The houses of the game itself change their owner by a script at
the purchase and are not meant. KEPT holds what a person sells there.
[TESTED: 2027-01-02 · d64 names the eight of bug 354 · testcases/reports/2027-01-02_coord76.md#owners]
"""
import json
import runpy
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
F = runpy.run_path(str(ROOT / ".work/ft_060_d16/tools/pack050/plugin_file.py"))
DATA = "OblivionRemastered/Content/Dev/ObvData/Data/"
HERO = {("oblivion.esm", 0x1DBCD), ("oblivion.esm", 7)}      # the faction of the hero and he himself
KEPT = {("outersuburbs_aio.esp", 0x6DDA)}                    # the store of Herbert, who sells in the manor


def read(data, name, rooms, things):
    """Adds the rooms {cell: (owner, name)} and the placed things {reference: (owner, base, cell)} of a plugin, a later plugin writes over an earlier one."""
    head, form = F["HEAD"], F["resolver"](data, name)

    def inside(at, end, cell):
        while at < end:
            tag, size, flags, raw, _ = head.unpack_from(data, at)
            if tag == b"GRUP":
                inside(at + head.size, at + size, cell)
                at += size
                continue
            stop = at + head.size + size
            if tag in (b"CELL", b"REFR"):
                body = data[at + head.size:stop]
                if flags & F["COMPRESSED"]:
                    body = F["zlib"].decompress(body[4:])
                rows = {k: v for k, v, _ in F["fields"](body)}
                owner = form(struct.unpack("<I", rows[b"XOWN"])[0]) if b"XOWN" in rows else None
                if tag == b"CELL":
                    cell = form(raw)
                    rooms[cell] = owner, rows.get(b"EDID", b"")[:-1].decode("cp1252")
                elif flags & 0x20 or b"NAME" not in rows:
                    things.pop(form(raw), None)
                else:
                    things[form(raw)] = owner, form(struct.unpack("<I", rows[b"NAME"])[0]), cell
            at = stop
    inside(0, len(data), None)


def strangers(pack, profile, catalog):
    """[(reference, owner, base, name of the room)] of one variant."""
    files = {v["path"]: v for v in (catalog["artifacts"][k] for k in profile["artifacts"])}
    rooms, things = {}, {}
    for name in profile["plugins"]:
        if DATA + name in files:
            read((pack / files[DATA + name]["source"]).read_bytes(), name, rooms, things)
    return [(ref, owner, base, rooms[cell][1]) for ref, (owner, base, cell) in sorted(things.items())
            if owner and owner not in HERO and ref not in KEPT and rooms[cell][0] in HERO], sum(o in HERO for o, _ in rooms.values()), len(things)


def main(pack):
    catalog, bad = json.loads((pack / "catalog.json").read_bytes()), 0
    for profile in catalog["profiles"]:
        if profile["id"] == "full":
            found, rooms, things = strangers(pack, profile, catalog)
            print(f"full {profile['language']}: {rooms} rooms of the hero, {things} placed things of the plugins, {len(found)} of strangers")
            for ref, owner, base, room in found:
                print(f"  {room}  {ref[0]}:{ref[1]:06X}  stands for {base[1]:06X}  owner {owner[0]}:{owner[1]:06X}")
            bad += len(found)
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
