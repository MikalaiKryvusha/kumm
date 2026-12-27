"""Does every change a player can see have its picture in the notes of a release, and does something move there? Asked by komp043_publish.py before `check` and `publish`.

  komp_notes_media.py <notes.md>

An item of the notes is a line `- **...`. It wants a picture in it or under it, `  ![...](...)`, or the reason why there is none, a line `<!-- no picture: ... -->` right above it.
Each language wants at least one moving picture. A picture is moving when its WebP holds more than one frame, so each address is fetched once. Exit 1 on any gap.
[OWNER] 24 December 2026 20:53 to 20:54 Minsk, about 0.4.6 · «Медиа наснимали для документации?» · «Только три картинки??? И гифок даже не удосужились записать???» · «Где-то зафиксируйте»

@guard komp_notes_media
THREAT:         a release goes out with a new menu nobody can see in the notes, 0.4.6 stood so an hour before its publication
PROVED-AGAINST: the notes of 0.4.6 at ffaec3c, three pictures in Russian and none in English. The cases of test_komp_notes_media.py
GAP:            it counts pictures. Whether a picture shows what its item says is for the eye
ON-REAL-PATH:   NOT YET
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import sys
import urllib.parse
import urllib.request


def moving(address, home):
    """True when the picture has frames: a GIF, or a WebP whose head says so in its flags, the byte 20 of the extended form. A draft names its
    pictures beside itself, media/<version>/..., published notes name them by the address of a commit."""
    if "://" not in address:
        with open(home / urllib.parse.unquote(address), "rb") as file:
            head = file.read(32)
        return head[:3] == b"GIF" or head[12:16] == b"VP8X" and bool(head[20] & 2)
    request = urllib.request.Request(urllib.parse.quote(address, safe=":/%"), headers={"Range": "bytes=0-31"})
    with urllib.request.urlopen(request, timeout=30) as answer:
        head = answer.read(32)
    return head[:3] == b"GIF" or head[12:16] == b"VP8X" and bool(head[20] & 2)


def items(text):
    """[(language, first words, addresses, reason or '')]"""
    found, language, lines = [], "", text.replace("\r", "").split("\n")
    for n, line in enumerate(lines):
        if line.startswith("## "):
            language = line[3:].strip()
        if not line.startswith("- **"):
            continue
        reason = re.search(r"<!-- no picture: (.+?) -->", lines[n - 1])
        # The point is its line and the indented lines right under it. The line of the next point is not indented, so its picture is never counted here.
        own = [line]
        for under in lines[n + 1:]:
            if not under.startswith("  "):
                break
            own.append(under)
        seen = re.sub(r"(?s)<!--.*?-->", "", "\n".join(own))       # a slot in a comment waits for its picture
        found.append((language, line[4:].split("**")[0], re.findall(r"!\[[^\]]*\]\((\S+?)\)", seen), reason[1] if reason else ""))
    return found


def main(path):
    found = items(Path(path).read_text("utf8"))
    assert found, "no items in these notes"
    addresses = sorted({a for x in found for a in x[2]})
    with ThreadPoolExecutor(8) as pool:
        moves = dict(zip(addresses, pool.map(lambda a: moving(a, Path(path).parent), addresses)))
    gaps = 0
    for language, words, pictures, reason in found:
        gap = not pictures and not reason
        gaps += gap
        print("GAP   " if gap else "      ", language, "|", words[:70], "|", ", ".join(("moves " if moves[a] else "still ") + a.rsplit("/", 1)[-1] for a in pictures) or reason or "no picture and no reason")
    for language in dict.fromkeys(x[0] for x in found):
        if not any(moves[a] for x in found if x[0] == language for a in x[2]):
            gaps += 1
            print("GAP   ", language, "| nothing moves in these notes")
    print("gaps:", gaps, "of", len(found), "items")
    return 1 if gaps else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    sys.exit(main(sys.argv[1]))
