"""Whom does a mod of combat styles touch? Counts people and creatures by the style their last record in the load order names. No game run. Its first count, 25 December 2026, stands in ideas/oblivion/nexus-2792.md

  komp_styles.py <plugin with CSTY records> [<regex on the editor id> ...]     the counts, then every kind given as a regex, then what the styles change
  komp_styles.py <plugin> names <regex>                                        the people and creatures of a kind, one a line, with their style

A style hangs on the record of a person or creature, field ZNAM. Who has none fights by settings of the game that no style changes.
CSTD, read against the page of UESP: dodge chance byte 0, pause between two actions floats 28 and 32, block chance byte 36, attack chance byte 37, power attack chance byte 52,
how long a blow is held back floats 72 and 76.
"""
import collections
from pathlib import Path
import re
import runpy
import struct
import sys

KUMM = Path(__file__).resolve().parents[2]
FILE = runpy.run_path(str(next(p for p in (KUMM / ".work/ft_047/tools/pack050/plugin_file.py", KUMM.parent / "OblivionRemastered/tools/pack050/plugin_file.py") if p.exists())))
DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
KINDS = ("BanditMelee BanditBoss BanditMissile BanditWizard MarauderMelee MarauderBoss MarauderMissile MarauderMage VampireMelee VampireArcher VampireMage Necromancer Conjurer Dremora MythicDawn "
         "Highwayman Guard Goblin Skeleton Zombie Ghost Wraith Lich Troll Ogre Minotaur Wolf Bear Rat Boar MountainLion MudCrab Spriggan Scamp Clannfear Daedroth SpiderDaedra Xivilai Atronach "
         "Slaughterfish Grummite Elytra").split()
BYTES, FLOATS = {"dodge": 0, "block": 36, "attack": 37, "power attack": 52}, {"longest pause": 32, "longest hold": 76}


def read(name, data, tags):
    form = FILE["resolver"](data, name)
    for r in FILE["walk"](data, name):
        if r.tag in tags:
            yield r.form, (r.tag, {t: v for t, v, _ in FILE["fields"](r.body)}, form)


def main(plugin, *words):
    plugin = Path(plugin)
    last = {}
    for name in (x.strip() for x in (DATA / "Plugins.txt").read_text("utf8", "replace").splitlines()):
        if name:
            last.update(read(name, (DATA / name).read_bytes(), (b"NPC_", b"CREA", b"CSTY")))
    new = {form: row[1][b"CSTD"] for form, row in read(plugin.name, plugin.read_bytes(), (b"CSTY",))}
    text = lambda row: row[1][b"EDID"].rstrip(b"\0").decode("cp1252")
    people = []
    for form, row in last.items():
        if row[0] != b"CSTY":
            style = row[2](struct.unpack("<I", row[1][b"ZNAM"][:4])[0]) if b"ZNAM" in row[1] else None
            people.append((form, row[0].decode(), text(row), style, "changed" if style in new else "no style" if style is None else "another style"))
    if words[:1] == ("names",):
        for form, tag, name, style, word in people:
            if re.search(words[1], name):
                print(f"{form[1]:06X} {form[0]} {tag} {name} · {word} · {text(last[style]) if style in last else '-'}")
        return
    for tag, title in (("NPC_", "people"), ("CREA", "creatures")):
        rows = collections.Counter(p[4] for p in people if p[1] == tag)
        print(f"{title}: {sum(rows.values())} ·", ", ".join(f"{v} {k}" for k, v in rows.most_common()))
    for kind in words or KINDS:
        rows = collections.Counter(p[4] for p in people if re.search(kind, p[2]))
        print(f"  {kind:16}", ", ".join(f"{v} {k}" for k, v in rows.most_common()) or "nobody")
    moves = collections.Counter()
    for form, now in new.items():
        was = last[form][1][b"CSTD"]
        for name, at in BYTES.items():
            moves[name, (now[at] > was[at]) - (now[at] < was[at])] += 1
        for name, at in FLOATS.items():
            a, b = (struct.unpack_from("<f", x, at)[0] for x in (was, now))
            moves[name, (b > a) - (b < a)] += 1
    print(f"{len(new)} styles:", " · ".join(f"{name} up {moves[name, 1]}, down {moves[name, -1]}" for name in (*BYTES, *FLOATS)))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
