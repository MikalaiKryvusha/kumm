"""One markdown document as a page on the phone of the owner, checked over HTTPS, the address is the last line.

  python -B -X utf8 tools/phone_doc.py <document.md> <page name> <title> [<start of the heading in force>]

Trigger: by hand, before a link to a document is given to Nikolai. A path to a file opens nothing on his phone, house rule 57.
Work: one page written, one request over HTTPS. The server of port 50991 (tools/private_pages.mjs) reads the folder on every request, so nothing is restarted.
A picture of the document that lies beside it is copied next to the page, webp or mp4 alone, that is what the server gives out. One that is missing is a refusal.
With the fourth argument that section stands first and open, everything else lies folded under it.
The page is a copy of the hour it was made: run the tool again after the document has changed.
[TESTED: 2026-12-27 · the storyboard of the film over HTTPS at 390 px · testcases/reports/2026-12-27_coordinator_shift.md]
"""
import html
import json
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
import time
import urllib.request

import markdown

PHONE = Path("F:/ai_sandbox/KUMM_TEMP/film4/master/phone")
DOOR = 50991
STYLE = """body{margin:0;overflow-wrap:anywhere;background:#14120f;color:#efe6d3;font:17px/1.55 Georgia,serif}main{max-width:820px;margin:0 auto;padding:20px 16px 56px}
h1{font-size:27px;margin:0 0 6px}h2{font-size:21px;margin:32px 0 8px}h3{font-size:18px;margin:24px 0 6px}p,li{margin:10px 0}a{color:#e0b464}
.wide{overflow-x:auto}table{border-collapse:collapse;font-size:15px}td,th{border:1px solid #4a4234;padding:6px 8px;vertical-align:top;text-align:left}
code{font-size:14px;color:#d8c69a;overflow-wrap:anywhere}pre{overflow-x:auto}details{margin-top:40px;border-top:1px solid #4a4234;padding-top:14px}summary{cursor:pointer;color:#e0b464}img{max-width:100%;height:auto;border-radius:6px}.when{color:#a99c80;font-size:15px}"""


def page(text, force):
    """The body of the page. A heading that is not there, or stands there twice, is a refusal: a wrong section first would be a wrong answer to him."""
    old = ""
    if force:
        found = [m.start() for m in re.finditer(r"^#+ ", text, re.M) if text[m.end():].startswith(force)]
        assert len(found) == 1, f"the heading «{force}» stands {len(found)} times"
        level = text.index(" ", found[0]) - found[0]
        after = re.compile(rf"^#{{1,{level}}} ", re.M).search(text, text.index("\n", found[0]))
        end = after.start() if after else len(text)
        text, old = text[found[0]:end], text[:found[0]] + text[end:]

    def render(part):
        out = markdown.markdown(part, extensions=["tables", "fenced_code", "sane_lists"])
        return out.replace("<table>", '<div class="wide"><table>').replace("</table>", "</table></div>")

    body = render(text)
    if old.strip():
        body += f"<details><summary>Остальная часть документа</summary>{render(old)}</details>"
    return body


def pictures(body, folder, name):
    """Local pictures go beside the page, those of the web stay where they are."""
    def carry(found):
        where = found[2]
        if where.startswith(("https://", "data:")):
            return found[0]
        source = (folder / where).resolve()
        assert source.is_file() and source.suffix in (".webp", ".mp4"), f"no such picture for the phone: {where}"
        target = f"{name}_{source.name}"
        shutil.copyfile(source, PHONE / target)
        return f"{found[1]}{target}{found[3]}"
    return re.sub(r'(<(?:img|video|source)[^>]*?src=")([^"]+)(")', carry, body)


def main():
    source, name, title, *force = sys.argv[1:]
    assert re.fullmatch(r"[a-z0-9_]+", name), name
    source = Path(source)
    when = time.strftime("%d.%m.%Y, %H:%M", time.localtime(source.stat().st_mtime))
    body = page(source.read_text("utf-8-sig"), force[0] if force else "")
    body = body.removeprefix(f"<h1>{html.escape(title)}</h1>")  # a document that opens with the same title would say it twice
    body = pictures(body, source.parent, name)
    out = PHONE / f"{name}.html"
    text = (f'<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title>'
            f'<style>{STYLE}</style><main><h1>{html.escape(title)}</h1><p class="when">Документ от {when}</p>{body}</main></html>')
    out.write_text(text, "utf-8", newline="\n")
    host = json.loads(sp.run(["tailscale", "status", "--json"], capture_output=True, encoding="utf8", check=True).stdout)["Self"]["DNSName"].rstrip(".")
    address = f"https://{host}:{DOOR}/{name}.html"
    with urllib.request.urlopen(address, timeout=20) as answer:
        got = answer.read()
        assert answer.status == 200 and got == text.encode("utf8"), "the phone gets something else than was written"
    print(len(got), "bytes, the same over HTTPS")
    print(address)


if __name__ == "__main__":
    main()
