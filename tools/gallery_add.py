"""The gallery of beautiful pictures of the game, for later: WebP, up to 4K, quality 90, ten gigabytes at most. House rule 37a.

  python -B -X utf8 tools/gallery_add.py <picture> <name> "<what is seen, in Russian>" ["<where and which build>"]
  python -B -X utf8 tools/gallery_add.py size

Trigger: by hand, when a still or a frame of a take is beautiful enough to be wanted next year. Work: one picture. The list is README.md in the gallery, one line for a picture.
A name that is there already and an eleventh gigabyte are refused, nothing is ever deleted here.
[TESTED: 2026-12-27 · six pictures of 4K, a name that is there is refused · the full gallery is not tried · claim-ok: a run of the tool itself, its list is the evidence]
"""
from datetime import datetime
from pathlib import Path
import re
import sys

from PIL import Image

HOME = Path("F:/ai_sandbox/KUMM_TEMP/gallery/OblivionRemastered")
MOST = 10 * 1024 ** 3
HEAD = """# Галерея Обливиона

[OWNER] 27 декабря 2026, 21:15 Минск · «Красивые кажды картинки в webp 4K, 90% качества ркзрешаю хранить в галлерее локальной красивого медиа по игре для будущего. До 10 Гб разрешаю под такую галерею.»

🔴 Не удалять. Картинки добавляет `tools/gallery_add.py` из KUMM, одна строка на картинку.

| Файл | Что видно | Место и сборка | Добавлено |
|---|---|---|---|
"""


def used():
    return sum(p.stat().st_size for p in HOME.rglob("*") if p.is_file())


def main(source, name="", words="", where=""):
    if source == "size":
        print(f"{used() / 1024 ** 2:.0f} MB of {MOST / 1024 ** 3:.0f} GB, {len(list(HOME.glob('*.webp')))} pictures")
        return
    assert re.fullmatch(r"[a-z0-9_]+", name) and words, "a name of small letters, digits and _, and the words"
    out = HOME / f"{name}.webp"
    assert not out.exists(), f"{name} is there already"
    HOME.mkdir(parents=True, exist_ok=True)
    picture = Image.open(source).convert("RGB")
    picture.thumbnail((3840, 3840))
    picture.save(out, quality=90, method=6)
    if used() > MOST:
        out.unlink()
        raise SystemExit("ten gigabytes are full, the picture is not kept")
    index = HOME / "README.md"
    text = index.read_text("utf8") if index.exists() else HEAD
    index.write_text(text + f"| [{name}]({name}.webp) | {words} | {where or '—'} | {datetime.now():%d.%m.%Y %H:%M} |\n", "utf8", newline="\n")
    print(f"{name} {picture.width}x{picture.height} {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    if not 2 <= len(sys.argv) <= 5:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
