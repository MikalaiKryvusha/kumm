"""Names every text key that an author's table defines twice with different words. The game keeps the last one, so one of the two places says the wrong thing.

komp_key_twins.py PACK [MORE.json …]   every MagicLoader table of the pack by its language, then the files named. Exit 1 when a twin is found.

Our translation stands over the table of the author on purpose, so the two layers are asked apart.

Idea 51: the altar of beast essence spoke of speed where it gave luck. json.loads hides the fault, it keeps the last of two equal keys without a word.
"""
import json
from pathlib import Path
import sys


def pairs(text):
    """Every (key, words) of a table in the order of the file, also the ones a plain reader would drop."""
    out = []

    def keep(found):
        out.extend((k, v) for k, v in found if k.startswith("LOC_") and isinstance(v, str))
        return dict(found)

    json.loads(text, object_pairs_hook=keep)
    return out


OURS = "KrinikOblivionRussianLocalisation"


def twins(tables):
    """[(key, [(name, words), …])] of the keys with more than one text. tables: [(name, text)] that are read into the same game."""
    seen = {}
    for name, text in tables:
        for key, words in pairs(text):
            seen.setdefault((name.startswith(OURS), key.lower()), []).append((name, words))
    return [(key, rows) for (_, key), rows in seen.items() if len({words for _, words in rows}) > 1]


def main(pack, *more):
    pack, found = Path(pack), 0
    cat = json.loads((pack / "catalog.json").read_bytes())
    groups = {}
    for p in cat["profiles"] + cat["voiceVariants"]:
        rows = tuple(sorted(k for k in p["artifacts"] if "/MagicLoader/" in cat["artifacts"][k]["path"] and cat["artifacts"][k]["path"].endswith(".json")))
        groups.setdefault(rows, []).append(f"{p['id']}-{p['language']}")
    jobs = [(" ".join(sorted(set(names))), [(cat["artifacts"][k]["path"].rsplit("/", 1)[1], (pack / cat["artifacts"][k]["source"]).read_text("utf-8-sig")) for k in rows])
            for rows, names in groups.items()]
    jobs += [(name, [(Path(name).name, Path(name).read_text("utf-8-sig"))]) for name in more]
    for name, tables in jobs:
        rows = twins(tables)
        found += len(rows)
        print(f"{name}: {len(tables)} tables, {sum(len(pairs(t)) for _, t in tables)} texts, {len(rows)} keys with two texts")
        for key, words in rows:
            print("  " + key)
            for where, text in words:
                print(f"    {where}: {text[:150]!r}")
    return found > 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    raise SystemExit(main(*sys.argv[1:]))
