"""Install the KrinikOblivionManager main.lua from the 0.5.0 source into the owner's Full RU test main.

Owner, 19 December 2026 16:04: the logo change goes into the installed Full RU 0.4.0-rc1, the rest stays.
The launcher keeps "Play" only while catalog, payload, receipt and the installed file agree, so one run updates
all four together, the way the launcher's own install leaves them:
  * full-ru and full-en scripts are generated from the source exactly like tools/pack040/menu121.localized_script;
  * payload/<sha256> files are added next to the catalog in <game>/Krinik_Oblivion_Mod_Pack_0_4_0;
  * the two catalog artifacts get the new sha256, size and source;
  * the installed file is written, its receipt entry gets sha256, bytes and writeTime (UTC ticks), recipeId = new catalog sha.
Everything is validated before the first write; backups go to KUMM/.work/logo050/backup once.
`--restore` puts the three backed-up files back (payload additions are harmless and stay).
[NOT-TESTED]
"""
import hashlib
import json
import os
import sys
from pathlib import Path

GAME = Path(os.environ.get("OBLIVION_GAME_DIR", "D:/Games/Oblivion/Oblivion_Remastered"))
PACK = GAME / "Krinik_Oblivion_Mod_Pack_0_4_0"
RECEIPT = GAME / ".komp/installation.json"
SOURCE = Path("D:/work/ai_sandbox/OblivionRemastered/github/mods/KrinikOblivionManager/Scripts/main.lua")
BACKUP = Path("D:/work/ai_sandbox/KUMM/.work/logo050/backup")
PATH = "OblivionRemastered/Binaries/Win64/ue4ss/Mods/KrinikOblivionManager/Scripts/main.lua"
EPOCH_TICKS = 621355968000000000  # .NET DateTime ticks at 1970-01-01 UTC


def sha(data):
    return hashlib.sha256(data).hexdigest()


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


def write_atomic(path, data):
    tmp = path.with_name(path.name + ".komp-tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def restore():
    for name, target in (("catalog.json", PACK / "catalog.json"), ("installation.json", RECEIPT), ("main.lua", GAME / PATH)):
        write_atomic(target, (BACKUP / name).read_bytes())
    print("restored catalog, receipt and main.lua from", BACKUP)


def main(argv):
    if argv == ["--restore"]:
        restore()
        return 0
    cat_bytes = (PACK / "catalog.json").read_bytes()
    rec_bytes = RECEIPT.read_bytes()
    cat = json.loads(cat_bytes)
    rec = json.loads(rec_bytes)
    installed = GAME / PATH
    # Validate the current state before any write.
    if (rec["profile"], rec["language"]) != ("full", "ru") or rec["recipeId"].lower() != sha(cat_bytes):
        raise SystemExit("receipt does not belong to this catalog")
    entry, = [f for f in rec["files"] if f["path"] == PATH]
    ru_key, en_key = "full-ru/" + PATH, "full-en/" + PATH
    if not (sha(installed.read_bytes()) == entry["sha256"].lower() == cat["artifacts"][ru_key]["sha256"].lower()):
        raise SystemExit("installed manager script differs from receipt or catalog")
    src = SOURCE.read_bytes()
    bodies = {"ru": localized(src, "ru"), "en": localized(src, "en")}
    if bodies["ru"] == installed.read_bytes():
        print("already installed", sha(bodies["ru"]))
        return 0
    BACKUP.mkdir(parents=True, exist_ok=True)
    for name, data in (("catalog.json", cat_bytes), ("installation.json", rec_bytes), ("main.lua", installed.read_bytes())):
        if not (BACKUP / name).exists():
            (BACKUP / name).write_bytes(data)
    for lang, key in (("ru", ru_key), ("en", en_key)):
        body = bodies[lang]
        digest = sha(body)
        payload = PACK / "payload" / digest
        if not payload.exists():
            write_atomic(payload, body)
        if sha(payload.read_bytes()) != digest:
            raise SystemExit("payload write failed " + lang)
        cat["artifacts"][key].update(sha256=digest, size=len(body), source="payload/" + digest)
    new_cat = json.dumps(cat, indent=1, ensure_ascii=False).replace("\n", "\r\n").encode("utf-8")
    write_atomic(PACK / "catalog.json", new_cat)
    write_atomic(installed, bodies["ru"])
    st = installed.stat()
    entry.update(sha256=sha(bodies["ru"]), bytes=st.st_size, writeTime=EPOCH_TICKS + st.st_mtime_ns // 100)
    rec["recipeId"] = sha(new_cat)
    write_atomic(RECEIPT, json.dumps(rec, separators=(",", ":"), ensure_ascii=False).encode("utf-8"))
    # Read everything back.
    check_cat = (PACK / "catalog.json").read_bytes()
    check_rec = json.loads(RECEIPT.read_bytes())
    ok = (sha(check_cat) == check_rec["recipeId"] and sha(installed.read_bytes()) == sha(bodies["ru"])
          and json.loads(check_cat)["artifacts"][ru_key]["sha256"] == sha(bodies["ru"]))
    print("installed manager script", sha(bodies["ru"]), "recipe", check_rec["recipeId"][:12], "consistent", ok)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
