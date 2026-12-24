"""Every address of ours in a page of the public tree, asked without a login: komp_links.py <page.md> [<page.md> ...]

After a publication, and before it for what is public already. A picture on a branch that has no release yet answers 404 until the merge.
Exit 1 when one does not answer 200.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import sys
from urllib.parse import quote
import urllib.request

OURS = re.compile(r"https://(?:github\.com|raw\.githubusercontent\.com)/MikalaiKryvusha[^\s\")<>]*")


def ask(address):
    request = urllib.request.Request(quote(address, safe=":/%"), headers={"User-Agent": "link-check"}, method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            return answer.status, address
    except Exception as error:
        return getattr(error, "code", str(error)[:60]), address


text = "".join(Path(p).read_text("utf8") for p in sys.argv[1:])
with ThreadPoolExecutor(6) as pool:
    rows = list(pool.map(ask, sorted({x.split("#")[0] for x in OURS.findall(text)})))
bad = [r for r in rows if r[0] != 200]
print(len(rows), "addresses, bad:", bad)
raise SystemExit(bool(bad))
