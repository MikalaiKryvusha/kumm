"""Verify the bilingual KOMP history and make a browsable, network-free copy.

Run from KUMM with --repo pointing to a public worktree. Explicitly name an
unpublished set of notes with --pending 0.6.0. Omit it on publication day.
Default: verify sources, copy, read everything back. --check only reads.
Dependencies: Markdown, BeautifulSoup and Pillow. No GitHub commands.
"""
import argparse
from datetime import date
import json
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from bs4 import BeautifulSoup
import markdown
from markdown.extensions.toc import slugify_unicode
from PIL import Image

SITE = "https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack"
RAW = "https://raw.githubusercontent.com/MikalaiKryvusha/krinik-oblivion-mod-pack/main/"
GUIDES = "8ae64216a47c073cc03c7d0b51f4c0c2cace44a5"  # last public guide set before removal
NOTES = "docs/releases/"
VERSION = r"(?:launcher-)?\d+\.\d+\.\d+"
LANGUAGES = {"english": ("Version history", "Mod pack", "Launcher"),
             "русский": ("История версий", "Сборка", "Лаунчер")}
# Historical context stays in notes only. None of these was a public release.
ARCHIVE_ONLY = {"0.1.0", "0.2.0", "0.4.7", "launcher-0.2.0"}
DEFAULT = Path("F:/ai_sandbox/KUMM_TEMP/version_history")


def require(ok, why):
    if not ok:
        raise ValueError(why)


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args])


HISTORY = "docs/VERSION_HISTORY.md"
MONTHS = {
    "русский": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split(),
    "english": "January February March April May June July August September October November December".split(),
}


def read_date(value, language):
    parts = value.replace(",", "").split()
    require(len(parts) == 3, "bad date " + value)
    month, day, year = parts if language == "english" else (parts[1], parts[0], parts[2])
    stamp = date(int(year), MONTHS[language].index(month) + 1, int(day))
    expected = f"{month} {stamp.day}, {year}" if language == "english" else f"{stamp.day} {month} {year}"
    require(value == expected, "wrong date format " + value)
    return stamp


def histories(readme, source, versions, pending, guide):
    """Match the two chronologies, published notes, guide headings and preview."""
    for lang in ("ru", "en"):
        if pending:
            marker = f"<!-- release {pending} {lang}\n"
            require(source.count(marker) == 1, "missing pending entry " + lang)
            head, rest = source.split(marker)
            draft, end, tail = rest.partition("\n-->")
            require(end and draft.count("@RELEASE_DATE@") == 1, "missing date slot")
            source = head + draft.replace("@RELEASE_DATE@", "In development" if lang == "en" else "В работе") + tail
    require("@RELEASE_DATE@" not in source, "pending block without --pending")
    first = None
    for language, (title, pack, launcher) in LANGUAGES.items():
        lang = "en" if language == "english" else "ru"
        marker = "## " + title + "\n"
        require(readme.count(marker) == 1, title)
        brief = readme.split(marker)[1].split("\n## ", 1)[0].strip()
        require(f'href="#{title.lower().replace(" ", "-")}"' in readme, "missing navigation to " + title)
        require(brief.count(f"({HISTORY}#{language})") == 1 and len(brief.splitlines()) <= 3 and
                not re.search(r"!\[|<img|\|", brief, re.I), "check README history link " + title)
        heading = "## " + ("English" if lang == "en" else "Русский") + "\n"
        require(source.count(heading) == 1 and
                f'href="#{language}"><img src="media/language-{lang}.svg"' in source.split("\n## ", 1)[0],
                "missing language button or section " + language)
        sections = source.split(heading)[1].split("\n## ", 1)[0].split("\n### ")[1:]
        require(len(sections) == len(versions), "wrong history entry count " + language)
        chapter, = [c for c in guide[lang]["chapters"] if c["title"] == title]
        require(len(chapter["sections"]) == len(sections), "guide entry count")
        previous, order, launcher_pictures = date.max, {}, 0
        for slot, section in enumerate(sections):
            header, _, body = section.partition("\n")
            product, _, shown = header.partition(" · ")
            label, _, version = product.rpartition(" ")
            name = ("launcher-" if label == launcher else "") + version
            require(label in (pack, launcher) and name in versions and name not in order, "bad heading " + header)
            require(body.count(f"(releases/{name}.md#{language})") == 1, "wrong history link for " + name)
            require(1 <= len(re.findall(r"^- \S", body, re.M)) <= 3, "check bullets " + name)
            images = re.findall(r'<img src="media/history/([^"]+)" width="840" alt="[^"]+">', body)
            if label == launcher:
                launcher_pictures += len(images)
                require(all(s == f"launcher-{lang}.webp" for s in images), "wrong launcher preview")
            else:
                require(len(images) == 1 and images[0] in (f"pack-{name}.webp", f"pack-{name}-{lang}.webp"),
                        "missing or wrong history picture " + name)
            if name == pending:
                require(slot == 0 and shown in ("В работе", "In development"), "misplaced draft")
                day = previous
            else:
                day = read_date(shown, language)
                require(day <= previous, "wrong date order " + name)
            order[name] = previous = day
            printed = chapter["sections"][slot]
            require(set(printed) == {"title", "items"} and printed["title"] in
                    ([header, product] if name in (pending, "0.6.0") else [header]) and
                    (1 if label == launcher else 3) <= len(printed["items"]) <= 7 and
                    all(item.strip() and "![" not in item and "<img" not in item for item in printed["items"]),
                    "guide differs for " + name)
        require(1 <= launcher_pictures <= 2, "check launcher pictures")
        if first is not None:
            require(list(order.items()) == first, "history date or order differs across languages")
        first = list(order.items())
    return source


