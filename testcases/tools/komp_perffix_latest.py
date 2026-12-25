"""Does every edition of a pack hold the latest OblivionPerfFix of LTSharpe? House rule 46h, bug 279.

komp_perffix_latest.py <pack folder with catalog.json> [--archive <OblivionPerfFix-X.zip>]

Asks GitHub for the latest release, takes its Steam archive OblivionPerfFix-<version>.zip into .work/perffix, holds it against the digest
GitHub names and compares its version.dll and OblivionPerfFix.ini with the files of all eight variants. --archive skips GitHub.
Exit 0: all variants hold these two files. Exit 1: names every variant that does not. Exit 2: the release could not be read, nothing judged.
Settings we change on purpose would show up here too, then the difference has to be named in the plan of the release.
REPAIRED names the one exception: while the newest release of the author is 2.0.2, the pack holds that version with our repair of bug 307, this file and no other.
His next release makes the check ask for his file again.

@guard komp_perffix_latest
THREAT:         an edition is released with an older Performance Fix than the author offers, as Fixed Vanilla from 0.4.1 to 0.4.3
PROVED-AGAINST: the published 0.4.3, red for its four Fixed variants, 23 December 2026
GAP:            a release of the author without the Steam archive under its usual name ends with exit 2, a person has to look
ON-REAL-PATH:   candidate 2 of 0.4.4, 23 December 2026
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import zipfile

REPO = "LTSharpe/OblivionRemasteredPerformanceFix"
WORK = Path(__file__).resolve().parents[2] / ".work/perffix"
FOLDER = "OblivionRemastered/Binaries/Win64/"
FILES = (FOLDER + "version.dll", FOLDER + "OblivionPerfFix.ini")  # the archive holds them under the same paths as the pack

# [OWNER] 25 December 2026 13:53 Minsk, bugs/307_komp_perffix_names_before_the_game.md · «нашу сборку мода пока что берем». Pull request 129 of the author holds the repair.
REPAIRED = {"2.0.2": "840cb9d9471e62cd26e1c6ee7c6bfb2655348a7bd79e4e9502a4341effb9d198"}


def latest():
    """(tag, archive) of the newest release, drafts and betas are left out by GitHub itself."""
    said = subprocess.run(["gh", "release", "view", "-R", REPO, "--json", "tagName,assets"], check=True, capture_output=True).stdout
    release = json.loads(said)
    name = f"OblivionPerfFix-{release['tagName'].removeprefix('v')}.zip"
    asset = next(a for a in release["assets"] if a["name"] == name)
    WORK.mkdir(parents=True, exist_ok=True)
    file = WORK / name
    if not file.is_file():
        subprocess.run(["gh", "release", "download", release["tagName"], "-R", REPO, "-p", name, "-D", str(WORK)], check=True)
    digest = "sha256:" + hashlib.sha256(file.read_bytes()).hexdigest()
    if digest != asset["digest"]:
        raise ValueError(f"{file} is not the archive of the release")
    return release["tagName"], file


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pack", type=Path)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    try:
        tag, archive = (args.archive.stem, args.archive) if args.archive else latest()
        with zipfile.ZipFile(archive) as z:
            wanted = {path: hashlib.sha256(z.read(path)).hexdigest() for path in FILES}
        repaired = REPAIRED.get(archive.stem.removeprefix("OblivionPerfFix-"))
        if repaired:
            wanted[FILES[0]] = repaired
            print("version.dll: 2.0.2 with our repair of bug 307 is asked for")
    except (subprocess.CalledProcessError, StopIteration, OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        print("NOT JUDGED, the release could not be read:", repr(error))
        return 2
    cat = json.loads((args.pack / "catalog.json").read_text("utf8"))
    red = 0
    for profile in cat["profiles"] + cat["voiceVariants"]:
        have = {cat["artifacts"][k]["path"]: cat["artifacts"][k]["sha256"] for k in profile["artifacts"]}
        wrong = [path.rsplit("/", 1)[1] for path, digest in wanted.items() if have.get(path) != digest]
        red += bool(wrong)
        print("RED " if wrong else "ok  ", "/".join((profile["id"], profile["language"], profile["voice"])), "other " + ", ".join(wrong) if wrong else "")
    print(f"pack {cat['release']} against {tag}:", f"{red} variants differ" if red else "all variants hold it")
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())
