"""Anonymous download verification of KOMP launcher's release units without executing game code."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess as sp
import runpy, json, zipfile, hashlib

K = Path(__file__).resolve().parents[2]
A = K / '.work/komp041'
WORK = A / '_work'
OUT = WORK / 'rc041' / 'public-requests'
URL = 'https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download/v0.4.1/'
BUDGET = runpy.run_path(str(A / 'tools/pack041/transfer_budget.py'))['budget']
api = runpy.run_path(str(Path(__file__).with_name('komp041_github.py')))
assets = api['ledger']()
require = api['require']


def fetch(name):
    size, digest = assets[name]
    target = OUT / name
    if not target.exists():
        temp = target.with_suffix(target.suffix + '.part')
        sp.run(['curl.exe', '-fsSL', '--retry', '3', '--max-time', '180', '-o', temp, URL + name], check=True)
        require(temp.stat().st_size == size, name)
        with temp.open('rb') as f:
            require('sha256:' + hashlib.file_digest(f, 'sha256').hexdigest() == digest, name)
        temp.replace(target)
    with target.open('rb') as f:
        require('sha256:' + hashlib.file_digest(f,'sha256').hexdigest() == digest, name)
    return target


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    m = json.loads(fetch('manifest.json').read_bytes())
    folder = WORK / 'full05' / m['root']
    plans = BUDGET(folder,m)
    cases = {'clean Fixed EN': set(plans['fixed/en']) | {'manifest.json'}}
    for variant in ('fixed-en','fixed-ru','full-en','full-ru'):
        requests = json.loads((WORK / ('transfer-'+variant) / 'requests.json').read_bytes())
        cases['upgrade '+variant] = {row[0] for row in requests}
    names = set.union(*cases.values())
    require(names <= assets.keys(), 'unknown assets')
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(fetch, sorted(names - {'manifest.json'})))
    # Match the entire member set, including the release catalogue.
    for name in sorted(names):
        if not name.endswith('.zip'):
            continue
        members = {e['path']: e for e in m['files'] if e.get('group') == name}
        with zipfile.ZipFile(OUT / name) as z:
            require(set(z.namelist()) == members.keys(), name)
            for path, e in members.items():
                with z.open(path) as f:
                    require(hashlib.file_digest(f,'sha256').hexdigest() == e['sha256'], path)
    for name, units in cases.items():
        print(name,len(units),sum(assets[n][0] for n in units))
    print('verified',len(names),'distinct downloads',sum(assets[n][0] for n in names),'bytes')


if __name__ == '__main__':
    main()
