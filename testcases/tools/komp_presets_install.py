"""Install the KrinikOblivionCharacterSaver scripts («Облики») from the 0.5.0 source into the owner's Full RU test main.

Bug 199 work, 19 December 2026. The launcher keeps "Play" only while catalogue, payload, receipt and the installed file
agree, so each file goes through komp_install_swap.swap, which validates before the first write and reads everything back.
  * main.lua: full-ru and full-en bodies are cut from the source exactly like tools/pack040/menu121.localized_script
    (the locale lookup becomes `local ru=true|false`);
  * appearance.lua: the source as it is, the same body for both languages.
The first run keeps the catalogue it found in KUMM/.work/import199/presets_backup/catalog.json; `--restore` swaps only
these two scripts back to the bodies that catalogue names. Trigger: one manual run. Work: two files. [NOT-TESTED]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_install_swap as swap  # noqa: E402

SOURCE = Path("D:/work/ai_sandbox/OblivionRemastered/github/mods/KrinikOblivionCharacterSaver")
BACKUP = Path("D:/work/ai_sandbox/KUMM/.work/import199/presets_backup")
MODDIR = "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionCharacterSaver/Scripts/"
FILES = ("main.lua", "appearance.lua")


def localized(src, lang):
    """The same cut as tools/pack040/menu121.localized_script for the editor script."""
    start, end = b"    local locale=StaticFindObject(", b"    local s={menu=m,ru=ru,"
    if src.count(start) != 1 or src.count(end) != 1:
        raise ValueError("revalidate language selection in the editor script")
    a, b = src.index(start), src.index(end)
    if src[a:b].count(b"GetCurrentLanguage") != 1:
        raise ValueError("unexpected locale source in the editor script")
    flag = b"true" if lang == "ru" else b"false"
    return src[:a] + b"    local ru=" + flag + b"\n" + src[b:]


def bodies(name):
    src = (SOURCE / name).read_bytes()
    if name == "main.lua":
        return {"ru": localized(src, "ru"), "en": localized(src, "en")}
    return {"ru": src, "en": src}


def restore():
    old = json.loads((BACKUP / "catalog.json").read_bytes())["artifacts"]
    ok = True
    for name in FILES:
        path = MODDIR + name
        found = {lang: swap.payload(old["full-%s/%s" % (lang, path)]["sha256"].lower()) for lang in ("ru", "en")}
        ok = swap.swap(path, found, name + " before this install") and ok
    return ok


def main(argv):
    if argv == ["--restore"]:
        return 0 if restore() else 1
    if argv:
        raise SystemExit("usage: komp_presets_install.py [--restore]")
    if not (BACKUP / "catalog.json").exists():
        BACKUP.mkdir(parents=True, exist_ok=True)
        swap.write_atomic(BACKUP / "catalog.json", (swap.PACK / "catalog.json").read_bytes())
    ok = True
    for name in FILES:
        ok = swap.swap(MODDIR + name, bodies(name), name) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
