"""The GitHub release of the launcher: komp_launcher_publish.py <version> check | draft | publish [--tree <launcher branch>]

check    offline: the EXE of the tree, its digest on both pages, on the joined page and in the Defender report, the version inside the EXE,
         no pending mark anywhere. Everything else starts with it.
draft    makes the draft launcher-v<version> with the joined page and the EXE, or brings an existing draft to that state. Only the owners of
         the repository see a draft, it needs no tag.
publish  only on the owner's word. Needs the tag on GitHub, compares the digest GitHub has computed, makes the draft public. The pack stays
         «Latest», a launcher release never takes that mark. Then loads the public EXE without a login and compares it. [NOT-TESTED]
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess as sp
import urllib.request

REPO = "MikalaiKryvusha/krinik-oblivion-mod-pack"


def gh(*args):
    done = sp.run(["gh", *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise SystemExit(f"gh {' '.join(map(str, args))[:120]}: {done.stderr.strip()[:300]}")
    return done.stdout


def find(tag):
    found = [r for r in json.loads(gh("api", f"repos/{REPO}/releases?per_page=100")) if r["tag_name"] == tag]
    assert len(found) < 2, "two releases of one tag"
    return found[0] if found else None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("version")
    p.add_argument("action", choices=("check", "draft", "publish"))
    p.add_argument("--tree", type=Path, default=Path(__file__).resolve().parents[2] / ".work/launcher052")
    a = p.parse_args()
    tag, pages = "launcher-v" + a.version, a.tree / "docs/releases"
    exe = a.tree / f"KrinikOblivionLauncher/bin/KrinikOblivionLauncher_{a.version}.exe"
    sha = hashlib.sha256(exe.read_bytes()).hexdigest()
    joined = pages / f"launcher-{a.version}.md"
    for page, times in ((joined, 2), (pages / f"launcher-{a.version}.ru.md", 1), (pages / f"launcher-{a.version}.en.md", 1)):
        if page != joined and not page.exists():        # both languages stand in one file since 23 December 2026, 19:45
            continue
        text = page.read_text("utf8")
        assert text.count(sha) == times and "PENDING" not in text, f"{page.name} names another digest"
    report = (pages / f"{exe.stem}_Defender.txt").read_text("utf-8-sig")
    assert sha in report and "found no threats" in report and str(exe.stat().st_size) in report, "the Defender report is of another file"
    inside = sp.run(["powershell.exe", "-NoProfile", "-Command", f"(Get-Item -LiteralPath '{exe}').VersionInfo.ProductVersion"],
                    capture_output=True, text=True, check=True).stdout.strip()
    assert inside.startswith(a.version), "the version inside is " + inside
    print("check ok", exe.name, exe.stat().st_size, sha[:12])
    if a.action == "check":
        return
    release = find(tag)
    if a.action == "draft":
        assert not release or release["draft"], "this release is public"
        title = "Krinik Oblivion Mod Pack Launcher " + a.version
        if release:
            gh("release", "edit", tag, "-R", REPO, "--title", title, "--notes-file", joined)
        else:
            gh("release", "create", tag, "-R", REPO, "--draft", "--target", "main", "--title", title, "--notes-file", joined)
        gh("release", "upload", tag, "-R", REPO, "--clobber", exe)
        release = find(tag)
    assert release, "no draft"
    files = [(x["name"], x["size"], x["digest"]) for x in release["assets"]]
    assert files == [(exe.name, exe.stat().st_size, "sha256:" + sha)], files
    assert release["body"].replace("\r\n", "\n").strip() == joined.read_text("utf8").strip(), "another text"
    print("draft" if release["draft"] else "public", release["id"], "equal to the tree")
    if a.action == "publish":
        assert release["draft"], "public already"
        assert json.loads(gh("api", f"repos/{REPO}/git/ref/tags/{tag}"))["ref"].endswith(tag)
        gh("api", "-X", "PATCH", f"repos/{REPO}/releases/{release['id']}", "-F", "draft=false", "-f", "make_latest=false")
        link = f"https://github.com/{REPO}/releases/download/{tag}/{exe.name}"
        with urllib.request.urlopen(link, timeout=120) as answer:
            assert hashlib.sha256(answer.read()).hexdigest() == sha, "the public file has other bytes"
        print("public", link, "equal by digest")


if __name__ == "__main__":
    main()
