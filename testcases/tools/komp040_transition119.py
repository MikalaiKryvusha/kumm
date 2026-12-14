"""Inventory of one exact KOMP migration pair. Never inspect a player's saves."""
import hashlib
import json
from pathlib import Path

PACK = Path(__file__).resolve().parents[3] / "OblivionRemastered"
OLD = PACK / "releases/0.3.0/Krinik_Oblivion_Mod_Pack_0_3_0"
NEW = PACK / "_work/inventory116/Krinik_Oblivion_Mod_Pack_0_4_0"
MANIFEST = PACK / "releases/0.3.0/release_v0.3.0c/manifest.json"
SOURCE = "788059808cc7a21da239909d2ec5793ae600fadbee2df75721dd95f36bc3c05f"
TARGET = "1ff688af51f6757cbba8549b2205aa2e85c04e6cb6a7715555c338eeea4de7df"


def check(ok, label):
    if not ok:
        raise ValueError(label)


def load(root, digest):
    raw = (root / "catalog.json").read_bytes()
    check(hashlib.sha256(raw).hexdigest() == digest, "Catalogue changed. Repeat migration evidence.")
    d = json.loads(raw)
    seen = set()
    for entry in d["artifacts"].values():
        path = (root / entry["source"]).resolve()
        check(path.is_relative_to(root.resolve()) and path.stat().st_size == entry["size"], entry["source"])
        key = path, entry["sha256"]
        if key not in seen:
            with path.open("rb") as stream:
                check(hashlib.file_digest(stream, "sha256").hexdigest() == key[1], entry["source"])
            seen.add(key)
    return d


def inventory(data, profile, lang):
    row, = [x for x in data["profiles"] if (x["id"], x["language"]) == (profile, lang)]
    items = [data["artifacts"][k] for k in row["artifacts"]]
    files = {item["path"]: item["sha256"] for item in items}
    plugins = row["plugins"]
    check(len(set(k.casefold() for k in files)) == len(items), "Duplicate paths")
    check(len(set(k.casefold() for k in plugins)) == len(plugins), "Duplicate plugins")
    return files, plugins


def diff(old, new, profile, lang):
    a, left = inventory(old, profile, lang)
    b, right = inventory(new, profile, lang)
    common = [k for k in left if k in right]
    return dict(profile=profile, language=lang, verdict="unknown", sourceFiles=len(a), destinationFiles=len(b),
                addedFiles=len(b.keys()-a.keys()), removedFiles=sorted(a.keys()-b.keys()),
                modifiedFiles=sorted(k for k in a.keys() & b.keys() if a[k] != b[k]),
                sourcePlugins=len(left), destinationPlugins=len(right),
                addedPlugins=[k for k in right if k not in left], removedPlugins=[k for k in left if k not in right],
                changedPositions=[dict(plugin=k, oldIndex=left.index(k), newIndex=right.index(k))
                                  for k in common if left.index(k) != right.index(k)],
                sameRelativeOrder=common == [k for k in right if k in left])


def report():
    manifest = json.loads(MANIFEST.read_bytes())
    source, = [x for x in manifest["files"] if x["path"] == "catalog.json"]
    check(source["sha256"] == SOURCE and manifest["version"] == "0.3.0", "Wrong source release")
    old, new = load(OLD, SOURCE), load(NEW, TARGET)
    build = {k: old[k] for k in ("gameBuild", "gameVersion", "executableSha256")}
    check(all(new[k] == v for k, v in build.items()), "Different game builds")
    return dict(source=SOURCE, target=TARGET, game=build,
                profiles=[diff(old, new, p, lang) for p in ("fixed", "full") for lang in ("en", "ru")])


if __name__ == "__main__":
    print(json.dumps(report(), ensure_ascii=False, indent=2))
