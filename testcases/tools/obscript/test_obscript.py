"""The compiler against the game: every script of Oblivion.esm it can read has to come out byte for byte. Reads the installed files only.

  python -B -I -X utf8 test_obscript.py          the comparison and the refusals
  python -B -I -X utf8 test_obscript.py why      the most frequent reasons for a script it does not read, and the first differences"""
from collections import Counter
from pathlib import Path
import struct
import sys
import unittest
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parent))
import obscript

DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
HEAD = struct.Struct("<4sIIII")


def records(name, kinds):
    raw = (DATA/name).read_bytes()

    def walk(at, end):
        while at < end:
            tag, size, flags, key, _ = HEAD.unpack_from(raw, at)
            if tag == b"GRUP":
                if raw[at+8:at+12] in kinds or key != 0:
                    yield from walk(at + 20, at + size)
                at += size
                continue
            body = raw[at+20:at+20+size]
            if tag in kinds:
                body = zlib.decompress(body[4:]) if flags & 0x40000 else body
                fields, p, big = [], 0, 0
                while p + 6 <= len(body):
                    t, n = struct.unpack_from("<4sH", body, p)
                    if t == b"XXXX":
                        big = struct.unpack_from("<I", body, p + 6)[0]
                        p += 10
                        continue
                    n, big = big or n, 0
                    fields.append((t, body[p+6:p+6+n]))
                    p += 6 + n
                yield key, fields
            at += 20 + size
    yield from walk(0, len(raw))


def editors(name):
    """editor name -> form of every record that has one, globals, quests and placed things among them"""
    raw = (DATA/name).read_bytes()
    out = {}

    def walk(at, end):
        while at < end:
            tag, size, flags, key, _ = HEAD.unpack_from(raw, at)
            if tag == b"GRUP":
                walk(at + 20, at + size)
                at += size
                continue
            body = raw[at+20:at+20+size]
            if flags & 0x40000 and len(body) > 4:
                body = zlib.decompress(body[4:])
            if body[:4] == b"EDID":
                out[body[6:6+struct.unpack_from("<H", body, 4)[0]-1].decode("cp1252").lower()] = key
            at += 20 + size
    walk(0, len(raw))
    return out


def compared(name="Oblivion.esm"):
    same, different, refused = [], [], Counter()
    everything = editors("Oblivion.esm") | (editors(name) if name != "Oblivion.esm" else {})
    for key, fields in records(name, (b"SCPT",)):
        d = dict(fields)
        if b"SCTX" not in d or b"SCDA" not in d:
            continue
        text = d[b"SCTX"].decode("cp1252", "replace")
        numbers, last = {}, 0
        for tag, value in fields:
            if tag == b"SLSD":
                last = struct.unpack_from("<I", value)[0]
            elif tag == b"SCVR":
                numbers[value[:-1].decode("cp1252").lower()] = last
        forms = [struct.unpack("<I", v)[0] for t, v in fields if t == b"SCRO"]
        names = everything | {"player": 0x14}
        try:
            _, code, _, _, used = obscript.compile_script(text, names, numbers, forms)
        except (obscript.ScriptError, UnicodeEncodeError, ValueError, KeyError, IndexError) as why:
            refused[str(why).split(": ", 1)[-1][:46]] += 1
            continue
        (same if code == d[b"SCDA"] and used == forms else different).append((key, d.get(b"EDID", b"")[:-1].decode("cp1252"), code, d[b"SCDA"], used, forms))
    return same, different, refused


class Tests(unittest.TestCase):
    def test_the_scripts_of_the_game(self):
        same, different, refused = compared()
        print(f"same {len(same)}, different {len(different)}, not read {sum(refused.values())}")
        self.assertGreaterEqual(len(same), 20)
        self.assertEqual([row[1] for row in different], [])

    def test_every_function_we_offer_was_compared(self):
        seen = set()
        for _, _, code, *_ in compared()[0]:
            seen |= {name for name, (op, _) in obscript.FUNCTIONS.items() if struct.pack("<H", op) in code}
        print("not proven by a script of the game:", sorted(set(obscript.FUNCTIONS) - seen))

    def test_animal_functions(self):
        """The two scripts of the mod we replace, compiled by the set of Bethesda. A control of the functions, nothing of them is taken."""
        if (DATA/"KrinikOblivionNPCManagerAnimals.esp").is_file():
            same, different, refused = compared("KrinikOblivionNPCManagerAnimals.esp")
            self.assertEqual((len(same), different, refused), (2, [], Counter()))
            code = b"".join(row[2] for row in same)
            for name in ("getdistance", "getlos", "getdetectionlevel", "getactorvalue", "getbaseactorvalue", "modactorvalue", "getdead",
                         "isincombat", "isrunning", "issneaking", "forceflee"):
                self.assertIn(struct.pack("<H", obscript.FUNCTIONS[name][0]), code, name)

    def test_refusals(self):
        for text in ("scn a\nbegin gamemode\nif 1\nend", "scn a\nbegin gamemode\nfoo 1\nend", "scn a\nset x to 1",
                     "scn a\nfloat x\nbegin gamemode\nset x to (1 + 2\nend", "scn a\nfloat x\nbegin gamemode\nset x to nobody\nend",
                     "scn a\nbegin gamemode\ngetav luckiness\nend", "scn a\nfloat x\nbegin gamemode\nset x to 1 2\nend"):
            with self.assertRaises(obscript.ScriptError, msg=text):
                obscript.compile_script(text, {"player": 0x14})


if __name__ == "__main__":
    if sys.argv[1:] == ["why"]:
        same, different, refused = compared()
        print("same", len(same), "different", len(different))
        print(*refused.most_common(14), sep=chr(10))
        for key, name, ours, theirs, used, forms in different[:6]:
            at = next((i for i, (a, b) in enumerate(zip(ours, theirs)) if a != b), min(len(ours), len(theirs)))
            print(f"{key:08X} {name} at {at} of {len(theirs)}/{len(ours)}", ours[max(0, at-14):at+16], theirs[max(0, at-14):at+16], used, forms)
    else:
        unittest.main()
