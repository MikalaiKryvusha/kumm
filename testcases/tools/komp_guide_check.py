"""Is the guide of a release whole? komp_guide_check.py <guide.pdf> <docs/guide folder> [--before <older.pdf>] [--pictures <folder>]

Reads the finished PDF, not the sources: the cover is one page and no text of it runs over the edge, both language parts are there, every
link inside leads to a page, every mod of mods.json stands in both parts, every paragraph of the chapters is the one of chapters.json, the
version too, the counts on the cover and in the text are the counts of the list. So a guide printed before the last change of its texts is red. --before names the pages whose text is new. --pictures writes those pages and the cover as WebP.
Trigger: by hand after docs/guide/render.cjs. Exit 1 when something is missing.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

import pymupdf


def flat(text):
    """Words without line breaks, soft hyphens and the hyphens of the layout."""
    return re.sub(r"\s+", "", text.replace("\u00ad", "").replace("-\n", "").replace("\u2010\n", "")).replace("-", "").replace("\u2010", "")


def check(pdf, sources):
    doc, mods = json.loads((sources / "chapters.json").read_text("utf-8")), json.loads((sources / "mods.json").read_text("utf-8"))
    pages = [p.get_text() for p in pdf]
    result = {}
    cover = pdf[0]
    result["the cover is one page"] = all(flat(f["title"]) in flat(pages[0]) and flat(re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", f["text"])) in flat(pages[0])
                                          for lang in ("ru", "en") for f in doc["cover"][lang]["features"])
    result["nothing on the cover runs over the edge"] = all(0 <= b[0] and b[2] <= cover.rect.width and 0 <= b[1] and b[3] <= cover.rect.height
                                                            for b in cover.get_text("blocks"))
    starts = [next((i for i, t in enumerate(pages) if i and flat(doc[lang]["subtitle"]) in flat(t)), None) for lang in ("ru", "en")]
    result["the second page opens the Russian part, the English one follows"] = starts[0] == 1 and bool(starts[1]) and starts[1] > 1
    if None in starts:
        return result, pages
    # Exclude running headers and footers so a page break cannot hide a change mid-paragraph.
    body = [p.get_text(clip=pymupdf.Rect(0, 35, p.rect.width, p.rect.height - 35)) for p in pdf]
    parts = {"ru": flat("".join(body[starts[0]:starts[1]])), "en": flat("".join(body[starts[1]:]))}
    for lang, text in parts.items():
        missing = [m["name"] for m in mods if flat(m["name"]) not in text]
        result[f"{lang}: all {len(mods)} mods of the list"] = not missing or missing
        gone = [m["name"] for m in mods if flat(re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", m[lang])) not in text]
        result[f"{lang}: their descriptions"] = not gone or gone
        absent = [c["title"] for c in doc[lang]["chapters"] if flat(c["title"]) not in text]
        result[f"{lang}: {len(doc[lang]['chapters'])} chapters"] = not absent or absent
        fields = [doc[lang]["catalog"]["intro"]]
        for chapter in doc[lang]["chapters"]:
            fields.append(chapter.get("intro"))
            for section in chapter["sections"]:
                fields.extend(section.get(name) for name in ("title", "body", "after", "caption"))
                fields.extend(section.get("steps") or [])
                fields.extend(section.get("items") or [])
                fields.extend(cell for row in section.get("rows", []) for cell in row)
        words = [flat(re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line)) for field in fields if field for line in field.splitlines() if line.strip()]
        other = [w[:60] for w in words if w not in text]
        result[f"{lang}: {len(words)} chapter and catalogue text fragments"] = bool(words) and (not other or other)
    bad = [(i + 1, link.get("uri") or link.get("page")) for i, p in enumerate(pdf) for link in p.get_links()
           if link["kind"] == pymupdf.LINK_GOTO and not 0 <= link["page"] < len(pdf) or link["kind"] == pymupdf.LINK_URI and not link["uri"].startswith(("https://", "mailto:", "http://"))]
    result["every link has a target"] = not bad or bad
    result["the version of chapters.json"] = doc["version"] in pages[0] and doc["version"] in pages[2]
    ours = sum(m["author"] == "Krinik" for m in mods)
    # Until 24 December 2026 this looked for 100 to 129 alone, found nothing in a guide of 156 mods and called that good. Nothing found is a failure.
    said = {int(n) for n in re.findall(r"\b(\d+)\b(?=\s*(?:мод|mods))", "\n".join(pages))}
    result[f"the number of mods is {len(mods)} wherever it stands"] = said == {len(mods)} or said or "it stands nowhere"
    print("mods", len(mods), "ours", ours, "with bundled", ours + len(doc["krinikComponents"]), "· cover", [(h["number"], h["ru"]) for h in doc["cover"]["highlights"]])
    return result, pages


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("guide", type=Path)
    p.add_argument("sources", type=Path)
    p.add_argument("--before", type=Path)
    p.add_argument("--pictures", type=Path)
    a = p.parse_args()
    pdf = pymupdf.open(a.guide)
    result, pages = check(pdf, a.sources)
    print(len(pages), "pages,", a.guide.stat().st_size, "bytes")
    changed = [0]
    if a.before:
        old = {flat(re.sub(r"\d+ / \d+", "", q.get_text())) for q in pymupdf.open(a.before)}
        changed = [i for i, t in enumerate(pages) if flat(re.sub(r"\d+ / \d+", "", t)) not in old]
        print("pages with new text:", [i + 1 for i in changed], "of", len(pages), "· before", len(old))
    if a.pictures:
        a.pictures.mkdir(parents=True, exist_ok=True)
        for i in sorted({0, *changed}):
            png = a.pictures / f"p{i + 1:02}.png"
            pdf[i].get_pixmap(dpi=110).save(png)
            subprocess.run(["magick", str(png), "-quality", "88", str(png.with_suffix(".webp"))], check=True)
            png.unlink()
    for name, ok in result.items():
        print("ok  " if ok is True else "FAIL", name, "" if ok is True else ok)
    return int(any(ok is not True for ok in result.values()))


if __name__ == "__main__":
    sys.exit(main())
