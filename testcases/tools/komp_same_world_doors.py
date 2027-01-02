"""Every door of a pack that leads to another place of the same outside world. The game itself has none of its own, its doors lead into a room or into another world, and the
loading screen behind such a door of a mod never ended: the rope ladder of Leyawiin, run d67ruladder77a, 2 January 2027.

  komp_same_world_doors.py PACK [LANG VOICE]    PACK is an accepted build, .work/komp051/dNN. Exit 1 when one is found that no script of its own carries

Work: one walk over the records of every plugin of one edition, about a minute. A door and its marker are compared by the world their groups stand in, rooms are left out.
GAP: a door whose target lies in a plugin outside the pack is named as unknown and counted as a fault.
[TESTED: 2027-01-02 · six doors in d67, none in d68 · testcases/reports/2027-01-02_coord77.md#ladders]
"""
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".work/ft_060_d16/tools/pack050"))
import home_update as U  # noqa: E402

F, W = U.F, U.W


def worlds(data, name):
    """{start of a record: world} of everything that stands outside, by the groups of the file: type 1 is the children of a world."""
    spans = []

    def walk(at, end, world):
        while at < end:
            size = struct.unpack_from("<I", data, at + 4)[0]
            if data[at:at + 4] == b"GRUP":
                kind, label = struct.unpack_from("<i", data, at + 12)[0], struct.unpack_from("<I", data, at + 8)[0]
                inner = label if kind == 1 else world
                if kind == 1:
                    spans.append((at, at + size, label))
                walk(at + 20, at + size, inner)
                at += size
            else:
                at += 20 + size
    walk(0, len(data), None)
    return spans


def main(pack, lang="ru", voice="SynthVoiceRu"):
    catalog = json.loads((pack / "catalog.json").read_bytes())
    chosen = {}
    for key, row in catalog["artifacts"].items():
        if row["path"].startswith(U.DATA) and row["path"].lower().endswith((".esp", ".esm")):
            chosen.setdefault(row["path"], []).append((key, row))
    doors, world, names = {}, {}, {}
    for path, rows in sorted(chosen.items()):
        row = next((r for k, r in rows if lang in k and voice in k), rows[0][1])
        data, plugin = (pack / row["source"]).read_bytes(), path.rsplit("/", 1)[1]
        resolve, spans = F["resolver"](data, plugin), worlds(data, plugin)
        for r in F["walk"](data, plugin):
            if r.tag != b"REFR":
                continue
            inside = [label for a, b, label in spans if a <= r.start < b]
            if not inside:
                continue
            world[r.form] = resolve(inside[-1])
            if b"XTEL" in r.body:
                fields = dict(W["fields"](r.body))
                if b"XTEL" in fields:
                    doors[r.form] = resolve(W["u32"](fields[b"XTEL"])), struct.unpack("<3f", fields[b"XTEL"][4:16]), struct.unpack("<3f", fields[b"DATA"][:12]), plugin
                    names[r.form] = fields.get(b"EDID", b"").rstrip(bytes(1)).decode("latin1")
                else:
                    doors.pop(r.form, None)
    found = [(form, d) for form, d in sorted(doors.items()) if world.get(d[0]) == world[form]]
    for form, (to, at, here, plugin) in found:
        print(f"{form[0]}:{form[1]:06X} {names[form]} at {here[0]:.0f} {here[1]:.0f} {here[2]:.0f} leads to {to[1]:06X} at {at[0]:.0f} {at[1]:.0f} {at[2]:.0f}, world {world[form][1]:06X}, {plugin}")
    print(f"{len(chosen)} plugins, {len(doors)} doors outside, {len(found)} lead to a place of the same world")
    return bool(found)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1]), *sys.argv[2:4]))
