"""Put the first screen (researches/oblivion/mod_audit/ask_first_screen.html, the source) into the page of mods, between its two marks.

  python -B -X utf8 testcases/tools/komp_mod_audit_ask.py            writes the page
  python -B -X utf8 testcases/tools/komp_mod_audit_ask.py --check    1 when the page holds another first screen than the source
"""
from pathlib import Path
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE, PAGE = ROOT / 'researches/oblivion/mod_audit/ask_first_screen.html', ROOT / 'reports/komp_mod_audit_ru.html'
BEGIN, END = '<!-- ask:begin', '<!-- ask:end -->'


def main(check):
    part, page = (f.read_bytes().decode('utf8').replace('\r\n', '\n') for f in (SOURCE, PAGE))
    for text in (part, page):
        if text.count(BEGIN) != 1 or text.count(END) != 1:
            raise SystemExit('One mark of the first screen is missing or stands twice')
    now = page[page.index(BEGIN):page.index(END)]
    new = part[part.index(BEGIN):part.index(END)]
    merged=page.replace(now,new)
    merged=re.sub(r'<meta name="audit-version" content="[a-f0-9]+">\n?', '', merged)
    revision=hashlib.sha256(merged.encode('utf8')+PAGE.with_name('komp_mod_audit.json').read_bytes()).hexdigest()[:20]
    merged=merged.replace('<title>',f'<meta name="audit-version" content="{revision}">\n<title>',1)
    if page == merged:
        print('the page holds the first screen of the source')
        return 0
    if check:
        print('ANOTHER first screen in the page than in the source')
        return 1
    tmp = PAGE.with_suffix('.html.tmp')
    tmp.write_text(merged, encoding='utf8', newline='\n')
    tmp.replace(PAGE)
    print('written')
    return 0


if __name__ == '__main__':
    sys.exit(main('--check' in sys.argv[1:]))
