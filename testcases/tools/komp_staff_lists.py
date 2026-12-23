"""Where staves lie in the loot of the installed load order: komp_staff_lists.py. Read only.

Prints every leveled list that holds a staff, how many of its rows are staves, and who uses the list: other lists, people, creatures, containers.
The last plugin that carries a record wins, as in the game. For the blank staves of Nexus 5842, ideas/oblivion/nexus-5842.md.
"""
import collections
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_soul_records as r  # noqa: E402

W, L, N, C, K = (r.records(x) for x in (b"WEAP", b"LVLI", b"NPC_", b"CREA", b"CONT"))
name = {f: r.text(row, b"EDID") for d in (W, L, N, C, K) for f, (p, row) in d.items()}
first = lambda row, tag: next((v for t, v in row if t == tag), None)
staff = {f for f, (p, row) in W.items() if (d := first(row, b"DATA")) and struct.unpack_from("<I", d)[0] == 4}
entries = {}
for f, (p, row) in L.items():
    out = [(*struct.unpack_from("<HHI", v)[::2], struct.unpack_from("<H", v, 8)[0] if len(v) >= 10 else 1) for t, v in row if t == b"LVLO"]
    entries[f] = p, out, (first(row, b"LVLD") or b"\0")[0], (first(row, b"LVLF") or b"\0")[0]
users = collections.defaultdict(set)
for f, (p, out, *_) in entries.items():
    for _, ref, _ in out:
        users[ref].add(f)
for d in (N, C, K):
    for f, (p, row) in d.items():
        for t, v in row:
            if t == b"CNTO":
                users[struct.unpack_from("<I", v)[0]].add(f)
if __name__ == "__main__":
    direct = {f for f in entries if any(ref in staff for _, ref, _ in entries[f][1])}
    print(len(staff), "staves,", len(direct), "lists hold one")
    for f in sorted(direct):
        p, out, chance, flags = entries[f]
        who = sorted(name.get(u) or hex(u) for u in users[f])
        print(f"{f:08X} {name[f]} [{p}] none {chance}% flags {flags}: {sum(ref in staff for _, ref, _ in out)}/{len(out)} levels {sorted({lv for lv, ref, _ in out if ref in staff})}"
              f" | {len(who)} users: {', '.join(who)[:260]}")
