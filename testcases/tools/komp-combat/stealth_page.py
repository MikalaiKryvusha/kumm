"""Build the page about stealth for the owner: stealth_page.py <out folder> [<rat.json of more.py>]

stealth.html is the page, stealth.cjs the calculation it shares with its own check against the logs of the game.
The rows of rat.json become the marks «замер в игре». Writes <out folder>/index.html and nothing else.
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def main(out, measured=None):
    page = (HERE / "stealth.html").read_text("utf-8")
    code = (HERE / "stealth.cjs").read_text("utf-8").split('if (typeof module !== "undefined")')[0]
    rows = json.loads(Path(measured).read_text("utf-8")) if measured else []
    for mark, text in (("/*STEALTH*/", code), ("/*MEASURED*/[]", json.dumps(rows, ensure_ascii=False))):
        assert page.count(mark) == 1, mark
        page = page.replace(mark, text)
    target = Path(out)
    target.mkdir(parents=True, exist_ok=True)
    (target / "index.html").write_text(page, "utf-8")
    print(target / "index.html", len(page), "bytes,", len(rows), "marks")


if __name__ == "__main__":
    main(*sys.argv[1:])
