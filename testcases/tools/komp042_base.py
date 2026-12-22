"""Compare the public base release with the local folder a cumulative pack refers to: komp042_base.py <local folder> [tag]

Name, size, SHA-256 digest and upload state of every asset, all pages of the API. Exit 1 on a missing or different one. Other files of the release, the launcher and the guide, are only listed. [TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp042_game_en.md, v0.4.0 equal, v0.4.1 against the same folder refused]
Run it before staging a patch and again right before its publication. Reads only.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

REPO = "MikalaiKryvusha/krinik-oblivion-mod-pack"


def public(tag):
    release = json.loads(subprocess.check_output(["gh", "api", f"repos/{REPO}/releases/tags/{tag}"]))
    if release["draft"] or release["prerelease"]:
        raise SystemExit("not a public release")
    pages = subprocess.check_output(["gh", "api", "--paginate", f"repos/{REPO}/releases/{release['id']}/assets?per_page=100", "--jq", ".[]"])
    rows = [json.loads(line) for line in pages.decode("utf-8").splitlines() if line.strip()]
    return {a["name"]: (a["size"], a["digest"], a["state"]) for a in rows}


def local(folder):
    result = {}
    for p in folder.iterdir():
        with p.open("rb") as stream:
            result[p.name] = (p.stat().st_size, "sha256:" + hashlib.file_digest(stream, "sha256").hexdigest(), "uploaded")
    return result


if __name__ == "__main__":
    folder, tag = Path(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else "v0.4.0"
    there, here = public(tag), local(folder)
    manifest = json.loads((folder / "manifest.json").read_bytes())
    named = {g["asset"] for g in manifest["groups"]} | {"manifest.json"}
    for f in manifest["files"]:
        named |= {p["asset"] for p in f.get("parts", [f] if "asset" in f else [])}
    wrong = {n: (there.get(n), here[n]) for n in sorted(here) if there.get(n) != here[n]}
    print(tag, "public", len(there), "local", len(here), "named by the manifest", len(named), "bytes", sum(v[0] for v in here.values()))
    if wrong or named != set(here):
        print("DIFFERENT", json.dumps(wrong, indent=1), sorted(named ^ set(here)))
        raise SystemExit(1)
    print("EQUAL: every pack asset by name, size, digest and state. Also in the release:", sorted(set(there) - set(here)))
