"""Which global numbers a save of Oblivion Remastered carries, and what each of them is worth there and in the plugins.

A global kept in a save comes back with every load, so a new value in a plugin does not reach a hero who is on his way.
Made on 24 December 2026 for SkillMaxAlchemy of SimpleUncappedSkills.esp, case A6 of testcases/TC_komp_alchemy.md.

    python -B -X utf8 testcases/tools/komp_save_globals.py <save.sav> [<part of a name> ...]

Without a name: only the count, how many numbers could be named and how many differ from the plugins. Reads files only.
Layout, UESP «Oblivion Mod:Save File Format», section Globals: behind the offset of the table and the number of records stand
next object, world, x, y (4 bytes each), the place of the hero (cell, x, y, z), a count of 2 bytes, then pairs of a place in the table of forms and a float.
Control: the pairs are believed only when nearly every one of them is a GLOB record of the plugins the save names.
"""
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from komp_save_changes import Save  # noqa: E402

DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")


def globals_of(path, index):
    """GLOB records of one plugin: full form in the order of the save -> (name, value)."""
    d = path.read_bytes()
    masters, at, end = [], 20, 20 + struct.unpack_from("<I", d, 4)[0]
    while at < end:
        n = struct.unpack_from("<H", d, at + 4)[0]
        if d[at:at + 4] == b"MAST":
            masters.append(d[at + 6:at + 6 + n].rstrip(b"\0").decode("cp1251", "replace").lower())
        at += 6 + n
    out = {}
    while at < len(d):
        tag, size = d[at:at + 4], struct.unpack_from("<I", d, at + 4)[0]
        if tag == b"GRUP" and d[at + 8:at + 12] != b"GLOB" and struct.unpack_from("<I", d, at + 12)[0] == 0:
            at += size                     # another top group
            continue
        if tag == b"GRUP":
            at += 20
            continue
        if tag == b"GLOB":
            form, body, f, i = struct.unpack_from("<I", d, at + 12)[0], d[at + 20:at + 20 + size], {}, 0
            while i + 6 <= len(body):
                n = struct.unpack_from("<H", body, i + 4)[0]
                f[body[i:i + 4]] = body[i + 6:i + 6 + n]
                i += 6 + n
            own = form >> 24
            name = masters[own] if own < len(masters) else path.name.lower()
            if name in index:
                out[index[name] << 24 | form & 0xFFFFFF] = f[b"EDID"].rstrip(b"\0").decode("latin1"), struct.unpack("<f", f[b"FLTV"])[0], path.name
        at += 20 + size
    return out


def read(path):
    s = Save(path)
    at = 38 + struct.unpack_from("<I", s.b, 34)[0]
    count, at = s.b[at], at + 1
    for _ in range(count):
        at += 1 + s.b[at]
    at += 8 + 16 + 16                      # table and count · next object, world, x, y · cell and place of the hero
    number = struct.unpack_from("<H", s.b, at)[0]
    # the form is a place in the table of forms at the end of the save, not the form itself
    total = struct.unpack_from("<I", s.b, s.table)[0]
    forms = struct.unpack_from(f"<{total}I", s.b, s.table + 4)
    raw = [struct.unpack_from("<If", s.b, at + 2 + 8 * i) for i in range(number)]
    pairs = [(forms[f] if f < total else 0xFFFFFFFF, v) for f, v in raw]
    index = {p.lower(): i for i, p in enumerate(s.plugins)}
    known, missing = {}, []
    for p in s.plugins:
        if (DATA / p).is_file():
            known.update(globals_of(DATA / p, index))
        else:
            missing.append(p)
    return s, pairs, known, missing


def main():
    s, pairs, known, missing = read(sys.argv[1])
    named = [(f, v, *known[f]) for f, v in pairs if f in known]
    print(Path(sys.argv[1]).name, "| version", s.version, "|", len(s.plugins), "plugins,", len(missing), "not installed |", len(pairs), "globals,", len(named), "named")
    if len(pairs) < 20 or len(named) < 0.8 * len(pairs):
        raise SystemExit("too few of the pairs are globals of the plugins: the place was read wrongly or many plugins are gone")
    print("in the plugins", len(known), "globals, in the save", len({f for f, _ in pairs}), "| differ from the plugin:", sum(abs(v - w) > 1e-6 for _, v, _, w, _ in named))
    for word in sys.argv[2:]:
        for f, (name, w, p) in known.items():
            if word.lower() in name.lower():
                in_save = [v for g, v in pairs if g == f]
                print(f"  {f:08X} {name:<22} plugin {w:g} ({p}) | save {in_save[0] if in_save else 'NOT IN THE SAVE'}")


if __name__ == "__main__":
    main()
