"""The Russian words of the game itself by their key or by a part of the text, out of Game.locres: no name in our texts is made up.

  komp_game_names.py Game.locres WORD …    every key or text with one of the words, 30 lines at most for each

Game.locres of a build: repak get <payload of SFRusTranslation_P.pak> OblivionRemastered/Content/Localization/Game/ru/Game.locres > ru.locres
Work: one read of 13 MB, two seconds. Nothing is written.
"""
import struct
import sys
from pathlib import Path


def texts(data):
    """{key: text} of a locres of version 2 or 3."""
    version, at = data[16], 17
    if version not in (2, 3):
        raise ValueError(f"locres version {version}")

    def number(form):
        nonlocal at
        value = struct.unpack_from(form, data, at)[0]
        at += struct.calcsize(form)
        return value

    def string():
        nonlocal at
        size = number("<i")
        wide = size < 0
        raw = data[at:at + abs(size) * (2 if wide else 1)]
        at += len(raw)
        return raw.decode("utf-16le" if wide else "latin1").rstrip("\0")

    table = number("<q")
    back, at = at, table
    words = []
    for _ in range(number("<i")):
        words.append(string())
        number("<i")
    at = back
    number("<I")
    out = {}
    for _ in range(number("<I")):
        number("<I")
        string()
        for _ in range(number("<I")):
            number("<I")
            key = string()
            number("<I")
            out[key] = words[number("<i")]
    return out


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    found = texts(Path(sys.argv[1]).read_bytes())
    print(len(found), "texts")
    for word in sys.argv[2:]:
        rows = [(k, v) for k, v in found.items() if word.lower() in k.lower() or word.lower() in v.lower()]
        print(f"{word}: {len(rows)}")
        for k, v in rows[:30]:
            print("  ", k, "|", " ".join(v.split())[:300])
