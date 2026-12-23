"""Check a KOMP pack header against the last two public pack releases. Read-only."""
from pathlib import Path
import argparse
import json
import re
import subprocess
from bs4 import BeautifulSoup

REPO = 'MikalaiKryvusha/krinik-oblivion-mod-pack'
URL = 'https://github.com/' + REPO


def require(ok, label):
    if not ok:
        raise ValueError(label)


def version(text):
    require(re.fullmatch(r'v\d+\.\d+\.\d+', text), 'Expected a pack tag vX.Y.Z')
    return tuple(map(int, text[1:].split('.')))


def read(tag):
    return json.loads(subprocess.check_output(
        ['gh', 'release', 'view', tag, '-R', REPO, '--json', 'body']))['body'].replace('\r', '')


def badges(doc):
    return [(img.get('alt'), img.get('src'), img.parent.get('href'))
            for img in doc.select('a[href] > img') if img.get('alt') in ('Русский', 'English')]


def check(body, tag):
    text = body.replace('\r', '')
    require(text.count('## Русский\n') == 1 and text.count('## English\n') == 1, 'Expected one RU and one EN section')
    header, rest = text.split('## Русский\n')
    require(header.endswith('---\n\n') and '\n---\n\n## English\n' in rest, 'Missing language divider')
    require(not re.search(r'\[(RU|EN)\]\(', text), 'Plain language links are not badges')
    doc = BeautifulSoup(header, 'html.parser')
    cover = doc.select_one('p[align=center] > a > img[width="960"]')
    require(cover and cover.parent.get('href') == URL and cover['src'].endswith('/art/storefront/komp-cover.webp'),
            'Missing linked cover')
    subtitle = doc.select_one('h3[align=center] > em')
    require(subtitle and subtitle.get_text().startswith('Krinik Oblivion Mod Pack '+tag[1:]+' · Oblivion Remastered '),
            'Wrong subtitle or release version')
    expected = [(label, 'https://img.shields.io/badge/'+label+'-'+color+'?style=for-the-badge',
                 f'{URL}/blob/main/docs/releases/{tag[1:]}.md#{label.lower()}' if one_file(tag) else f'{URL}/blob/main/docs/releases/{tag[1:]}.{lang}.md')
                for lang,label,color in [('ru','Русский','C0392B'),('en','English','2C7BE5')]]
    require(badges(doc) == expected, 'Check badge labels, style, order, colors and versioned destinations')
    bar = subtitle.parent.find_next_sibling('p')
    require(bar and bar.get('align') == 'center' and badges(bar) == expected and '\xa0' in bar.get_text(),
            'Missing centered language row or spacing')
    require(cover.find_next('h3') == subtitle.parent, 'Header order changed')


def one_file(tag):
    """Since pack 0.4.4 both languages stand in one file and the buttons lead to its headings. [OWNER] 23 December 2026 19:45 Minsk."""
    return tag[1:2].isdigit() and tuple(map(int, tag[1:].split('.'))) >= (0, 4, 4)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tag')
    parser.add_argument('notes', type=Path)
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    target = version(args.tag)
    releases = json.loads(subprocess.check_output(
        ['gh','release','list','-R',REPO,'--exclude-drafts','--exclude-pre-releases','--limit','100','--json','tagName']))
    older = sorted((r['tagName'] for r in releases if re.fullmatch(r'v\d+\.\d+\.\d+',r['tagName'])
                    and version(r['tagName']) < target),key=version, reverse=True)[:2]
    require(bool(older), 'No earlier pack reference')
    body = args.notes.read_text('utf8')
    check(body,args.tag)
    for tag in older:
        previous = read(tag)
        header = BeautifulSoup(previous.split('## Русский')[0], 'html.parser')
        current = BeautifulSoup(body.split('## Русский')[0], 'html.parser')
        require([row[:2] for row in badges(header)] == [row[:2] for row in badges(current)],
                'Language style differs from '+tag)
        print('Compared', URL+'/releases/tag/'+tag)
    if args.live:
        published = read(args.tag)
        check(published, args.tag)
        require(published.strip() == body.strip(), 'Published notes differ from the source')
    print('PASS',args.tag,'linked cover, version, badges, destinations, dividers')


if __name__ == '__main__':
    main()
