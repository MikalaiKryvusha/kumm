"""Every own link and badge of the named pages on public main answers 200: komp_page_links.py README.md docs/releases/launcher-0.5.5.md

Run it right after a publication. Read only, half a minute. Exit 1 on a link without an answer.
"""
import concurrent.futures as cf
import re
import sys
import urllib.parse
import urllib.request

RAW = "https://raw.githubusercontent.com/MikalaiKryvusha/krinik-oblivion-mod-pack/main/"
BLOB = "https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/blob/main/"


def get(url, size=None):
    request = urllib.request.Request(urllib.parse.quote(url, safe="%/:=&?~#+!$,;'@()*[]"), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        return answer.status, answer.read(size) if size else answer.read()


def test(url):
    try:
        return url, get(url, 2048)[0]
    except Exception as error:
        return url, str(error)


urls = {}
for name in sys.argv[1:] or ["README.md"]:
    # A comment of the notes may name a picture that was never taken, no reader meets that link.
    text = re.sub("<!--.*?-->", "", get(RAW + name)[1].decode("utf8"), flags=re.S)
    links = set(re.findall(r'(?:href|src)="([^"#]+)', text)) | set(re.findall(r"\]\(([^)#\s]+)", text))
    for link in links:
        urls.setdefault(urllib.parse.urljoin(BLOB + name, link), set()).add(name)
    print(name, len(links), "links ·", sorted(set(re.findall(r"KrinikOblivionLauncher_[\d.]+exe", text))),
          sorted(set(re.findall(r"Krinik_Oblivion_Mod_Pack_[\d.]+_guide", text))))
own = sorted(u for u in urls if "krinik-oblivion-mod-pack" in u or "shields.io" in u)
with cf.ThreadPoolExecutor(6) as pool:
    results = list(pool.map(test, own))
bad = [(u, s, sorted(urls[u])) for u, s in results if s != 200]
print(len(own), "own links checked, bad:", bad)
raise SystemExit(1 if bad else 0)
