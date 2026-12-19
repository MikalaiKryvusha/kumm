"""Install the KrinikOblivionManager main.lua from the 0.5.0 source into the owner's Full RU test main.

Owner, 19 December 2026 16:04: the logo change goes into the installed Full RU 0.4.0-rc1, the rest stays.
The launcher keeps "Play" only while catalog, payload, receipt and the installed file agree, so one run updates
all four together, the way the launcher's own install leaves them:
  * full-ru and full-en scripts are generated from the source exactly like tools/pack040/menu121.localized_script;
  * payload/<sha256> files are added next to the catalog in <game>/Krinik_Oblivion_Mod_Pack_0_4_0;
  * the two catalog artifacts get the new sha256, size and source;
  * the installed file is written, its receipt entry gets sha256, bytes and writeTime (UTC ticks), recipeId = new catalog sha.
The swap itself is komp_install_swap.swap, which validates before the first write and reads everything back.
The pre-logo catalogue stays in KUMM/.work/logo050/backup/catalog.json (written by the first install); `--restore`
swaps only the manager script back to the bodies it names, so later installs (Kill Slow Motion) stay as they are.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_install_swap as swap  # noqa: E402

SOURCE = Path("D:/work/ai_sandbox/OblivionRemastered/github/mods/KrinikOblivionManager/Scripts/main.lua")
BACKUP = Path("D:/work/ai_sandbox/KUMM/.work/logo050/backup")
PATH = "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionManager/Scripts/main.lua"


def localized(src, lang):
    """The same cut as tools/pack040/menu121.localized_script for the manager script."""
    start, end = b"local function english()", b"local function label("
    if src.count(start) != 1 or src.count(end) != 1:
        raise ValueError("revalidate language selection in the manager script")
    a, b = src.index(start), src.index(end)
    if src[a:b].count(b"GetCurrentLanguage") != 1:
        raise ValueError("unexpected locale source in the manager script")
    flag = b"true" if lang == "en" else b"false"
    return src[:a] + b"local function english() return " + flag + b" end\n" + src[b:]


def restore():
    """Swap the manager script back to the bodies the pre-logo catalogue names."""
    old = json.loads((BACKUP / "catalog.json").read_bytes())["artifacts"]
    bodies = {lang: swap.payload(old["full-%s/%s" % (lang, PATH)]["sha256"].lower()) for lang in ("ru", "en")}
    return swap.swap(PATH, bodies, "manager script before the logo")


def main(argv):
    if argv == ["--restore"]:
        return 0 if restore() else 1
    if argv:
        raise SystemExit("usage: komp_logo_install.py [--restore]")
    if not (BACKUP / "catalog.json").exists():
        BACKUP.mkdir(parents=True, exist_ok=True)
        swap.write_atomic(BACKUP / "catalog.json", (swap.PACK / "catalog.json").read_bytes())
    src = SOURCE.read_bytes()
    bodies = {"ru": localized(src, "ru"), "en": localized(src, "en")}
    return 0 if swap.swap(PATH, bodies, "manager script") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
