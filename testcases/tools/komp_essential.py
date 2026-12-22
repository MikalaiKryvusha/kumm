"""Which creatures and people of the installed load order carry the essential mark, and which plugin gave it to them.

Bug 276: mudcrabs fall unconscious instead of dying. The engine does that only to a base record with the essential
bit (ACBS flags, 0x2), see Actor::Kill. The last plugin of the load order wins, so every plugin is read in order and
the table names the plugin where the mark appears first and the one that has the last word.

    python -B -X utf8 testcases/tools/komp_essential.py [word in the editor id] [--data <folder>]

Reads only. Without a word: every CREATURE with the mark. With a word: every record of that name, marked or not.
"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_soul_records as r

ESSENTIAL = 0x2


def walk(raw):
    """Every CREA and NPC_ record of one plugin as (kind, form id as written, fields)."""
    at = 20 + struct.unpack_from("<I", raw, 4)[0]
    while at < len(raw):
        _, size, label = struct.unpack_from("<4sI4s", raw, at)
        if label in (b"CREA", b"NPC_"):
            p = at + 20
            while p < at + size:
                length, _, form = struct.unpack_from("<III", raw, p + 4)
                yield label.decode(), form, r.fields(raw, p)
                p += 20 + length
        at += size


def masters(raw):
    """The plugins a form id of this file can point to, in the order of its first byte."""
    row = r.fields(raw, 0)
    return [v.rstrip(b"\0").decode("latin1") for t, v in row if t == b"MAST"]


def main(argv):
    data = r.DATA
    if "--data" in argv:
        at = argv.index("--data")
        data = Path(argv[at + 1])
        del argv[at:at + 2]
    word = argv[0].lower() if argv else None
    lines = (data / "Plugins.txt").read_text("utf-8-sig").splitlines()
    order = [x.strip() for x in lines if x.strip() and x.strip()[0] != "#"]
    seen = {}
    for name in order:
        file = data / name
        if not file.is_file():
            print("missing", name)
            continue
        raw = file.read_bytes()
        own = masters(raw) + [name]
        for kind, form, row in walk(raw):
            acbs = next((v for t, v in row if t == b"ACBS"), None)
            if acbs is None:
                continue
            owner = own[min(form >> 24, len(own) - 1)].lower()
            flags = struct.unpack_from("<I", acbs)[0]
            seen.setdefault((kind, owner, form & 0xffffff), []).append((name, r.text(row, b"EDID"), flags))
    marked = {"CREA": 0, "NPC_": 0}
    for (kind, owner, form), history in sorted(seen.items(), key=lambda x: (x[0][0], x[1][-1][1] or "")):
        last = history[-1]
        essential = bool(last[2] & ESSENTIAL)
        marked[kind] += essential
        show = word in (last[1] or "").lower() if word else kind == "CREA" and essential
        if show:
            first = next((h[0] for h in history if h[2] & ESSENTIAL), "-")
            print(f"{kind} {form:06X} {last[1]} flags {last[2]:x} essential {int(essential)} first in {first} last {last[0]} versions {len(history)}")
    print(f"plugins {len(order)}, records {len(seen)}, essential creatures {marked['CREA']}, essential people {marked['NPC_']}")


if __name__ == "__main__":
    main(sys.argv[1:])
