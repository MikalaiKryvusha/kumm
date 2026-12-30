"""Audit the local release draft, its referenced blobs and historical graphics evidence."""
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile


sys.path.insert(0, str(Path("testcases/tools").resolve()))
from komp_notes_media import items
from komp_settings_backup import unpack


PUB = Path(".work/ft_060_d16/github")
PIN = "0b4e8f5aa087c6ef420b7f3d6b508cd15dca204d"
NOTES = "docs/releases/0.6.0.md"
LANG = {"Русский": "ru", "English": "en"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def scan(pub=PUB):
    listing = subprocess.check_output(["git", "-C", pub, "ls-tree", "-r", PIN, "--",
                                       NOTES, "docs/releases/media"], encoding="utf8")
    blobs = {line.split("\t")[1]: line.split()[2] for line in listing.splitlines()}

    def checked(path):
        data = (pub/path).read_bytes()
        if path == NOTES:
            data = data.replace(b"\r\n", b"\n")
        oid = sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        require(blobs.get(path) == oid, "different local file " + path)
        return data

    text = checked(NOTES).decode("utf8")
    entries = items(text)
    lines = text.splitlines()
    numbers = [i for i, line in enumerate(lines) if line.startswith("- **")]
    gaps, linked, moving = [], {}, set()
    for number, (language, title, pictures, reason) in zip(numbers, entries, strict=True):
        lang = LANG[language]
        for address in pictures:
            require(re.fullmatch(r"media/[0-9.]+/[\w.-]+\.webp", address), "nonlocal media")
            if address not in linked:
                raw = checked("docs/releases/"+address)
                require(raw[:4] == b"RIFF" and raw[8:12] == b"WEBP", "invalid WebP")
                linked[address] = raw[12:16] == b"VP8X" and bool(raw[20] & 2)
            if linked[address]:
                moving.add(lang)
        if not pictures and not reason:
            below = lines[number+1] if number+1 < len(lines) else ""
            slot = re.match(r"  <!-- media #(\d+) !\[([^\]]+)\]\(media/0.6.0/([\w.-]+)\)", below)
            point, subject, name = slot.groups() if slot else ("", "", "")
            gaps.append(dict(lang=lang, line=number+1, title=title, point=point,
                             subject=subject, destination=name))
    folder = pub/"docs/releases/media/0.6.0"
    unused = sorted(f.name for f in folder.glob("*.webp") if "media/0.6.0/"+f.name not in linked)
    return dict(ref=PIN, items=len(entries), linked=len(linked), unused=unused,
                moving=sorted(moving), missing=dict(Counter(g["lang"] for g in gaps)), gaps=gaps)


def tsv(gaps):
    fields = ("lang", "line", "title", "point", "subject", "destination")
    return "\t".join(fields)+"\n"+"".join(
        "\t".join(str(g[k]) for k in fields)+"\n" for g in gaps)


def history(root):
    """Only reconstruct the d20 baseline where all three snapshots are still retained."""
    work = Path(".work").resolve()
    if root.name != "d20ru47a":
        return None
    operator = work/"coord47"
    store = work/"owner_settings/OblivionRemastered"
    try:
        labels = json.loads((root/"labels_approved.json").read_bytes())
        pair = [operator/"pair20"/name for name in ("installation.json", "installation.copy.json")]
        require(all(sha256(f.read_bytes()).hexdigest() == labels["receipt"] for f in pair),
                "receipt mismatch")
        receipt = json.loads(pair[0].read_bytes())
        copies = [unpack(p) for p in (operator/"prefs19/current.zip", store/"previous.zip",
                                      store/"current.zip")]
        prior, retained, current = [meta for meta, _ in copies]
        require(prior["recipe"] == retained["recipe"] and current["recipe"] == receipt["recipeId"]
                and prior["created_ns"] < retained["created_ns"] < current["created_ns"] <
                (root/"game.txt").stat().st_mtime_ns, "unrelated or later snapshot")
        require(all(m["files"] == current["files"] and m["owned"] == current["owned"] and
                    data == copies[-1][1] for m, data in copies), "changed settings")
        log = (operator/"start20.log").read_text("utf8")
        require(log.count("verify verified two archives, files 51 absences 7") == 2 and
                "restored d20ru47a" in log and "901 hashes, recipe and both receipts verified" in log
                and "the settings stand as kept" in log, "incomplete recovery")
        changes = []
        for path in sorted(root.glob("op*.json")):
            arg = json.loads(path.read_bytes())["arg"]
            if re.search(r"SetConsoleVariable|ExecuteConsoleCommand|\bsg\.|r\.(?:Lumen|ScreenPercentage)\S*\s+[01]"
                         r"|SetScreenResolution|ApplySettings|SetOverallScalabilityLevel|SetFOV", str(arg), re.I):
                changes.append(path.stem)
        return dict(files=len(copies[-1][1]), absent=sum(v is None for v in current["files"].values()),
                    commands=changes, camera_restored="back ue4ss/Mods/KrinikOblivionCamera/camera_distance.txt" in log)
    except (OSError, KeyError, ValueError, zipfile.BadZipFile):
        return {"unverified": True}