def render(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    html = markdown.markdown(text, extensions=["tables", "sane_lists", "toc"],
                             extension_configs={"toc": {"slugify": slugify_unicode}})
    soup = BeautifulSoup(html, "html.parser")
    require(not soup.select("script,iframe,style,link,object,embed,base,source,video,audio,[srcset],[poster]"),
            "unexpected embedded resource")
    require(not re.search(r"!\[[^\]]*\]\(", soup.get_text()), "unrendered image")
    return soup


def local(url, source):
    """Normalize repository URLs. Never fetch an address from the page."""
    address = urlsplit(url)
    path = unquote(address.path)
    if url.startswith(RAW):
        path = unquote(urlsplit(url[len(RAW):]).path)
    elif url.startswith(SITE + "/blob/main/"):
        path = unquote(urlsplit(url[len(SITE + "/blob/main/"):]).path)
    elif address.scheme or address.netloc:
        return None
    else:
        path = posixpath.join(posixpath.dirname(source), path) if path else source
    path = posixpath.normpath(path)
    require(not path.startswith(("/", "../")) and path != ".." and "\\" not in path and ":" not in path,
            "unsafe address " + url)
    return path


def verify_image(path):
    if path.suffix.lower() == ".svg":
        element = ElementTree.parse(path).getroot()
        require(element.tag.endswith("}svg") and all(
            e.tag.split("}")[-1] in {"svg", "g", "title", "text", "rect", "path"} and
            not any(k.startswith("on") or "href" in k or "url(" in v.lower() for k, v in e.attrib.items())
            for e in element.iter()), "unsupported badge " + str(path))
    else:
        with Image.open(path) as image:
            require(image.width > 0 and image.height > 0, path)
            image.verify()


STYLE = """
:root {color-scheme:dark; background:#141414; color:#f2e7d2; font:17px/1.6 system-ui,sans-serif}
body {max-width:970px; margin:auto; padding:0 clamp(12px,4vw,48px) 5rem}
nav {display:flex; gap:1.2em; flex-wrap:wrap; padding:1.2rem 0; border-bottom:1px solid #62543b}
a {color:#ffd58b; text-underline-offset:.2em}
a:hover {color:white}
h1,h2,h3 {font-family:Georgia,serif; font-weight:normal; color:#f9ddad; line-height:1.2; margin-top:1.7em}
h2 {font-size:2em}
img {max-width:100%; height:auto; border-radius:3px}
li,blockquote {margin-bottom:1em}
main {overflow-wrap:anywhere}
pre {white-space:pre-wrap}
table {border-collapse:collapse; width:100%; font-size:.94rem}
td,th {border-bottom:1px solid #453d31; padding:.7em .5em; text-align:left; vertical-align:top}
th {color:#cfb888; font-size:.9em}
tr:hover td {background:#24211d}
@media(max-width:600px){table{font-size:.85em;display:block;overflow-x:auto}td,th{padding:.5em .3em}ul,ol{padding-left:1.1em}}
"""


def page(name, html):
    title = name.replace("launcher-", "Launcher ") if name else "История версий · Version history"
    index = "../../index.html" if name else ""
    return f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' file:; style-src 'unsafe-inline'">
<title>Krinik Oblivion Mod Pack · {title}</title><style>{STYLE}</style></head>
<body><nav><strong>Krinik Oblivion Mod Pack</strong>
<a href="{index}#русский">История версий</a><a href="{index}#english">Version history</a></nav>
<main>{html}</main></body></html>""".encode()


def archive(root, out, pending=None, check=False, sources_only=False):
    root, out = root.resolve(), out.resolve()
    require(not out.is_relative_to(root) and not root.is_relative_to(out), "keep the archive separate")
    tracked = set(git(root, "ls-files", "-z").decode().split("\0"))
    tags = git(root, "tag", "--list").decode().splitlines()
    tags = {t.replace("v", "", 1) for t in tags if re.fullmatch(r"(?:launcher-)?v\d+\.\d+\.\d+", t)}
    files = sorted((root / NOTES).glob("*.md"))
    versions = {f.stem for f in files if re.fullmatch(VERSION, f.stem)}
    require(tags | ARCHIVE_ONLY <= versions, "missing notes " + str((tags | ARCHIVE_ONLY) - versions))
    if pending:
        require(pending in versions and pending not in tags | ARCHIVE_ONLY, "unexpected pending release")
    listed = versions - ARCHIVE_ONLY
    require(HISTORY in tracked, "track version history")
    sources = {path: (root / path).read_bytes() for path in ("README.md", HISTORY)}
    guide = json.loads((root / "docs/guide/chapters.json").read_bytes())
    index = histories((root / "README.md").read_text("utf8"), (root / HISTORY).read_text("utf8"), listed, pending, guide)
    pages = {HISTORY: render(index)}
    for f in files:
        name = f.relative_to(root).as_posix()
        require(name in tracked, "untracked note " + name)
        sources[name] = f.read_bytes()
        doc = render(sources[name].decode("utf-8-sig"))
        if f.stem in versions:
            for language in LANGUAGES:
                h = doc.find("h2", id=language)
                require(h is not None, f"{name} missing {language}")
                text = []
                for item in h.next_siblings:
                    if item.name == "h2":
                        break
                    if item.name:
                        text.append(item.get_text(strip=True))
                require(len(" ".join(text)) >= 30, f"{name} empty {language}")
        pages[name] = doc

    images, assets, guides = set(), set(), set()
    for source, doc in pages.items():
        relative = "." if source == HISTORY else posixpath.dirname(source)
        for img in doc.find_all("img"):
            address = img.get("src", "")
            path = local(address, source)
            require(address and path in tracked and (root / path).resolve().is_relative_to(root)
                    and (root / path).is_file(), f"{source} missing or external image {address}")
            if path not in images:
                verify_image(root / path)
                images.add(path)
            img["src"] = posixpath.relpath(path, relative)
        for a in doc.find_all("a", href=True):
            address = a["href"]
            anchor = unquote(urlsplit(address).fragment)
            path = local(address, source)
            if address.startswith(SITE + "/blob/" + GUIDES + "/docs/guide/") and address.endswith(".pdf"):
                path = "docs/guide/" + address.rsplit("/", 1)[-1]
                require(re.fullmatch(r"docs/guide/[\w.-]+\.pdf", path), address)
                guides.add(path)
            elif path is None:
                # Author credits and the active launcher's download stay on GitHub only.
                require(not re.search(r"\.(gif|webp|png|jpg|jpeg|svg|mp4)(?:\?|$)", address, re.I),
                        "external picture link " + address)
                if "/releases/download/" in address or "/releases/tag/" in address:
                    require(source in (NOTES + "0.6.0.md", NOTES + "launcher-0.6.0.md") and
                            address == SITE + "/releases/download/launcher-v0.6.0/KrinikOblivionLauncher_0.6.0.exe",
                            "obsolete asset " + address)
                a.unwrap()
                continue
            elif path == "README.md":
                path, anchor = "index.html", "english" if anchor == "english" else "русский"
            elif path in pages:
                require(not anchor or pages[path].find(id=anchor), f"{source} missing {address}")
                path = "index.html" if path == HISTORY else path[:-3] + ".html"
            else:
                require(path in tracked and path.startswith(("docs/", "art/")) and (root / path).is_file(),
                        f"{source} missing linked file {address}")
                assets.add(path)
            a["href"] = posixpath.relpath(path, relative) + ("#" + anchor if anchor else "")
    print(len(versions), "versions,", len(listed), "listed per language,", len(files), "documents,",
          len(images), "images,", len(guides), "archived guides")
    if sources_only:
        return
    count = 0

    def keep(relative, content):
        nonlocal count
        target = out / relative
        require(target.resolve().is_relative_to(out), "archive link outside destination")
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.is_file() or target.read_bytes() != content:
                tmp = target.with_name(target.name + ".part")
                with tmp.open("xb") as stream:
                    stream.write(content)
                tmp.replace(target)
        require(target.is_file() and target.read_bytes() == content, "bad archive " + relative)
        count += 1

    for path in sorted(assets | images):
        keep(path, (root / path).read_bytes())
    for path in sorted(guides):
        pdf = git(root, "show", GUIDES + ":" + path)
        require(pdf.startswith(b"%PDF-"), path)
        keep(path, pdf)
    for path, data in sources.items():
        keep(path, data)
    for path, doc in pages.items():
        if path != HISTORY:
            keep(path[:-3] + ".html", page(Path(path).stem, doc))
    keep("index.html", page("", pages[HISTORY]))
    print("verified", count, "files including", out / "index.html")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--repo", dest="root", type=Path, default=Path(".work/ft_060_d16/github"))
    cli.add_argument("--output", dest="out", type=Path, default=DEFAULT)
    cli.add_argument("--pending", help="exact unpublished note stem, e.g. 0.6.0")
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="verify the existing copy without writing")
    group.add_argument("--sources-only", action="store_true")
    archive(**vars(cli.parse_args()))
