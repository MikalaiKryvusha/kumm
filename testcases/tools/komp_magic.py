"""Spells, enchantments and who carries them, from Oblivion.esm: komp_magic.py spells|staffs|weapons|scrolls|owners <effect code>[,<code>...] [text]

spells    every spell with one of the effects: form, name, kind, and each effect as code, strength, area, seconds, range
staffs    staffs whose enchantment has one of the effects · weapons  other weapons · scrolls  books with an enchantment
owners    creatures and people that own such a spell, with health and level
text      only names that contain it, for example `spells FIDG StandardFire`
Reads the plugin once, changes nothing. Made for the combat cases of testcases/TC_komp_combat.md.
"""
import runpy
import struct
import sys

HERE = __file__.replace("\\", "/").rsplit("/", 1)[0]
RANGE = ("self", "touch", "target")
KIND = ("spell", "disease", "power", "lesser power", "ability", "poison")


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    what, codes, part = sys.argv[1], sys.argv[2].split(","), (sys.argv[3:] or [""])[0].lower()
    argv, sys.argv = sys.argv, ["x"]
    people = runpy.run_path(HERE + "/komp_people.py", run_name="x")
    sys.argv = argv
    raw, records = people["raw"], people["records"]
    start = 20 + struct.unpack_from("<I", raw, 4)[0]
    magic, items = {}, []
    for tag, form, row in records(start, len(raw), (b"SPEL", b"ENCH", b"WEAP", b"BOOK", b"NPC_", b"CREA")):
        parts = {}
        for t, v in row:
            parts.setdefault(t, v)
        title = parts.get(b"EDID", b"").rstrip(b"\0").decode("latin1")
        if tag in (b"SPEL", b"ENCH"):
            effects, now = [], None
            for t, v in row:
                if t == b"EFIT":
                    code, strength, area, seconds, reach, _ = struct.unpack_from("<4sIIIIi", v)
                    effects.append((code.decode("latin1"), strength, area, seconds, RANGE[reach]))
            kind = struct.unpack_from("<I", parts.get(b"SPIT", parts.get(b"ENIT", bytes(4))))[0]
            magic[form] = (tag, title, kind, effects)
        else:
            items.append((tag, form, title, parts, row))
    wanted = {f for f, m in magic.items() if any(e[0] in codes for e in m[3])}

    def said(form):
        return " + ".join(f"{c} {s} area {a} for {t} s {r}" for c, s, a, t, r in magic[form][3])

    if what == "spells":
        for f in sorted(wanted):
            tag, title, kind, _ = magic[f]
            if tag == b"SPEL" and part in title.lower():
                print(f"{f:08X} {title} [{KIND[kind] if kind < 6 else kind}] {said(f)}")
        return
    for tag, form, title, parts, row in items:
        if part not in title.lower():
            continue
        if what == "owners" and tag in (b"NPC_", b"CREA"):
            own = {struct.unpack("<I", v)[0] for t, v in row if t == b"SPLO"} & wanted
            if own:
                stats = parts.get(b"ACBS", bytes(16))
                data = parts.get(b"DATA", b"")
                health = struct.unpack_from("<I" if tag == b"NPC_" else "<H", data, 21 if tag == b"NPC_" else 8)[0] if len(data) > 24 or tag == b"CREA" else "?"
                print(f"{form:08X} {tag.decode()} {title} health={health} level={struct.unpack_from('<h', stats, 10)[0]:+d}",
                      "; ".join(f"{magic[f][1]}: {said(f)}" for f in own))
        elif what in ("staffs", "weapons", "scrolls") and b"ENAM" in parts:
            ench = struct.unpack("<I", parts[b"ENAM"])[0]
            if ench not in wanted:
                continue
            staff = tag == b"WEAP" and struct.unpack_from("<I", parts.get(b"DATA", bytes(4)))[0] == 4
            if what == ("scrolls" if tag == b"BOOK" else "staffs" if staff else "weapons"):
                print(f"{form:08X} {title} {said(ench)}")


if __name__ == "__main__":
    main()
