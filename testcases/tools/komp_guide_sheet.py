"""The guide as contact sheets for the eye, and how full every page is.

komp_guide_sheet.py <guide.pdf> <folder> [<first page> <last page>]   the pages asked for come out larger, three in a row
Trigger: by hand after docs/guide/render.cjs, beside komp_guide_check.py. A page filled less than 80 percent is named: an empty half before a table or a picture, a last line alone.
"""
from pathlib import Path
import sys

from PIL import Image
import pymupdf

SHEET = 24     # pages on one picture


def filled(page):
    """Percent of the page above the footer that holds text or a picture."""
    foot = page.rect.height - 48
    ends = [b[3] for b in page.get_text("blocks") if b[3] < foot] + [r.y1 for im in page.get_images() for r in page.get_image_rects(im[0]) if r.y1 < foot]
    return round(100 * max(ends) / foot)


def main():
    doc, out = pymupdf.open(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    low = [(i + 1, filled(p)) for i, p in enumerate(doc) if filled(p) < 80]
    print(len(doc), "pages, filled less than 80 %:", low)
    weight = {im[0]: (len(doc.xref_stream_raw(im[0])) // 1024, f"{im[2]}x{im[3]}", im[8]) for p in doc for im in p.get_images()}
    print(Path(sys.argv[1]).stat().st_size // 1024, "KB, the heaviest pictures in KB, a photograph belongs in as DCTDecode:", sorted(weight.values(), reverse=True)[:4])
    close = len(sys.argv) > 3
    first, last = (int(sys.argv[3]) - 1, int(sys.argv[4])) if close else (0, len(doc))
    dpi, cols = (90, 3) if close else (60, 8)
    pictures = []
    for page in list(doc)[first:last]:
        shot = page.get_pixmap(dpi=dpi)
        pictures.append(Image.frombytes("RGB", (shot.width, shot.height), shot.samples))
    w, h = pictures[0].size
    for k in range(0, len(pictures), SHEET):
        part = pictures[k:k + SHEET]
        sheet = Image.new("RGB", (w * min(cols, len(part)), h * -(-len(part) // cols)), "white")
        for j, picture in enumerate(part):
            sheet.paste(picture, ((j % cols) * w, (j // cols) * h))
        name = out / f"{'close' if close else 'guide'}_{k // SHEET}.webp"
        sheet.save(name, quality=88)
        print(name)


main()
