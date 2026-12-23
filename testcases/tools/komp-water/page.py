"""One local page that compares the water variants of rays.py: pictures in 4K, a curtain, frame rates. Plan 143.

    page.py <out folder> "<title>=<run folder>/<series label>[,<mode>:<run folder>/<label>]"... [--modes stock,land] [--note "<text>"]

Two or three variants.

A mode may come from another series than the rest, a picture of an earlier run keeps its own frame rate.
The page is the one of 16 December that Nikolai knows (releases/0.5.0/comparison/water/three.html), its style and script are
taken from there and only the data change. Pictures lie beside it as WebP. Frame rates are the mean of both passes.
"""
import argparse
import json
from pathlib import Path
import subprocess

SOURCE = Path(__file__).resolve().parents[4] / "OblivionRemastered/releases/0.5.0/comparison/water/three.html"
NAMES = {"stock": "Как сейчас, SSR", "night": "Лучи, как ночью", "base": "Лучи только для воды", "leaves": "Лучи: листва на месте, но бывают рывки",
         "far1300": "Лучи: чистая даль, часть деревьев без листвы", "land": "Вода лучами"}


def shot(run, label, mode, out):
    passes = [json.loads((run / f"{label}_{mode}{n}.json").read_text()) for n in (1, 2)]
    picture = next(p for p in (run / f"{label}_{mode}1.bmp", run / f"{label}_{mode}1.webp") if p.exists())
    name = f"{label}_{mode}.webp"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(picture), "-c:v", "libwebp", "-quality", "94", str(out / name)], check=True)
    mean = lambda key, i: sum(p[key][i] for p in passes) / 2  # noqa: E731
    return dict(frames=sum(p["frames"] for p in passes), duration=12.0, fps=2 / sum(1 / p["fps"] for p in passes), average=mean("MsBetweenPresents", 0),
                p99=mean("MsBetweenPresents", 2), src=name)


def swap(text, old, new, count=1):
    if text.count(old) != count:
        raise SystemExit(f"the page of December has changed: {text.count(old)} x {old[:60]}")
    return text.replace(old, new)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("places", nargs="+")
    parser.add_argument("--modes", default="stock,night,base")
    parser.add_argument("--note", default="")
    a = parser.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    modes = a.modes.split(",")
    if len(modes) not in (2, 3):
        raise SystemExit("the page shows two or three variants")
    data = dict(places=[], hours=["23 декабря"], scenes=[])
    for place in a.places:
        title, series = place.split("=", 1)
        series, *others = series.split(",")
        where = {m: Path(series) for m in modes} | {o.split(":", 1)[0]: Path(o.split(":", 1)[1]) for o in others}
        data["places"].append(title)
        data["scenes"].append(dict(shots=[shot(where[m].parent, where[m].name, m, a.out) for m in modes]))
    page = SOURCE.read_text("utf-8")
    begin, end = page.index("const data="), page.index(", $=s=>document.querySelector(s)")
    page = page[:begin] + "const data=" + json.dumps(data, ensure_ascii=False) + page[end:]
    names = json.dumps([NAMES[m] for m in modes], ensure_ascii=False)
    page = swap(page, "const names=['Штатный','Программный ×4','Аппаратный']", "const names=" + names)
    # One hour per place instead of three.
    page = swap(page, "place*3+hour", "place")
    page = swap(page, "scene(i*3+hour)", "scene(i)")
    page = swap(page, "scene(place*3+i)", "scene(place)")
    page = swap(page, "place=Math.floor(n/3);hour=n%3", "place=n;hour=0")
    page = swap(page, "data.places[Math.floor(i/3)]+' · '+data.hours[i%3]", "data.places[i]")
    page = swap(page, "<h1>Вода Сиродила</h1>", "<h1>Вода лучами</h1>")
    page = swap(page, "переключают три режима. ↑ ↓ меняют место и время.",
                f"переключают {'два' if len(modes) == 2 else 'три'} варианта. ↑ ↓ меняют место.")
    if len(modes) == 2:
        page = swap(page, "(i+3)%3", "(i+2)%2")
        page = swap(page, "(mode+1)%3", "(mode+1)%2")
        page = swap(page, "Math.floor(i/3)===key()&&i%3===mode", "Math.floor(i/2)===key()&&i%2===mode")
        page = swap(page, "repeat(3,minmax(0,1fr))", "repeat(2,minmax(0,1fr))", 2)
        page = swap(page, "<button class=\"variant\"><b></b><span></span></button>" * 3, "<button class=\"variant\"><b></b><span></span></button>" * 2)
    begin, end = page.index("<p>В каждой точке камера неподвижна."), page.index('<div id="results">')
    page = page[:begin] + f"<p>{a.note}</p>" + page[end:]
    target = a.out / "index.html"
    target.write_text(page, "utf-8")
    print(target)


if __name__ == "__main__":
    main()
