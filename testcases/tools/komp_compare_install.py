"""Compare the installed Full RU receipt with the Full RU profile of the published 0.4.0 and the local RC1 catalogues.

One-off read-only comparison: path -> sha256 sets, differences grouped by mod folder.
"""
import json
import sys
from collections import Counter

GAME = r"D:/Games/Oblivion/Oblivion_Remastered/.komp/installation.json"
CATS = {
    "release": r"D:/work/ai_sandbox/OblivionRemastered/releases/0.4.0/Krinik_Oblivion_Mod_Pack_0_4_0/catalog.json",
    "rc1": r"D:/work/ai_sandbox/OblivionRemastered/releases/0.4.0-rc1/Krinik_Oblivion_Mod_Pack_0_4_0/catalog.json",
}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def full_ru(cat):
    prof, = [p for p in cat["profiles"] if p["id"] == "full" and p["language"] == "ru"]
    return {cat["artifacts"][k]["path"]: cat["artifacts"][k]["sha256"].lower() for k in prof["artifacts"]}


def area(path):
    parts = path.split("/")
    for marker in ("Mods", "~mods", "LogicMods", "Plugins", "Data"):
        if marker in parts:
            i = parts.index(marker)
            return "/".join(parts[i:i + 2])
    return "/".join(parts[:3])


def main():
    installed = {f["path"]: f["sha256"].lower() for f in load(GAME)["files"]}
    print("installed files", len(installed))
    for name, path in CATS.items():
        cat = load(path)
        ref = full_ru(cat)
        only_inst = sorted(set(installed) - set(ref))
        only_ref = sorted(set(ref) - set(installed))
        changed = sorted(p for p in set(ref) & set(installed) if ref[p] != installed[p])
        print(f"\n== vs {name} {cat.get('release')} full/ru files {len(ref)}: only installed {len(only_inst)}, only {name} {len(only_ref)}, different {len(changed)}")
        for label, items in (("only installed", only_inst), ("only " + name, only_ref), ("different", changed)):
            c = Counter(area(p) for p in items)
            for k, v in c.most_common(25):
                print(f"  {label:16} {v:4}  {k}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
