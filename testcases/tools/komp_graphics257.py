"""Rebuild Full graphics from a local 0.4.1 input and verify the installed result read-only."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root.parent/"OblivionRemastered/tools/pack050"))
import graphics


def verify(condition, error):
    if not condition:
        raise ValueError(error)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path, help="Pre-change catalog.json")
    parser.add_argument("pack", type=Path, help="Directory holding the assembled catalog and payload")
    parser.add_argument("game", type=Path, help="Game root for verified stock assets and installed files")
    args = parser.parse_args()
    before = json.loads(args.baseline.read_bytes())
    actual = json.loads((args.pack/"catalog.json").read_bytes())
    candidate = copy.deepcopy(before)
    generated = {}

    def read(path):
        digest = before["artifacts"]["full/"+path]["sha256"]
        return (args.pack/"payload"/digest).read_bytes()

    graphics.apply(candidate, read, generated)
    graphics.replace_fov(candidate, args.game, generated)
    verify(candidate == actual, "Rebuilt profile or artifact differs from the assembled catalogue")
    for profile in before["profiles"]:
        if profile["id"] == "fixed":
            for key in profile["artifacts"]:
                verify(before["artifacts"][key] == actual["artifacts"][key], key)
    for key, item in actual["artifacts"].items():
        digest = item["sha256"]
        if digest not in generated or not key.startswith("full/"):
            continue
        path = item["path"]
        if path != graphics.PATH and not path.startswith(graphics.PACK+graphics.NAME+"."):
            continue  # Empty .pak containers can share a content digest.
        data = generated[digest]
        verify(hashlib.sha256(data).hexdigest() == digest, path)
        verify(data == (args.pack/item["source"]).read_bytes(), "Mismatched payload "+path)
        verify(data == (args.game/path).read_bytes(), "Mismatched installed file "+path)
    for ext in graphics.BETTER:
        verify(not (args.game/graphics.PACK/("000_BetterFoV_P"+ext)).exists(), "Stale Better FoV")
    for profile in actual["profiles"]:
        if profile["id"] == "full":
            paths = [actual["artifacts"][k]["path"] for k in profile["artifacts"]]
            verify(sum(p.startswith(graphics.PACK+graphics.NAME+".") for p in paths)==3, "Missing container")
            verify(paths.count(graphics.PATH)==1, "Missing or duplicate Rabbit script")
    print("PASS: rebuilt catalogue, lighting script, FOV containers, Full EN/RU and Fixed invariants")


if __name__ == "__main__":
    main()
