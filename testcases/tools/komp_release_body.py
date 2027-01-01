"""The text of a release page out of the notes: komp_release_body.py NOTES.md COMMIT OUT.md

In the file of the notes a picture has the short way media/…, on the page of a release GitHub does not know it. Every such way gets the address of
the file in one commit that is public already, as the pages since 0.4.4 have it. Then every picture is asked once. Writes OUT alone, publishes nothing.
Exit 1 when a picture does not answer. Work: one question for each different picture, 8 at a time.
[TESTED: 2027-01-01 · notes of 0.6.0 at d62c5e8 · KUMM testcases/reports/2027-01-01_coord60.md]
"""
from concurrent.futures import ThreadPoolExecutor
import re
import sys
import urllib.request

REPOSITORY = "https://raw.githubusercontent.com/MikalaiKryvusha/krinik-oblivion-mod-pack/"


def body(text, commit):
    """Markdown pictures and HTML ones. A comment of the notes may name a picture that is not taken yet, it stays as it is."""
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("the whole digest of a public commit")
    base = REPOSITORY + commit + "/docs/releases/media/"
    parts = re.split(r"(<!--.*?-->)", text, flags=re.S)
    return "".join(p if p.startswith("<!--") else re.sub(r'(\]\(|src=")media/', lambda m: m[1] + base, p) for p in parts)


def ask(link):
    try:
        request = urllib.request.Request(link, method="HEAD", headers={"User-Agent": "curl/8"})
        with urllib.request.urlopen(request, timeout=30) as reply:
            return link, reply.status
    except Exception as why:
        return link, getattr(why, "code", type(why).__name__)


if __name__ == "__main__":
    notes, commit, out = sys.argv[1:]
    text = body(open(notes, encoding="utf8").read(), commit)
    shown = "".join(p for p in re.split(r"(<!--.*?-->)", text, flags=re.S) if not p.startswith("<!--"))
    if re.search(r'(\]\(|src=")(?!https://|#)', shown):
        raise SystemExit("a way without an address is left")
    links = sorted(set(re.findall(re.escape(REPOSITORY) + r'[^)"\s]+', shown)))
    with ThreadPoolExecutor(8) as pool:
        bad = [row for row in pool.map(ask, links) if row[1] != 200]
    with open(out, "w", encoding="utf8", newline="\n") as file:
        file.write(text)
    print(len(links), "pictures asked,", len(bad), "without an answer", *bad[:5], sep="\n  ")
    print(len(text), "letters, GitHub takes 125000")
    sys.exit(bool(bad))
