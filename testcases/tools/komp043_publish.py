"""The GitHub release of a pack in three steps: komp043_publish.py <version> sync <stage folder> | check <stage folder> | publish <stage folder>

sync     makes the draft when there is none and brings it to the state of <stage>/patch: missing files go up, a file with other bytes is
         replaced, a file that is no longer in the patch leaves the draft, the text becomes patch.notes.md. A broken upload goes on where it
         stopped, run it again. A draft needs no tag and only the owners of the repository see it.
check    compares names, sizes and SHA-256 of every file and the text with the stage. Exit 1 on any difference.
         Asks komp_notes_media.py too: every item of the notes has its picture or a written reason, and something moves in each language.
publish  only on the owner's word. Refuses unless check is clean and the tag v<version> is on GitHub, then makes it public and latest.
A pack made of pieces (cumulative.json, format 3) takes files from earlier releases: check and publish also ask pack/pieces.py whether each of them
lies there. The public tree is OblivionRemastered/github or KOMP_LAUNCHER_TREE.
A release that is public already is never touched. [NOT-TESTED]
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import time

REPO = "MikalaiKryvusha/krinik-oblivion-mod-pack"


def gh(*args):
    done = sp.run(["gh", *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise RuntimeError(f"gh {' '.join(map(str, args))[:120]}: {done.stderr.strip()[:300]}")
    return done.stdout


def release(tag):
    found = [r for r in json.loads(gh("api", f"repos/{REPO}/releases?per_page=100")) if r["tag_name"] == tag]
    assert len(found) < 2, "two releases of one tag"
    if not found:
        return None, {}
    pages = json.loads(gh("api", "--paginate", "--slurp", f"repos/{REPO}/releases/{found[0]['id']}/assets?per_page=100"))
    return found[0], {a["name"]: a for page in pages for a in page}


def digest(path):
    with path.open("rb") as stream:
        return "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest()


def same(path, asset):
    return asset["state"] == "uploaded" and asset["size"] == path.stat().st_size and asset["digest"] == digest(path)


def text(stage):
    return (stage / "patch.notes.md").read_text("utf8").replace("\r\n", "\n").strip()


def differences(stage, found, assets):
    files = {p.name: p for p in (stage / "patch").iterdir()}
    result = [f"missing {n}" for n in sorted(files.keys() - assets.keys())] + [f"too much {n}" for n in sorted(assets.keys() - files.keys())]
    result += [f"other bytes {n}" for n in sorted(files.keys() & assets.keys()) if not same(files[n], assets[n])]
    if found["body"].replace("\r\n", "\n").strip() != text(stage):
        result.append("another text")
    return result


def sources(stage):
    """Do the earlier releases still hold what this one takes from them? The launcher refuses the pack otherwise."""
    listed = stage / "patch/cumulative.json"
    if not listed.exists() or json.loads(listed.read_bytes())["format"] != 3:
        return True
    tree = Path(os.environ.get("KOMP_LAUNCHER_TREE") or Path(__file__).resolve().parents[3] / "OblivionRemastered/github")
    return sp.run([sys.executable, "-B", "-I", "-X", "utf8", tree / "pack/pieces.py", "check", stage / "patch"]).returncode == 0


def pictured(stage):
    """[OWNER] 24 December 2026 20:55 Minsk: he had to ask for pictures and films from release to release, so the publication asks for them by itself."""
    return sp.run([sys.executable, "-B", "-X", "utf8", Path(__file__).with_name("komp_notes_media.py"), stage / "patch.notes.md"]).returncode == 0


def main(version, action, stage):
    tag, stage = "v" + version, Path(stage)
    title = "Krinik Oblivion Mod Pack " + version
    found, assets = release(tag)
    if action == "sync":
        assert not found or found["draft"], "this release is public"
        if not found:
            gh("release", "create", tag, "-R", REPO, "--draft", "--target", "main", "--title", title, "--notes-file", stage / "patch.notes.md")
            found, assets = release(tag)
        # The large files first, they are the same in every candidate. manifest and cumulative.json last, they name all the others.
        files = sorted((stage / "patch").iterdir(), key=lambda p: (p.suffix == ".json", -p.stat().st_size))
        for name in assets.keys() - {p.name for p in files}:
            gh("api", "-X", "DELETE", assets[name]["url"].removeprefix("https://api.github.com/"))
            print("left", name)
        started, sent = time.time(), 0
        for n, path in enumerate(files, 1):
            if path.name in assets and same(path, assets[path.name]):
                continue
            for attempt in range(4):
                try:
                    gh("release", "upload", tag, "-R", REPO, "--clobber", path)
                    break
                except RuntimeError as error:
                    print("again", path.name, error, flush=True)
                    if attempt == 3:
                        raise
                    time.sleep(20)
            sent += path.stat().st_size
            print(f"{n}/{len(files)} {sent / 1e6:.0f} MB, {sent / 1e6 / (time.time() - started):.1f} MB/s", flush=True)
        gh("release", "edit", tag, "-R", REPO, "--title", title, "--notes-file", stage / "patch.notes.md")
        found, assets = release(tag)
    elif action not in ("check", "publish"):
        raise SystemExit(__doc__)
    assert found, "no release of this tag"
    wrong = differences(stage, found, assets)
    print("draft" if found["draft"] else "public", found["id"], len(assets), "files", sum(a["size"] for a in assets.values()), "bytes", wrong or "equal to the stage")
    if wrong or action != "sync" and not (pictured(stage) and sources(stage)):
        raise SystemExit(1)
    if action == "publish":
        assert found["draft"], "public already"
        assert json.loads(gh("api", f"repos/{REPO}/git/ref/tags/{tag}"))["ref"].endswith(tag)
        gh("api", "-X", "PATCH", f"repos/{REPO}/releases/{found['id']}", "-F", "draft=false", "-f", "make_latest=true")
        found, _ = release(tag)
        assert not found["draft"], "still a draft"
        print("public", found["html_url"], found["published_at"])


if __name__ == "__main__":
    main(*sys.argv[1:])
