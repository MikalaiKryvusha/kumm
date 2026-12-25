"""What did a plugin that left the pack give to the mods that stayed? The class of KUMM bug 308. Reads two catalogues and the plugins of the game, no game run.

  komp_lost_repairs.py <folder of the old pack> <folder of the pack of today> [ru|en]

For every plugin of the old Full that the pack of today lacks: each record it changed and did not make itself, which mods that stayed hold the same record, and whether the last version
of today is another one. A record nobody else of the mods touches is a feature that went with its plugin. A record that a mod which stayed holds too is a repair that may be missing.
The second tie is the one of bug 308: a lost record named a thing, the key, that the version of today no longer names, and a mod that stayed holds or uses that thing. The tool proves itself
on it: KrinikMapQuest.esp has to be reported with the key 000D50 and the mod of the spire.
The bytes of a record are compared field by field, the numbers of forms as (plugin, number), so another load order is no difference. First run 25 December 2026, the table stands in bug 308.
"""
import collections
import json
from pathlib import Path
import runpy
import struct
import sys

KUMM = Path(__file__).resolve().parents[2]
FILE = runpy.run_path(str(next(p for p in (KUMM / ".work/ft_047/tools/pack050/plugin_file.py", KUMM.parent / "OblivionRemastered/tools/pack050/plugin_file.py") if p.exists())))
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
STOCK = ("oblivion.esm", "altar", "dlc", "knights.esp", "unofficial oblivion remastered patch", "bashed patch")
NAMED = {b"SCRO", b"SCRI", b"NAME", b"CNTO", b"PNAM", b"QSTI", b"SNAM", b"LNAM", b"ENAM", b"ZNAM", b"LVLO"}


def order(pack, language):
    """[(name, bytes)] of the Full edition in load order."""
    cat = json.loads((pack / "catalog.json").read_text("utf-8-sig"))
    profile = next(p for p in cat["profiles"] if (p["id"], p["language"]) == ("full", language))
    own = {cat["artifacts"][k]["path"].rsplit("/", 1)[-1].lower(): pack / cat["artifacts"][k]["source"] for k in profile["artifacts"] if cat["artifacts"][k]["path"].lower().endswith((".esp", ".esm"))}
    return [(n, (own.get(n.lower()) or GAME / n).read_bytes()) for n in profile["plugins"] if n.lower() in own or (GAME / n).exists()]


def plain(form, body):
    """The fields of a record with the forms in them by name, as far as a field is known to begin with one."""
    out = []
    for tag, value, _ in FILE["fields"](body):
        if tag in NAMED and len(value) >= 4:
            try:
                value = repr(form(struct.unpack_from("<I", value)[0])).encode() + value[4:]
            except (IndexError, KeyError, ValueError):
                pass
        out.append((tag, value))
    return out


def records(name, data):
    form = FILE["resolver"](data, name)
    for r in FILE["walk"](data, name):
        if r.tag not in (b"TES4", b"CELL", b"WRLD", b"PGRD", b"LAND"):
            yield r.form, r.tag.decode(), form, r.body


def named(form, body):
    """Every form a record names in a field that is known to begin with one."""
    out = set()
    for tag, value, _ in FILE["fields"](body):
        if tag in NAMED and len(value) >= 4:
            try:
                out.add(form(struct.unpack_from("<I", value)[0]))
            except (IndexError, KeyError, ValueError):
                pass
    return out


def main(old, new, language="ru"):
    old, new = order(Path(old), language), order(Path(new), language)
    here = {n.lower() for n, _ in new}
    today, users = collections.defaultdict(list), collections.defaultdict(set)
    for name, data in new:
        for number, tag, form, body in records(name, data):
            today[number].append((name, form, body))
            if not name.lower().startswith(STOCK):          # the things a mod of today changes or uses
                for thing in {number, *named(form, body)}:
                    users[thing].add(name)
    for name, data in old:
        if name.lower() in here:
            continue
        own = alone = 0
        shared, away, ties = [], 0, collections.defaultdict(set)
        for number, tag, form, body in records(name, data):
            rows = today.get(number)
            if rows and number[0] != name.lower() and tag in ("SCPT", "QUST", "INFO"):         # what acts. A chest that named a gem ties itself to half of the pack
                for thing in named(form, body) - named(*rows[-1][1:]):
                    for mod in users.get(thing, ()):
                        ties[mod].add(f"{tag} {number[1]:06X} named {thing[1]:06X} of {thing[0]}")
            if number[0] == name.lower():
                own += 1
            elif not rows:
                away += 1
            else:
                mods = [n for n, _, _ in rows if not n.lower().startswith(STOCK)]
                if mods and plain(form, body) != plain(*rows[-1][1:]):
                    said = dict(FILE["fields"](body) and [(t, v) for t, v, _ in FILE["fields"](body)]).get(b"EDID", b"").rstrip(b"\0").decode("cp1252")
                    shared.append((tag, f"{number[1]:06X}", said, mods))
                else:
                    alone += 1
        print(f"{name}: {own} records of its own, {alone} of the game that no mod of today holds or that are the same, {away} of plugins that left too, {len(shared)} shared with a mod that stayed")
        by_mod = collections.defaultdict(list)
        for tag, number, said, mods in shared:
            by_mod[mods[-1]].append(f"{tag} {number} {said}".strip())
        for mod, rows in by_mod.items():
            print(f"      with {mod}: {len(rows)} ·", "; ".join(rows[:8]))
        for mod, rows in ties.items():
            print(f"      a thing of {mod}: {len(rows)} ·", "; ".join(sorted(rows)[:5]))


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
