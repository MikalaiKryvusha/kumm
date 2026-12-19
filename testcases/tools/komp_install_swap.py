"""Swap one file of the owner's installed KOMP build while catalogue, payload, receipt and file stay in agreement.

The launcher keeps "Play" only while they agree, so one swap updates all four together, the way the launcher's own
install leaves them: payload/<sha256> next to the catalogue, the file's full-ru and full-en artifacts, the installed
file, its receipt entry (sha256, bytes, writeTime in UTC ticks) and recipeId = sha256 of the new catalogue.
A restore is a swap back to the previous bodies. It touches only this file's two Full artifacts and one receipt
entry, so it never undoes another tool's install (judge, 19 December 2026: whole-file restores did).
Trigger: one manual run. Work: one file, two catalogue entries, one receipt entry.
Used by komp_logo_install.py and komp_kill_install.py.
"""
import hashlib
import json
import os
from pathlib import Path

GAME = Path(os.environ.get("OBLIVION_GAME_DIR", "D:/Games/Oblivion/Oblivion_Remastered"))
PACK = GAME / "Krinik_Oblivion_Mod_Pack_0_4_0"
RECEIPT = GAME / ".komp/installation.json"
EPOCH_TICKS = 621355968000000000  # .NET DateTime ticks at 1970-01-01 UTC


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_atomic(path, data):
    tmp = path.with_name(path.name + ".komp-tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def catalogue():
    return json.loads((PACK / "catalog.json").read_bytes())


def payload(digest):
    """A body the catalogue already references, checked against its name."""
    body = (PACK / "payload" / digest).read_bytes()
    if sha(body) != digest:
        raise SystemExit("payload does not match its name " + digest)
    return body


def swap(path, bodies, label):
    """Install bodies["ru"] at `path` and point full-ru and full-en at bodies["ru"] and bodies["en"]."""
    cat_bytes = (PACK / "catalog.json").read_bytes()
    cat = json.loads(cat_bytes)
    rec = json.loads(RECEIPT.read_bytes())
    installed = GAME / path
    keys = {lang: "full-%s/%s" % (lang, path) for lang in ("ru", "en")}
    # Validate the current state before any write.
    if (rec["profile"], rec["language"]) != ("full", "ru") or rec["recipeId"].lower() != sha(cat_bytes):
        raise SystemExit("receipt does not belong to this catalog")
    entry, = [f for f in rec["files"] if f["path"] == path]
    if not (sha(installed.read_bytes()) == entry["sha256"].lower() == cat["artifacts"][keys["ru"]]["sha256"].lower()):
        raise SystemExit(label + ": installed file differs from receipt or catalog")
    want = {lang: sha(bodies[lang]) for lang in keys}
    if all(cat["artifacts"][keys[lang]]["sha256"].lower() == want[lang] for lang in keys):
        print(label, "already in place", want["ru"])
        return True
    for lang, key in keys.items():
        target = PACK / "payload" / want[lang]
        if not target.exists():
            write_atomic(target, bodies[lang])
        if sha(target.read_bytes()) != want[lang]:
            raise SystemExit("payload write failed " + lang)
        cat["artifacts"][key].update(sha256=want[lang], size=len(bodies[lang]), source="payload/" + want[lang])
    new_cat = json.dumps(cat, indent=1, ensure_ascii=False).replace("\n", "\r\n").encode("utf-8")
    write_atomic(PACK / "catalog.json", new_cat)
    write_atomic(installed, bodies["ru"])
    st = installed.stat()
    entry.update(sha256=want["ru"], bytes=st.st_size, writeTime=EPOCH_TICKS + st.st_mtime_ns // 100)
    rec["recipeId"] = sha(new_cat)
    write_atomic(RECEIPT, json.dumps(rec, separators=(",", ":"), ensure_ascii=False).encode("utf-8"))
    # Read everything back.
    check_bytes = (PACK / "catalog.json").read_bytes()
    check_cat = json.loads(check_bytes)
    check_rec = json.loads(RECEIPT.read_bytes())
    ok = (sha(check_bytes) == check_rec["recipeId"] and sha(installed.read_bytes()) == want["ru"]
          and all(check_cat["artifacts"][keys[lang]]["sha256"] == want[lang] for lang in keys))
    print(label, want["ru"], "recipe", check_rec["recipeId"][:12], "consistent", ok)
    return ok
