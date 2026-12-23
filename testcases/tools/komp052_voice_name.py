"""Launcher 0.5.2, case L9: the setup window names the author of the voices the chosen pack holds.

    python -B -X utf8 testcases/tools/komp052_voice_name.py <folder for the pictures>
"""
import hashlib
import json
import os
import runpy
import subprocess as sp
import sys
import tempfile
from pathlib import Path

from komp_launcher_tree import SRC

K = Path(__file__).resolve().parents[2]
B = runpy.run_path(str(SRC / 'build.py'))
SHIPPING = 'OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe'
DATA = 'OblivionRemastered/Content/Dev/ObvData/Data'


def game(root, version):
    """A made-up game with a pack of eight variants, one small file each, installed as Full Russian."""
    folder = root / ('game-' + version)
    pack = folder / ('Krinik_Oblivion_Mod_Pack_' + version.replace('.', '_'))
    (folder / DATA).mkdir(parents=True)
    (folder / SHIPPING).parent.mkdir(parents=True)
    (folder / SHIPPING).write_bytes(b'fixture')
    (folder / 'OblivionRemastered.exe').write_bytes(b'bootstrap')
    (pack / 'payload').mkdir(parents=True)
    body = b'one file'
    sha = hashlib.sha256(body).hexdigest()
    (pack / 'payload' / sha).write_bytes(body)
    path = DATA + '/One.esp'
    (folder / path).write_bytes(body)

    def row(edition, language, voice):
        return dict(id=edition, language=language, voice=voice, launch='OblivionRemastered.exe', artifacts=['one'])
    pairs = [(e, lang) for e in ('fixed', 'full') for lang in ('en', 'ru')]
    own = {'ru': 'SynthVoiceRu', 'en': 'original'}
    other = {'ru': 'original', 'en': 'SynthVoiceRu'}
    # A pack of today carries the names, one of 0.4.2 and before does not.
    authors = {} if version < '0.4.3' else dict(voiceAuthors=dict(fixed='SynthVoiceRu', full='GarikGrea'))
    catalog = json.dumps(dict(authors, release=version, gameVersion='1', executableSha256=hashlib.sha256(b'fixture').hexdigest(),
                              artifacts=dict(one=dict(path=path, source='payload/' + sha, sha256=sha, size=len(body))),
                              profiles=[row(e, lang, own[lang]) for e, lang in pairs],
                              voiceVariants=[row(e, lang, other[lang]) for e, lang in pairs])).encode()
    (pack / 'catalog.json').write_bytes(catalog)
    row = dict(path='catalog.json', sha256=hashlib.sha256(catalog).hexdigest(), size=len(catalog), asset='catalog.json')
    (root / ('list-' + version + '.json')).write_text(json.dumps(dict(authors, format=1, version=version, tag='v' + version, root=pack.name, files=[row])), 'utf8')
    (folder / '.komp').mkdir()
    receipt = dict(profile='full', language='ru', version=version, voice='SynthVoiceRu', recipeId=hashlib.sha256(catalog).hexdigest(),
                   files=[dict(path=path, sha256=sha, original=None)])
    (folder / '.komp/installation.json').write_text(json.dumps(receipt), 'utf8')


def main():
    pictures = Path(sys.argv[1]).resolve()
    pictures.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=K / '.work/tmp') as tmp:
        root = Path(tmp)
        (root / 'fixture-only').touch()
        for version in ('0.4.2', '0.4.3'):
            game(root, version)
        exe = root / 'check.exe'
        sp.run([B['find_csc'](), '-nologo', '-main:VoiceName', '-langversion:latest', '-out:' + str(exe),
                *['-r:' + str(B['FRAMEWORK_DIR'] / n) for n in B['REFERENCES']],
                *['-resource:' + str(f) + ',res.' + f.name for f in B['RES_DIR'].glob('*') if f.is_file()],
                *B['SOURCES'], Path(__file__).with_suffix('.cs')], check=True)
        env = dict(os.environ, TEMP=tmp, TMP=tmp, KRINIK_LAUNCHER_DRY='1', KRINIK_LAUNCHER_STATE_DIR=tmp, KRINIK_LAUNCHER_NOACTIVATE='1',
                   KRINIK_LAUNCHER_FEED='http://127.0.0.1:1/', KRINIK_LAUNCHER_STEAM=tmp, KRINIK_LAUNCHER_SEARCH_ROOTS=tmp)
        sp.run([exe, pictures], env=env, cwd=tmp, timeout=100, check=True)


if __name__ == '__main__':
    main()
