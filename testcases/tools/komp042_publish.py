"""Upload a staged cumulative pack as a draft and publish it: komp042_publish.py <stage folder> draft | publish <release id>

draft    needs the tag v0.4.2 on GitHub. Creates the draft with patch.notes.md, uploads every file of patch, prints its id.
publish  only after komp042_github.py has passed on that id and on the owner's word. Makes the release public and latest.
A second "draft" is refused while a release of that tag exists. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_final.md]
"""
import json
from pathlib import Path
import subprocess as sp
import sys

REPO, TAG, TITLE = "MikalaiKryvusha/krinik-oblivion-mod-pack", "v0.4.2", "Krinik Oblivion Mod Pack 0.4.2"


def gh(*args, **more):
    return sp.run(["gh", *map(str, args)], check=True, capture_output=True, text=True, encoding="utf-8", **more).stdout


def releases():
    return [r for r in json.loads(gh("api", f"repos/{REPO}/releases?per_page=100")) if r["tag_name"] == TAG]


def main(stage, action, *rest):
    stage = Path(stage)
    if action == "draft":
        assert not releases(), "a release of this tag exists"
        assert json.loads(gh("api", f"repos/{REPO}/git/ref/tags/{TAG}"))["ref"].endswith(TAG)
        files = sorted((stage / "patch").iterdir(), key=lambda p: p.name == "manifest.json")
        gh("release", "create", TAG, "-R", REPO, "--verify-tag", "--draft", "--title", TITLE, "--notes-file", stage / "patch.notes.md")
        gh("release", "upload", TAG, "-R", REPO, *files)
        found = releases()
        assert len(found) == 1 and found[0]["draft"], found
        print("draft", found[0]["id"], len(found[0]["assets"]), "files")
    elif action == "publish":
        gh("api", "-X", "PATCH", f"repos/{REPO}/releases/{rest[0]}", "-F", "draft=false", "-f", "make_latest=true")
        found = releases()
        assert len(found) == 1 and not found[0]["draft"], "still a draft"
        print("public", found[0]["html_url"], found[0]["published_at"])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(*sys.argv[1:])
