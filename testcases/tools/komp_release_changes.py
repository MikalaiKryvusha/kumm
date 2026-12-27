"""What has changed for a player between two packs: komp_release_changes.py <old pack folder> <new pack folder> <old tag> [<public tree>]

The rows of the English mod table in the README, added, gone and changed, then the files of the two catalogues for Full in English and Fixed Vanilla in Russian. Every line wants its sentence in the release
notes or a reason why a player needs none, house rule 42a. Read only, two seconds. The public tree is .work/ft_047/github without the fourth word."""
import json
import re
import subprocess as sp
import sys

OLD, NEW, TAG = sys.argv[1:4]
G = sys.argv[4] if sys.argv[4:] else ".work/ft_047/github"
old = sp.run(["git", "-C", G, "show", TAG + ":README.md"], capture_output=True, text=True, encoding="utf8").stdout
new = open(G + "/README.md", encoding="utf8").read()


def rows(text):
    english = text[:re.search("Что нового в 0", text).start()]
    out = {}
    for line in english.splitlines():
        cells = [x.strip() for x in line.strip().strip("|").split(" | ")]
        if not line.startswith("|") or len(cells) < 3 or set(cells[0]) <= set("-: "):
            continue
        numbered = cells[0].isdigit()
        name = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cells[1] if numbered else cells[0])
        name = re.sub(r"<br>.*|( ·| –).*$", "", name).strip()
        out[name] = cells[-1] if numbered else cells[1]
    return out


a, b = rows(old), rows(new)
print("ADDED")
for k in b:
    if k not in a:
        print("  +", k, "|", b[k][:330])
print("GONE")
for k in a:
    if k not in b:
        print("  -", k, "|", a[k][:160])
print("CHANGED")
for k in b:
    if k in a and a[k] != b[k]:
        print("  ~", k, "\n      was", a[k][:260], "\n      now", b[k][:560])


def items(file, profile):
    c = json.load(open(file, encoding="utf-8-sig"))
    row, = [x for x in c["profiles"] + c["voiceVariants"] if (x["id"], x["language"], x["voice"]) == profile]
    return {c["artifacts"][k]["path"].replace("OblivionRemastered/", "").replace("Binaries/Win64/", "W/").replace("Content/", "C/"): c["artifacts"][k]["sha256"] for k in row["artifacts"]}


for profile in (("full", "en", "original"), ("fixed", "ru", "SynthVoiceRu")):
    x, y = (items(f, profile) for f in (OLD + "/catalog.json", NEW + "/catalog.json"))
    print("FILES", profile)
    for word, names in (("added", y.keys() - x.keys()), ("gone", x.keys() - y.keys()), ("changed", [k for k in x.keys() & y.keys() if x[k] != y[k]])):
        print("  " + word + ":", ", ".join(sorted(names)))
