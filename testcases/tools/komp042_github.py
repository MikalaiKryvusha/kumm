"""Compare the GitHub release of a cumulative pack with the staged folder: komp042_github.py <stage folder> <release id | public> [tag]

<stage folder> is the output of komp042_stage.py: patch holds exactly the files of the release, patch.notes.md its text.
With an id the draft is read with the owner's login. With "public" the release is read without a login, and the
manifest and every file up to 1 MB are downloaded and compared byte for byte.
Nothing is changed on GitHub. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_final.md]
"""
import hashlib
import json
from pathlib import Path
import runpy
import subprocess as sp
import sys

HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE / "komp041_github.py"))
require, compare, read_public, API = (OLD[n] for n in ("require", "compare", "read_public", "API"))


def main(stage, target, tag="v0.4.2"):
    stage = Path(stage)
    files = {p.name: p for p in (stage / "patch").iterdir()}
    expected = {}
    for name, path in files.items():
        with path.open("rb") as stream:
            expected[name] = (path.stat().st_size, "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest())
    notes = (stage / "patch.notes.md").read_text("utf-8")
    if target == "public":
        release = json.loads(read_public(f"https://api.github.com/{API}/tags/{tag}"))
        require(not release["draft"] and not release["prerelease"], "not public")
        latest = json.loads(read_public(f"https://api.github.com/{API}/latest"))
        require(latest["id"] == release["id"], "not the latest release: " + latest["tag_name"])
    else:
        release = json.loads(sp.check_output(["gh", "api", f"{API}/{target}"]))
    require(release["tag_name"] == tag, "wrong tag " + release["tag_name"])
    compare(release["assets"], expected, "draft" if release["draft"] else "public")
    body = release["body"].replace("\r\n", "\n").strip()
    require(body == notes.replace("\r\n", "\n").strip(), "the release text differs from the staged text")
    runpy.run_path(str(HERE / "komp_release_style.py"))["check"](body, tag)
    if target == "public":
        small = [a for a in release["assets"] if a["size"] <= 1 << 20]
        for asset in small:
            require(read_public(asset["browser_download_url"]) == files[asset["name"]].read_bytes(), "downloaded " + asset["name"])
        print("downloaded without a login and equal:", len(small), "files")
    print("PASS", tag, release["html_url"])


if __name__ == "__main__":
    main(*sys.argv[1:])
