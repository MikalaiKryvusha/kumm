"""Assemble the private, standalone Russian OOORF survey from the pinned research snapshot."""
import base64
import hashlib
import json
import math
from pathlib import Path
import re
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from PIL import Image

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[2] / ".work/coord30/ooo"
SITE = "https://devakm.github.io/devnull/OOO/OBR/"
ASSETS = [581, 560, 550, 627, 485, 505, 30, 497, 598]
G = ["Vilverin", "Fort Teleman", "Belda", "Sardavar Leed", "Sideways Cave", "Fingerbowl Cave",
     "Grave Ground Cave", "Broken Tooth Cave", "Deep Cover Cave", "Drowned Hopes Cave",
     "Gloom Way Cave", "Blood Clot Cave", "Rosulas", "Cehani", "Varastal", "Yeleri"]
T = ["Вильверин", "Форт Телеман", "Белда", "Сардавар Лид", "Боковая пещера", "Пещера Фингербоул",
     "Минотавры", "Огры", "Контрабандисты", "Контрабандисты", "Контрабандисты",
     "Контрабандисты", "Босмеры", "Босмеры", "Руины с привидениями", "Босмеры"]


def read(name):
    return (WORK / name).read_text(encoding="utf-8")


def danger(tag):
    # Read the published data as JSON. No third-party JavaScript is executed.
    text = read("spawn_" + tag + ".js")
    data = json.loads(text[text.index('{"lists"'):].rstrip("\n\r ;"))
    result = {}
    for name in G:
        matches = [r for r in data["dungeons"] if r["name"] == name and r["ws"] == "Tamriel"]
        if not matches:
            continue
        row, = matches
        points = row["pts"]
        count = sum(n for _, n in points)
        assert count > 0
        # Probability of at least one stronger creature, rolling each eligible point once.
        rates = []
        for threshold in range(3):
            series = []
            for level in range(40):
                terms = [(data["lists"][i]["p"][threshold][level], n) for i, n in points]
                assert all(0 <= p <= 1 and n > 0 for p, n in terms)
                value = 1 - math.prod((1-p)**n for p, n in terms)
                if value == 1 and all(p < 1 for p, n in terms):
                    value = math.nextafter(1., 0.)
                series.append(value)
            rates.append(series)
        result[name] = [count, rates]
    return result


def pack():
    mod, = json.loads(read("nexus.json"))["mods"]["nodes"]
    assert mod["modId"] == 5928 and mod["version"] == "beta1"
    new = BeautifulSoup(read("new-stuff.html"), "html.parser")
    pics = new.select("img[src]")
    data, urls, proofs = {}, {}, {}
    for idx in ASSETS:
        path, = list(WORK.glob(f"source{idx}.*"))
        raw = path.read_bytes()
        with Image.open(path) as im:
            assert im.format == "JPEG"
            im.verify()
        urls[idx] = urljoin(SITE, pics[idx]["src"])
        proofs[idx] = {"url": urls[idx], "sha256": hashlib.sha256(raw).hexdigest()}
        data[idx] = "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")
    # Keep one link per equipment family. The author groups some variants in one table.
    sets = []
    for h in new.select("h3[id]"):
        if h["id"] == "ArcticBear":
            break
        title = h.get_text(" ", strip=True).split(" (")[0].replace(" New in OOORF", "")
        sets.append([h["id"], title])
    assert len(sets) == len(set(k for k, v in sets)) == 42
    beta, vanilla = danger("beta"), danger("vanilla")
    assert len(beta) == 16 and len(vanilla) == 6
    assert round(beta["Deep Cover Cave"][1][1][14]*100, 1) == 49.7
    assert round(beta["Drowned Hopes Cave"][1][1][14]*100, 1) == 71.8
    assert beta["Grave Ground Cave"][1][1][14] == 0
    series = [[name, T[i], beta[name], vanilla.get(name)] for i, name in enumerate(G)]
    output = (HERE / "page.html").read_text("utf8")
    for marker, obj in (("PHOTOS", data), ("CREDITS", urls), ("DANGER", series), ("SETS", sets)):
        assert output.count("/*"+marker+"*/") == 1
        output = output.replace("/*"+marker+"*/", json.dumps(obj, ensure_ascii=False, separators=(",",":")).replace("<", "\\u003c"))
    for link in set(re.findall(r'(?:overview|index|new-stuff|install|dependencies|changelog|spawn-danger)\.html#[\w.-]+',output)):
        file, anchor = link.split("#")
        assert BeautifulSoup(read(file),"html.parser").find(id=anchor),link
    (WORK / "sources.json").write_text(json.dumps(proofs,indent=2),encoding="utf-8")
    (WORK / "ooo_5928.html").write_text(output,encoding="utf-8",newline="\n")
    print("OK",len(output),"characters",len(series),"locations",len(sets),"gear groups",len(proofs),"original pictures")


if __name__ == "__main__":
    pack()
