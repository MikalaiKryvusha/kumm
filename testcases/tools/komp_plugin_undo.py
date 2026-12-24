"""Which change of a mod another plugin takes back to the value of the game itself. The finished load order, the Bashed Patch included. Epic 180, phase 3.

  komp_plugin_undo.py <composed pack> <en|ru> <report.json> [<tag of record> ...]      Full, original voices
  komp_plugin_undo.py show <report.json> <tag of record> <field> [<how many>]           the values of a group, the game and the mod that lost

A record a plugin brings holds all of its fields, also those the author never touched. When it stands behind a mod that has changed such a field, the change is
gone though nobody wanted that. A finding is: a plugin has set a field of a record of the game to another value than the game, a later plugin has the
value of the game again, and so it stays to the end. Not listed: a value a later mod has changed to a third one, that is a choice, and a record two mods have made.

Compared field by field as the multiset of its values, a form by plugin and number in the fields of FORMS. A form id in another field may look like a change.
Every finding is a question. What the player loses is read by a person, from the values the report holds.
"""
from collections import Counter, defaultdict
import json
from pathlib import Path
import runpy
import struct
import sys

KUMM = Path(__file__).resolve().parents[2]
FILE = runpy.run_path(str(KUMM / ".work/ft_lua_thread/tools/pack050/plugin_file.py"))
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
DATA = "OblivionRemastered/Content/Dev/ObvData/Data/"
STOCK = {"oblivion.esm", "altarespmain.esp", "altardeluxe.esp", "knights.esp"}
# Fields that are nothing but form ids.
FORMS = {b"XCLR", b"XCMT", b"XOWN", b"XGLB", b"XCCM", b"XCWT", b"CNAM", b"SCRI", b"PKID", b"ZNAM", b"QNAM", b"HNAM", b"ENAM", b"WNAM", b"NAM2", b"SPLO", b"RNAM", b"INAM", b"SCRO"}
SKIP = {b"TES4", b"REFR", b"ACHR", b"ACRE", b"LAND", b"PGRD", b"ROAD"}


def is_stock(name):
    return name.lower() in STOCK or name.lower().startswith("dlc")


def values(record, form):
    """{field: multiset of its values}"""
    out = defaultdict(Counter)
    for tag, value, _ in FILE["fields"](record.body):
        if tag in FORMS and value and len(value) % 4 == 0 and record.tag not in (b"QUST", b"GMST"):
            value = tuple(form(x) for x in struct.unpack(f"<{len(value) // 4}I", value))
        out[tag][value] += 1
    return out


def text(value):
    if isinstance(value, tuple):
        return " ".join(f"{p}:{n:06X}" for p, n in value)
    plain = value.rstrip(b"\0")
    return plain.decode("cp1252", "replace") if plain and all(31 < c < 127 for c in plain) else value.hex()[:160]


def main(pack, language, report, *only):
    cat = json.loads((Path(pack) / "catalog.json").read_bytes())
    profile = next(p for p in cat["profiles"] if (p["id"], p["language"]) == ("full", language))
    files = {cat["artifacts"][k]["path"]: cat["artifacts"][k] for k in profile["artifacts"]}
    order = []
    for name in profile["plugins"]:
        item = files.get(DATA + name)
        path = Path(pack) / item["source"] if item else GAME / name
        if path.is_file():
            order.append((name, path.read_bytes()))
        else:
            print("not there:", name)
    mods = [(n, raw) for n, raw in order if not is_stock(n)]
    seen, touched = Counter(), {}
    for name, raw in mods:
        touched[name] = [r for r in FILE["walk"](raw, name) if r.tag not in SKIP and (not only or r.tag.decode("latin-1") in only)]
        seen.update({r.form for r in touched[name]})
    wanted = {f for f, n in seen.items() if n > 1 and is_stock(f[0])}
    print(len(order), "plugins,", len(mods), "of mods,", len(wanted), "records of the game in more than one of them", flush=True)
    base, names, history = {}, {}, defaultdict(list)
    for name, raw in order:
        form = FILE["resolver"](raw, name)
        for r in FILE["walk"](raw, name) if is_stock(name) else touched[name]:
            if r.form in wanted:
                got = values(r, form)
                if is_stock(name):
                    base[r.form] = got
                else:
                    history[r.form].append((name, got))
                for value in got.get(b"EDID", ()):
                    names[r.form] = r.tag.decode("latin-1"), text(value)
    found = []
    for form, steps in history.items():
        if form not in base:
            continue
        for tag in base[form].keys() | {t for _, got in steps for t in got}:
            game, column = base[form].get(tag), [(name, got.get(tag)) for name, got in steps]
            if column[-1][1] != game:
                continue
            changed = [name for name, value in column if value != game]
            if changed:
                last = max(i for i, (_, value) in enumerate(column) if value != game)
                # The change stood until the plugin after the last one that had it.
                found.append(dict(record=names.get(form, ("?", "?"))[0], name=names.get(form, ("?", "?"))[1], form=f"{form[0]}:{form[1]:06X}", field=tag.decode("latin-1"),
                                  lost=column[last][0], also=[c for c in changed if c != column[last][0]], by=column[last + 1][0],
                                  game=[text(v) for v in (game or ())][:4], was=[text(v) for v in (column[last][1] or ())][:4]))
    Path(report).write_text(json.dumps(found, ensure_ascii=False, indent=1), "utf8")
    groups = defaultdict(list)
    for f in found:
        groups[f["by"], f["lost"], f["record"], f["field"]].append(f["name"])
    print(len(found), "changes are back at the value of the game")
    for (by, lost, record, field), records in sorted(groups.items(), key=lambda x: (x[0][0], x[0][1], -len(x[1]))):
        print(f"{by} < {lost} · {record} {field} · {len(records)}: {', '.join(sorted(records)[:5])}")


def show(report, record, field, most=8):
    rows = [f for f in json.loads(Path(report).read_text("utf8")) if (f["record"], f["field"]) == (record, field)]
    print(len(rows), "in the report")
    for f in rows[:int(most)]:
        print(f"{f['name']} {f['form']} · {f['by']} takes it back from {f['lost']}", *(["and", *f["also"]] if f["also"] else []))
        for word, value in (("game", f["game"]), ("mod ", f["was"])):
            print("   ", word, " | ".join(value)[:260] or "no such field")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    if sys.argv[1] == "show":
        show(*sys.argv[2:])
        raise SystemExit
    main(*sys.argv[1:])
