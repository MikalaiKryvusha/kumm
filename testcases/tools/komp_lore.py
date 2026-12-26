"""The game's own texts in both languages side by side, for lore, names and the voice of Cyrodiil.

  komp_lore.py <regular expression over the English text> [most rows] [longest text]       one row: English | Russian | key
  komp_lore.py --ru <regular expression over the Russian text> [most rows] [longest text]

Reads en.locres and ru.locres of .work/voice_lipsync/text, unpacked from the game and from the Russian language of the pack in December 2026. Notes made
from it: researches/oblivion/LORE_ru.md. Equal pairs are printed once, short texts first. Work: one pass over 90 thousand lines, about a second.
"""
import importlib.util
from pathlib import Path
import re
import sys

TEXT = Path(__file__).resolve().parents[2] / ".work/voice_lipsync/text"
spec = importlib.util.spec_from_file_location("locres", "D:/work/ai_sandbox/ConanExiles/_config/devkit/locres.py")
locres = importlib.util.module_from_spec(spec)
spec.loader.exec_module(locres)


def pairs():
    english, russian = ({e.key: e.tr or "" for e in locres.read(str(TEXT / f"{lang}.locres"))[1]} for lang in ("en", "ru"))
    return [(english[k], russian[k], k) for k in english if k in russian]


if __name__ == "__main__":
    args = sys.argv[1:]
    side = 1 if args and args[0] == "--ru" else 0
    args = args[side:]
    pattern, most, longest = re.compile(args[0], re.I), int(args[1]) if len(args) > 1 else 40, int(args[2]) if len(args) > 2 else 400
    seen, rows = set(), []
    for row in pairs():
        if len(row[side]) <= longest and pattern.search(row[side]) and row[:2] not in seen:
            seen.add(row[:2])
            rows.append(row)
    rows.sort(key=lambda r: len(r[0]))
    print(len(rows), "pairs")
    for row in rows[:most]:
        print(" | ".join(x.replace("\r", "").replace("\n", " / ") for x in row))
