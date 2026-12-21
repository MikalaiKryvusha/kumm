"""Check the exact 0.4.1 release before publication and again through the public launcher feed."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import runpy
import subprocess as sp

REPO = 'MikalaiKryvusha/krinik-oblivion-mod-pack'
TAG = 'v0.4.1'
K = Path(__file__).resolve().parents[2]
ROOT = K / '.work/komp041/_work'
RC = ROOT / 'rc041'
NOTES = K / '.work/komp041/github/docs/releases/0.4.1.md'
DELIVERY = ROOT / 'full05/delivery'
API = 'repos/' + REPO + '/releases'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def ledger():
    with (RC / 'assets.tsv').open(encoding='utf8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    result = {x['name']: (int(x['bytes']), 'sha256:' + x['sha256']) for x in rows}
    require(len(rows) == len(result) == 116 and 'manifest.json' in result, 'incomplete ledger')
    require(sum(s for s, _ in result.values()) == 7678567142, 'total size mismatch')
    require({p.name for p in DELIVERY.iterdir()} == set(result), 'local assets changed')
    sums = ''.join(f'{h[7:]}  {name}\n' for name, (_, h) in sorted(result.items()))
    require(hashlib.sha256(sums.encode()).hexdigest() == 'ddc8ac34d993fd33b8c52903917f2f08fb6a830569ce3ed7b0e7e7142c2430af', 'unrecognized ledger')
    return result


def compare(rows, expected, label):
    remote = {x['name']: (x['size'], x.get('digest')) for x in rows}
    bad = [n for n in remote if remote[n] != expected.get(n)]
    missing = expected.keys() - remote.keys()
    require(len(remote) == len(rows), label + ' duplicate')
    require(not missing and not bad, f'{label} missing={len(missing)} {sorted(missing)[:3]} unexpected or damaged={bad[:3]}')
    require(all(x['state'] == 'uploaded' for x in rows), label + ' not completely uploaded')
    print(label, len(rows), 'names, sizes, digests and states matched')


def read_public(path):
    return sp.check_output(['curl.exe', '-fsSL', '--retry', '2', '--max-time', '90', path])


def verify(release_id, public):
    expected = ledger()
    # Keep GIFs on the immutable tag. Localized text can receive editorial updates on main.
    pinned = NOTES.read_text('utf8')
    runpy.run_path(str(Path(__file__).with_name('komp_release_style.py')))['check'](pinned, TAG)
    require(pinned.count('/v0.4.1/docs/releases/media/0.4.1/') == 6, 'expected three GIFs per language')
    require(pinned.count('/blob/main/docs/releases/0.4.1.') == 2, 'expected two language pages')
    for heading in ['### Состав сборки', '### Mod changes']:
        section = pinned.split(heading + '\n\n',1)[1].split('\n\n',1)[0].splitlines()
        require(len(section) == 4 and all(line.startswith('- ') for line in section), heading)
    require((RC / 'notes-live.md').read_text('utf8') == pinned, 'unexpected edit to release notes')
    pages = json.loads(sp.check_output(['gh', 'api', '--paginate', '--slurp',
                                        f'{API}/{release_id}/assets?per_page=100']))
    compare([a for page in pages for a in page], expected, f'{len(pages)} asset pages')
    if public:
        feed = json.loads(read_public('https://api.github.com/' + API + '?per_page=100'))
        eligible = [r for r in feed if not r['draft'] and not r['prerelease']]
        require(any(r['tag_name'] == 'launcher-v0.4.1' for r in eligible), 'missing launcher')
        release, = [r for r in eligible if r['tag_name'] == TAG]
        latest = json.loads(read_public('https://api.github.com/' + API + '/latest'))
        require(latest['id'] == release_id, 'not Latest')
    else:
        release = json.loads(sp.check_output(['gh', 'api', f'{API}/{release_id}']))
    require(release['id'] == release_id and release['tag_name'] == TAG, 'identity mismatch')
    require(release['draft'] == (not public) and not release['prerelease'], 'unexpected visibility')
    require(release['name'] == 'Krinik Oblivion Mod Pack 0.4.1', 'incorrect title')
    require(release['body'].replace('\r\n', '\n').strip() == pinned.strip(), 'release body mismatch')
    compare(release['assets'], expected, 'public feed' if public else 'draft')
    if public:
        prefix = f'https://github.com/{REPO}/releases/download/{TAG}/'
        for item in release['assets']:
            require(item['browser_download_url'] == prefix + item['name'], item['name'])
        require(read_public(prefix + 'manifest.json') == (DELIVERY / 'manifest.json').read_bytes(), 'wrong live manifest')
    result = {'id': release_id, 'tag': TAG, 'draft': release['draft'], 'pageSizes': list(map(len, pages)),
              'uploaded': len(expected), 'bytes': sum(s for s, _ in expected.values()),
              'url': release['html_url'], 'published': release['published_at']}
    print(result)
    (RC / ('public-check.json' if public else 'draft-check.json')).write_text(json.dumps(result, indent=2), 'utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release_id', type=int)
    parser.add_argument('--public', action='store_true')
    args = parser.parse_args()
    verify(args.release_id, args.public)
