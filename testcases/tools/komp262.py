"""Issue 3. Check first-install replacement, rollback and removal with real Fixed payloads."""
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import time

from komp247 import app, catalog, k, library, live, original, sha, shipping, src

recipe = json.loads(catalog.read_bytes())
items = recipe['artifacts']
speech = '--speech' in sys.argv
voice = 'SynthVoiceRu' if speech else 'original'
profile, = [p for p in recipe['profiles'] + recipe['voiceVariants']
            if p['id'] == 'fixed' and p['language'] == 'ru' and p['voice'] == voice]
keys = ['ru-text-_P.pak', 'order-fixed-ru' if speech else 'order-fixed-ru-alternate']
if speech:
    keys.insert(0, 'all-original-voices')
first = items[keys[0]]['path']
compiler = runpy.run_path(str(src/'build.py'))['find_csc']()

with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
    root = Path(tmp)
    host = root/'test.exe'
    game = library(root)
    env = dict(os.environ, TEMP=tmp, TMP=tmp, KRINIK_LAUNCHER_DRY='1', KRINIK_LAUNCHER_STATE_DIR=tmp)
    subprocess.run([compiler, '-nologo', '-langversion:latest', '-out:'+str(host),
                    Path(__file__).with_suffix('.cs')], cwd=root, env=env, check=True)
    (game/'fixture-only').touch()
    (game/'save.sav').write_bytes(b'untouched')

    def copy(source, relative):
        target = game/relative
        assert target.resolve().is_relative_to(game)
        target.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(source, target)

    for rel in ['OblivionRemastered.exe', *recipe['requiredFiles']]:
        copy(live/rel, rel)
    copy(original, shipping)
    for key in profile['artifacts']:
        item = items[key]
        if item['original'] and key not in keys:
            copy(live/'.komp/originals'/item['path'], item['path'])
    for key in keys:
        item = items[key]
        copy(catalog.parent/item['source'], item['path'])
        assert sha(game/item['path']) == item['sha256']

    def snapshot():
        return {p.relative_to(game): sha(p) for p in game.rglob('*') if p.is_file()}

    def run(mode, lang='ru', speech_id=voice):
        start = time.monotonic()
        result = subprocess.check_output([host, app, catalog.parent, mode, lang, speech_id, first],
                                         cwd=game, env=env, text=True, timeout=420)
        print(mode, lang, speech_id, round(time.monotonic()-start, 2), result.strip(), flush=True)
        return result

    def flip(path):
        with path.open('r+b') as stream:
            value = stream.read(1)[0]
            stream.seek(0)
            stream.write(bytes([value ^ 1]))

    target = game/first
    journal = game/'.komp/installation.json'
    backup = game/'.komp/originals'/first
    # Both an identical plugin and a different translation must be replaced by the supplied files.
    translation = game/items['ru-text-_P.pak']['path']
    flip(translation)
    copy(translation, Path('unrelated')/translation.name)
    before = snapshot()
    existing = sum((game/items[i]['path']).stat().st_size for i in profile['artifacts']
                   if Path(items[i]['path']) in before)
    aside = root/'aside'
    target.rename(aside)
    target.mkdir()
    assert 'target conflict' in run('conflict')
    assert target.is_dir() and not journal.exists()
    target.rmdir()
    aside.rename(target)
    os.utime(target, (978307200, 978307200))
    if not speech:
        assert 'rolled back' in run('interrupt')
        assert snapshot() == before
    inode = target.stat().st_ino
    result = run('install')
    assert 'target replace' in result and target.stat().st_ino != inode
    # Since launcher 0.5.2 a pack file of 64 MB and more that replaces nothing and is not rewritten by MagicLoader is linked and needs no space.
    size = sum(items[i]['size'] for i in profile['artifacts'] if items[i]['original'] or items[i]['size'] < 64 * 1024 * 1024 or '_MagicLoader/' in items[i]['path'])
    assert f'stage {size + existing}\n' in result
    saved = {f['path']: f for f in json.loads(journal.read_bytes())['files']}
    for key in keys:
        item = items[key]
        path = item['path']
        assert saved[path]['preinstalled'] == sha(game/'.komp/originals'/path) == before[Path(path)]
        assert sha(game/path) == item['sha256']
    assert sha(game/'unrelated'/translation.name) == before[translation.relative_to(game)]
    run('verify')
    if not speech:
        assert 'target keep' in run('install')
        flip(backup)
        run('bad-backup')
        flip(backup)
        run('install', 'en', 'original')
        run('verify', 'en', 'original')
    run('remove')
    assert snapshot() == before
    print('PASS original hashes, save, receipt cleanup, backup bytes', existing, flush=True)
