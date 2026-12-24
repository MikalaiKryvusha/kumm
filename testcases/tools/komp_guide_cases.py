"""Regression cases for stale guide text. Pass a rendered PDF and its guide directory."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile

import pymupdf

from komp_guide_check import check


def corrupt(value):
    i = len(value) // 2
    return value[:i] + "INCORRECT" + value[i + 4:]


def cases(pdf, sources, target):
    for lang in ("ru", "en"):
        for kind in ("middle", "intro", "cell", "description", "unchanged"):
            doc, mods = (json.loads((sources / n).read_bytes()) for n in ("chapters.json", "mods.json"))
            chapters = doc[lang]["chapters"]
            sections = [s for c in chapters for s in c["sections"]]
            if kind == "middle":
                section = max(sections, key=lambda s: len(s.get("body", "")))
                section["body"] = corrupt(section["body"])
            elif kind == "intro":
                chapter = next(c for c in chapters if c.get("intro"))
                chapter["intro"] = corrupt(chapter["intro"])
            elif kind == "cell":
                next(s["rows"] for s in sections if s.get("rows"))[1][1] = "INCORRECT"
            elif kind == "description":
                mod = max(mods, key=lambda m: len(m[lang]))
                mod[lang] = corrupt(mod[lang])
            for name, data in [("chapters.json", doc), ("mods.json", mods)]:
                (target / name).write_text(json.dumps(data), "utf8")
            with contextlib.redirect_stdout(io.StringIO()):
                result, _ = check(pdf, target)
            bad = [name for name, value in result.items() if value is not True]
            assert not bad if kind == "unchanged" else len(bad) == 1 and bad[0].startswith(lang + ":"), (kind, bad)
            print("PASS", lang, kind, bad)


if __name__ == "__main__":
    with pymupdf.open(sys.argv[1]) as pdf, tempfile.TemporaryDirectory() as folder:
        cases(pdf, Path(sys.argv[2]), Path(folder))
