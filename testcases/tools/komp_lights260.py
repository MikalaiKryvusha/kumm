"""Verify the assembled Full lighting migration using the installed profile and all catalogue variants."""
import hashlib
import json
from pathlib import Path
import sys


def check(game, before):
    pack = game / "Krinik_Oblivion_Mod_Pack_0_4_1"
    raw = (pack / "catalog.json").read_bytes()
    cat = json.loads(raw)
    receipt = json.loads((game / ".komp/installation.json").read_bytes())
    assert hashlib.sha256(raw).hexdigest() == receipt["recipeId"]
    installed = {f["path"]: f["sha256"] for f in receipt["files"]}
    retired = ("RabbitsRealLightsAndLandscapes", "EnhancedLightRadius")
    for key in ("profiles", "voiceVariants"):
        for profile in cat[key]:
            lang = profile["language"]
            old, = [p for p in before[key] if (p["id"], p["language"]) == (profile["id"], lang)]
            items = [cat["artifacts"][k] for k in profile["artifacts"]]
            if profile["id"] == "fixed":
                assert profile == old
                assert all(cat["artifacts"][k] == before["artifacts"][k] for k in old["artifacts"])
                continue
            assert old["plugins"] == profile["plugins"]
            paths = [item["path"] for item in items]
            assert len(paths) == len(set(path.lower() for path in paths))
            assert not any(name in path for path in paths for name in retired)
            assert sum("KrinikOblivionGraphicsSettings_P." in p for p in paths) == 3
            assert sum(p.endswith("/RealLightsImperialCity.esp") for p in paths) == 1
            for item in items:
                path = item["path"]
                if not any(k in path for k in ("KrinikOblivionGraphics", "/Mods/mods.txt", "RealLightsImperialCity.esp")):
                    continue
                payload = (pack / item["source"]).read_bytes()
                assert hashlib.sha256(payload).hexdigest() == item["sha256"]
                if path.endswith("mods.txt"):
                    assert all(name.encode() not in payload for name in retired)
                    assert payload.count(b"KrinikOblivionGraphics : 1") == 1
                if path.endswith("RealLightsImperialCity.esp"):
                    assert before["artifacts"]["full/"+path] == item
            if key == "profiles" and lang == receipt["language"]:
                assert installed == {item["path"]:item["sha256"] for item in items}
                assert all(hashlib.sha256((game/path).read_bytes()).hexdigest()==sha for path,sha in installed.items())
            print(key, lang, len(paths), "OK")


if __name__ == "__main__":
    check(Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_bytes()))
