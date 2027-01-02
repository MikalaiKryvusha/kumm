"""Every relative link, picture and anchor of the pages of a release exists in a tree that is not pushed yet.

  komp_local_links.py TREE FILE...     TREE is a checkout of the public repository, FILE the pages in it. Exit 1 when one leads nowhere
  komp_local_links.py selftest

komp_page_links.py asks the addresses on GitHub and can do so behind the push alone. This one reads the tree, so the step that writes the README on the day of the
release is tried on a copy before. Addresses of our own main count as files of the tree, other addresses are left to the other tool. Comments are not read.
GAP: a heading gets the name GitHub gives it by its known rule, lower case, spaces to hyphens, signs dropped. Emoji in a heading were not tried.
[TESTED: 2027-01-02 · README, history, notes and plans of 0.6.0 as the step readme_release.py writes them · testcases/reports/2027-01-02_coord74.md#release-steps]
"""
import html
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import unquote

OURS = ("https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/blob/main/", "https://raw.githubusercontent.com/MikalaiKryvusha/krinik-oblivion-mod-pack/main/")


def anchors(page):
    text, found, seen = page.read_text("utf8"), set(), {}
    for line in text.splitlines():
        head = re.match(r"#+ +(.*)", line)
        if head:
            words = re.sub(r"<[^>]*>|[*`]|!?\[|\]\([^)]*\)", "", head.group(1)).strip().lower()
            name = "".join(c for c in words.replace(" ", "-") if c.isalnum() or c in "-_")
            n = seen.get(name, 0)
            seen[name] = n + 1
            found.add(f"{name}-{n}" if n else name)
    return found | set(re.findall(r"(?:id|name)=\"([^\"]+)\"", text))


def check(root, names):
    """(number of links read, [what leads nowhere])"""
    total, bad, known = 0, [], {}
    for name in names:
        page = root / name
        text = re.sub(r"<!--.*?-->", "", page.read_text("utf8"), flags=re.S)
        for link in re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r"(?:src|href)=\"([^\"]+)\"", text):
            link = html.unescape(link)
            for prefix in OURS:
                if link.startswith(prefix):
                    link = "/" + link[len(prefix):]
            if re.match(r"[a-z]+:", link):
                continue
            total += 1
            path, _, anchor = link.partition("#")
            path, anchor = unquote(path), unquote(anchor)
            target = page if not path else root / path[1:] if path.startswith("/") else page.parent / path
            if not target.exists():
                bad.append(f"{name}: no file {link}")
            elif anchor and target.suffix == ".md":
                if target not in known:
                    known[target] = anchors(target)
                if anchor not in known[target]:
                    bad.append(f"{name}: no heading {link}")
    return total, bad


def selftest():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "docs").mkdir()
        (root / "docs/b.md").write_text("# Что нового\n## Two words\n## Two words\n", "utf8")
        (root / "a.md").write_text("[x](docs/b.md#что-нового) [y](docs/b.md#two-words-1) <img src=\"docs/no.webp\"> [z](docs/b.md#three)\n<!-- [c](gone.md) -->\n"
                                   f"[m]({OURS[0]}docs/b.md) [w](https://example.org/x)", "utf8")
        total, bad = check(root, ["a.md"])
        assert total == 5 and bad == ["a.md: no heading docs/b.md#three", "a.md: no file docs/no.webp"], (total, bad)
    print("selftest: a missing picture and a missing heading are found, three good links and a comment are not")


if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]:
        selftest()
    else:
        number, wrong = check(Path(sys.argv[1]).resolve(), sys.argv[2:])
        print("\n".join(wrong))
        print(f"links {number}, {len(wrong)} lead nowhere")
        sys.exit(bool(wrong) or not number)
