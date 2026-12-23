"""Is an item free to give to the hero in a test? Reads every active plugin, changes nothing.

    komp_item_ties.py <form of Oblivion.esm>...        what hangs on each item, exit 1 when one of them is tied
    komp_item_ties.py staffs <effect code>             staffs with that single effect on a target that nothing hangs on or names

TIED: the record is marked as a quest item, carries a script or holds an enchantment with a script effect. Such an item acts as soon as
the hero has it: the staff 000E944B ended its quest, the window of the quest stopped the world and every later step failed (EXP-0769).
named: a quest, a script, a line of dialogue or an AI package of somebody else speaks of it. The iron bow is named by a script of the
Shivering Isles and was harmless in six runs, so this is told and does not fail. The form is searched at every offset of those records,
a chance match may name a free item, never the other way round.
"""
from pathlib import Path
import struct
import sys
import zlib

DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
MASTER = "oblivion.esm"
SPEAKS = (b"QUST", b"SCPT", b"DIAL", b"INFO", b"PACK")
WORN = (b"WEAP", b"ARMO", b"CLOT", b"AMMO", b"BOOK")
ITEMS = WORN + (b"MISC", b"ALCH", b"INGR", b"SPEL", b"ENCH")
QUEST_ITEM, PACKED = 0x400, 0x40000


def fields(body):
    at, long = 0, None
    while at + 6 <= len(body):
        tag, n = struct.unpack_from("<4sH", body, at)
        at += 6
        if tag == b"XXXX":
            long = struct.unpack_from("<I", body, at)[0]
            at += n
            continue
        n, long = long or n, None
        yield tag, body[at:at + n]
        at += n


def records(raw, at, end, wanted):
    """Every record of the wanted types. The top groups carry the type as their label, the topics of a dialogue lie one level deeper."""
    while at < end:
        tag, size = struct.unpack_from("<4sI", raw, at)
        if tag == b"GRUP":
            label, kind = struct.unpack_from("<4sI", raw, at + 8)
            if kind or label in wanted:
                yield from records(raw, at + 20, at + size, wanted)
            at += size
            continue
        flags, form = struct.unpack_from("<II", raw, at + 8)
        if tag in wanted:
            body = raw[at + 20:at + 20 + size]
            yield tag, flags, form, list(fields(zlib.decompress(body[4:]) if flags & PACKED else body))
        at += 20 + size


def text(row, tag=b"EDID"):
    return next((v.rstrip(b"\0").decode("latin1") for t, v in row if t == tag), "")


def plugins():
    names = [s.strip() for s in (DATA / "Plugins.txt").read_text("utf-8", "replace").splitlines()]
    return [n for n in names if n and not n.startswith("#")]


def load():
    """The last version of every item of Oblivion.esm, and the speaking records with the forms of Oblivion.esm still as raw bytes."""
    items, speaking = {}, []
    for plugin in plugins():
        raw = (DATA / plugin).read_bytes()
        head = 20 + struct.unpack_from("<I", raw, 4)[0]
        masters = [text([(t, v)], b"MAST").lower() for t, v in fields(raw[20:head]) if t == b"MAST"]
        own = masters.index(MASTER) if MASTER in masters else len(masters) if plugin.lower() == MASTER else None
        if own is None:
            continue
        for tag, flags, form, row in records(raw, head, len(raw), SPEAKS + ITEMS):
            if tag in SPEAKS:
                speaking.append((plugin, tag.decode(), form, text(row), own, row))
            elif form >> 24 == own:
                items[form & 0xFFFFFF] = (plugin, tag, flags, row)
    return items, speaking


def enchantment(form, items):
    parts = dict(items[form][3])
    if items[form][1] not in WORN or len(parts.get(b"ENAM", b"")) != 4:
        return None
    return items.get(struct.unpack("<I", parts[b"ENAM"])[0] & 0xFFFFFF)


def ties(form, items):
    """What acts by itself as soon as the hero has the item."""
    if form not in items:
        return ["no item of Oblivion.esm has this form"]
    _, _, flags, row = items[form]
    found = []
    if flags & QUEST_ITEM:
        found.append("marked as a quest item")
    parts = dict(row)
    if b"SCRI" in parts:
        found.append("carries script %08X" % struct.unpack("<I", parts[b"SCRI"])[0])
    magic = enchantment(form, items)
    if any(t == b"SCIT" for t, _ in (magic[3] if magic else row)):
        found.append("holds a script effect")
    return found


def named(form, speaking):
    """Who else speaks of it."""
    found = []
    for where, kind, number, name, own, lines in speaking:
        wanted = struct.pack("<I", own << 24 | form)
        hit = sorted({t.decode("latin1") for t, v in lines if wanted in v and t not in (b"SCDA", b"SCTX")})
        if hit:
            found.append(f"{kind} {number:08X} {name} of {where} in {', '.join(hit)}")
    return found


def tied(forms):
    """For a runner: the tied ones among its items, before the game is started."""
    items, _ = load()
    return {f: t for f in forms if (t := ties(int(f, 16), items))}


def main(argv):
    if len(argv) < 2:
        raise SystemExit(__doc__)
    items, speaking = load()
    print(len(plugins()), "plugins,", len(items), "items and spells,", len(speaking), "quests, scripts, lines and packages")
    if argv[1] == "staffs":
        for form, (plugin, tag, _, row) in sorted(items.items()):
            if tag != b"WEAP" or struct.unpack_from("<I", dict(row)[b"DATA"])[0] != 4 or not (magic := enchantment(form, items)):
                continue
            effects = [struct.unpack_from("<4sIIII", v) for t, v in magic[3] if t == b"EFIT"]
            single = [e[0].decode("latin1") for e in effects] == [argv[2]] and effects[0][4] == 2
            if single and not ties(form, items) and not named(form, speaking):
                print(f"{form:08X} {text(row)} strength {effects[0][1]} area {effects[0][2]} seconds {effects[0][3]}, last changed by {plugin}")
        return 0
    bad = 0
    for word in argv[1:]:
        form = int(word, 16)
        found, said = ties(form, items), named(form, speaking)
        bad += bool(found)
        print(f"{form:08X}", text(items[form][3]) if form in items else "?", "TIED: " + " · ".join(found) if found else "free",
              f"· named by {len(said)}: {said[0]}" if said else "")
    return int(bool(bad))


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
