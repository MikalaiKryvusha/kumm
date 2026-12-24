"""Launcher 0.5.6: the settings a player has changed, bug 283, and the folders of older packs, bug 284.

    python -B -X utf8 testcases/tools/komp056_settings.py [launcher folder] [case ...]

A made-up game, small packs with two variants, the installer inside the real EXE, one process a step. Nothing of the installed game is read or
written, the game may run. What has to come out is computed here from the files, not taken from the launcher. Case by case: S1 to S13 the settings,
F1 to F9 the folders. A launcher before 0.5.6 fails them, that is the control: give its folder as the first argument.
"""
import json
import os
import runpy
import shutil
import stat
import subprocess as sp
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

K = Path(__file__).resolve().parents[2]
ARGS = sys.argv[1:]
TREE = ARGS.pop(0) if ARGS and Path(ARGS[0]).is_dir() else str(K / '.work/launcher056/KrinikOblivionLauncher')
sys.argv = [str(K / 'testcases/tools/komp052_shared.py'), TREE]
S = runpy.run_path(sys.argv[0])
MODS, DATA, MB, digest, blob, hold = S['MODS'], S['DATA'], S['MB'], S['digest'], S['blob'], S['hold']
HOST = Path(sys.argv[0]).with_suffix('.cs')
BIN = 'OblivionRemastered/Binaries/Win64/'
MARK, TOML, FULL_INI, DLL = BIN + 'OBSE/Plugins/Markers.ini', BIN + 'OBSE/Plugins/Recharge.toml', BIN + 'ue4ss/Mods/Fog/fog.ini', BIN + 'OBSE/Plugins/Markers.dll'
SMALL, LARGE = DATA + 'Small.esp', MODS + 'Large_P.pak'
FILES = S['FILES']
FILES.update({MARK: (900, False), TOML: (700, False), FULL_INI: (500, False), DLL: (3000, False)})
KEPT = '.komp/repair-backups'


class Stand(S['Stand']):
    def pack(self, version, changed=(), missing=()):
        """The pack of komp052_shared.py with a second variant: «fixed» lacks fog.ini and the large files."""
        folder = super().pack(version, changed)
        catalog = json.loads((folder / 'catalog.json').read_bytes())
        full = catalog['profiles'][0]
        full['artifacts'] = [k for k in full['artifacts'] if catalog['artifacts'][k]['path'] not in missing]
        fixed = [k for k in full['artifacts'] if catalog['artifacts'][k]['path'] not in (FULL_INI, LARGE, MODS + 'Edge_P.pak')]
        catalog['profiles'].append(dict(full, id='fixed', artifacts=fixed))
        (folder / 'catalog.json').write_text(json.dumps(catalog), 'utf8')
        return folder

    def edit(self, path, body=b'; my own value\r\nSpeed = 3\r\n', readonly=False):
        file = self.game / path
        os.chmod(file, stat.S_IWRITE)
        file.write_bytes(body)
        if readonly:
            os.chmod(file, stat.S_IREAD)
        return body

    def refused(self, bundle, mode, *more):
        r = sp.run([self.root / 'host.exe', S['APP'], self.root, bundle, mode, *more], cwd=self.home, env=self.env, timeout=100,
                   capture_output=True, text=True, encoding='utf8', errors='replace')
        assert r.returncode, (mode, 'went through', r.stdout)
        return r.stdout + r.stderr

    def copies(self):
        top = self.game / KEPT
        return sorted((p.relative_to(top).as_posix().split('/', 1)[1], p.read_bytes()) for p in top.rglob('*') if p.is_file())

    def row(self, path):
        journal = json.loads((self.game / '.komp/installation.json').read_text('utf-8-sig'))
        return next(f for f in journal['files'] if f['path'] == path)

    def everything(self):
        """The game with the receipt and the saved originals, without what an attempt may leave: copies, locks and the pack folders."""
        out = self.state()
        for p in (self.game / '.komp').rglob('*'):
            rel = p.relative_to(self.game).as_posix()
            if p.is_file() and not rel.startswith((KEPT, '.komp/downloads', '.komp/transaction')):
                out[rel] = digest(p)
        return out

    def pack_file(self, bundle, path):
        return self.source(bundle, path).name


def installed(s, bundle):
    """Every file of the receipt's variant that the player has not changed equals the pack."""
    catalog = json.loads((bundle / 'catalog.json').read_bytes())
    receipt = json.loads((s.game / '.komp/installation.json').read_text('utf-8-sig'))
    assert receipt['version'] == catalog['release'], receipt['version']
    return {f['path'] for f in receipt['files'] if digest(s.game / f['path']) != f['sha256']}


def s1(root):
    """The same file in both versions: the change stays, twice in a row, «Проверить» still offers the file of the pack, and the way back is open."""
    s = Stand(root, 's1')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    mine, toml = s.edit(MARK), s.edit(TOML, b'x = 1')
    for version, changed in (('0.5.1', {SMALL, DLL}), ('0.5.2', {SMALL, LARGE})):
        b = s.pack(version, changed)
        look = s.run(b, 'foresee')
        assert f'op own {MARK}' in look and 'op conflict' not in look and 'op repair' not in look, look
        s.run(b, 'install')
        assert installed(s, b) == {MARK, TOML}, installed(s, b)
        assert (s.game / MARK).read_bytes() == mine and (s.game / TOML).read_bytes() == toml and not s.copies()
        row = s.row(MARK)
        assert row['sha256'] == s.pack_file(b, MARK) and 'bytes' not in row and 'writeTime' not in row, row
        assert 'bytes' in s.row(SMALL)
        s.tidy()
    out = s.run(b, 'verify')
    assert f'dirty {MARK}\n' in out and f'dirty {TOML}\n' in out and out.count('dirty') == 2, out
    assert 'status installed' in s.run(b, 'repair')
    assert not installed(s, b) and s.copies() == sorted([(MARK, mine), (TOML, toml)]) and s.row(MARK)['bytes'] == FILES[MARK][0]
    # The player puts the file of the pack back by hand: the receipt learns size and time again.
    s.edit(MARK)
    c = s.pack('0.5.3', {SMALL})
    s.run(c, 'install')
    shutil.copyfile(s.source(c, MARK), s.game / MARK)
    d = s.pack('0.5.4', {SMALL})
    s.run(d, 'install')
    assert not installed(s, d) and s.row(MARK)['bytes'] == FILES[MARK][0] and 'clean True' in s.run(d, 'verify')
    s.run(d, 'remove')
    assert s.state() == s.first
    return 'stayed through two updates, repaired on request, unlocked in the receipt when it was the old one again'


def s2(root):
    """Another file in the new version: a copy of the player's file, then the new one."""
    s = Stand(root, 's2')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    mine = s.edit(MARK, readonly=True)
    b = s.pack('0.5.1', {MARK, SMALL})
    assert f'op repair {MARK}' in s.run(b, 'foresee')
    out = s.run(b, 'install')
    assert 'status installed' in out and not installed(s, b), out
    assert s.copies() == [(MARK, mine)] and s.row(MARK)['bytes'] == FILES[MARK][0]
    s.tidy()
    assert 'clean True' in s.run(b, 'verify')
    s.run(b, 'remove')
    assert s.state() == s.first and s.copies() == [(MARK, mine)]
    return 'the copy lies in repair-backups, also of a read-only file, and outlives the removal'


def s3(root):
    """Removal with changed settings, once with a file of the same name that was there before the pack."""
    s = Stand(root, 's3')
    before = b'the file of a mod installed by hand'
    s.put(TOML, before)
    first = s.state()
    a = s.pack('0.5.0')
    s.run(a, 'install')
    mine, toml, fog = s.edit(MARK), s.edit(TOML, b'mine'), s.edit(FULL_INI, b'thick', readonly=True)
    out = s.run(a, 'remove')
    assert f'op remove {MARK}' in out and f'op restore {TOML}' in out, out
    assert s.state() == first and (s.game / TOML).read_bytes() == before
    assert s.copies() == sorted([(MARK, mine), (TOML, toml), (FULL_INI, fog)])
    assert not (s.game / '.komp/installation.json').exists() and not (s.game / BIN / 'ue4ss').exists()
    s.tidy()
    return 'three copies, the game is what it was, the older file of the player is back'


def s4(root):
    """Full to Fixed and back on one pack: a setting of Full alone goes with a copy, one of both stays."""
    s = Stand(root, 's4')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    mine, fog = s.edit(MARK), s.edit(FULL_INI, b'thick')
    s.env['KOMP_EDITION'] = 'fixed'
    look = s.run(a, 'foresee')
    assert f'op own {MARK}' in look and f'op remove {FULL_INI}' in look and 'op conflict' not in look, look
    s.run(a, 'install')
    assert installed(s, a) == {MARK} and not (s.game / FULL_INI).exists() and not (s.game / LARGE).exists()
    assert s.copies() == [(FULL_INI, fog)]
    s.env['KOMP_EDITION'] = 'full'
    s.run(a, 'install')
    assert installed(s, a) == {MARK} and (s.game / MARK).read_bytes() == mine and digest(s.game / FULL_INI) == s.pack_file(a, FULL_INI)
    s.run(a, 'remove')
    assert s.state() == s.first and s.copies() == sorted([(MARK, mine), (FULL_INI, fog)])
    return 'markers.ini stays both ways, fog.ini goes with a copy and comes back as the pack has it'


def s5(root):
    """The power fails after every single change and between the two renames of the player's file, update and removal of the setting inside."""
    s = Stand(root, 's5')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    mine, toml, fog = s.edit(MARK), s.edit(TOML, b'stays'), s.edit(FULL_INI, b'thick')
    b = s.pack('0.5.1', {MARK, SMALL}, missing={FULL_INI})
    kept = s.everything()
    work = s.game / '.komp/transaction'
    changes = 4                             # Small.esp, Markers.ini, fog.ini and the receipt
    for stop in range(1, changes + 1):
        s.kill(b, stop)
        rows = json.loads((work / 'undo.json').read_text('utf8'))
        assert len(rows) == changes, [r['path'] for r in rows]
        s.run(b, 'recover')
        assert s.everything() == kept, stop
        s.tidy()
    s.kill(b, 1)
    rows = json.loads((work / 'undo.json').read_text('utf8'))
    for at, row in enumerate(rows):         # every place empty, the old file waits under its number
        if not (work / f'{at}.previous').exists():
            os.replace(s.game / row['path'], work / f'{at}.previous')
            break
    s.run(b, 'recover')
    assert s.everything() == kept
    copies = sorted([(MARK, mine), (FULL_INI, fog)])
    assert s.copies() == copies
    out = s.run(b, 'install')
    assert installed(s, b) == {TOML} and (s.game / TOML).read_bytes() == toml and not (s.game / FULL_INI).exists(), out
    assert s.copies() == copies, 'one copy a file after six attempts'
    s.tidy()
    return f'{changes} stops and one half, the bytes of the player are back each time, the retry goes through'


def s6(root):
    """The installation breaks behind the copy, then a retry."""
    s = Stand(root, 's6')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    mine = s.edit(MARK)
    b = s.pack('0.5.1', {MARK, SMALL})
    S['grow'](b, LARGE)
    kept = s.everything()
    assert 'rolled back' in s.run(b, 'install', LARGE)
    assert s.everything() == kept and s.copies() == [(MARK, mine)]
    s.run(b, 'install')
    assert not installed(s, b) and s.copies() == [(MARK, mine)]
    s.tidy()
    return 'the second try finds the copy of the first'


def s7(root):
    """What is no setting is refused as before, by its name and with the way out. The way out works."""
    s = Stand(root, 's7')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    b = s.pack('0.5.1', {MARK})
    told = []
    for path in (DLL, SMALL, DATA + 'Stock.bsa'):
        mine = s.edit(path, b'patched by somebody')
        kept = s.everything()
        for bundle, mode in ((b, 'install'), (a, 'remove')):
            out = s.refused(bundle, mode)
            assert f'op conflict {path} ' in out and '«Проверить»' in out, (path, mode, out)
            assert s.everything() == kept and not s.copies(), (path, mode)
        assert f'op conflict {path} ' in s.run(b, 'foresee')
        told.append(Path(path).name)
        s.run(a, 'repair')
        assert s.copies() == [(path, mine)]
        shutil.rmtree(s.game / KEPT)
    s.run(b, 'install')
    assert not installed(s, b)
    return 'refused twice each: ' + ', '.join(told) + ', after «Проверить» the update goes through'


def s8(root):
    """The player had written what the new version brings."""
    s = Stand(root, 's8')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    b = s.pack('0.5.1', {MARK, SMALL})
    s.edit(MARK, s.source(b, MARK).read_bytes())
    out = s.run(b, 'install')
    assert 'status installed' in out and not installed(s, b) and not s.copies() and s.row(MARK)['bytes'] == FILES[MARK][0], out
    return 'nothing to save, the receipt is whole'


def s9(root):
    """The file that stays changes once more in the middle of the installation: it is compared, so everything goes back. The second time its size stays
    the same: what the launcher has read before must not answer for it."""
    s = Stand(root, 's9')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    mine = s.edit(MARK)
    for version, same in (('0.5.1', False), ('0.5.2', True)):
        b = s.pack(version, {SMALL})
        kept = s.everything()
        s.env.update({'KOMP_TOUCH': MARK, 'KOMP_TOUCH_SAME': str(int(same))})
        s.refused(b, 'install')
        del s.env['KOMP_TOUCH']
        now = s.everything()
        mine = mine[:-1] + bytes([mine[-1] ^ 0xff]) if same else mine + b'touched'
        assert (s.game / MARK).read_bytes() == mine
        assert {k: v for k, v in now.items() if k != MARK} == {k: v for k, v in kept.items() if k != MARK}
        s.run(b, 'install')
        assert installed(s, b) == {MARK} and (s.game / MARK).read_bytes() == mine
        s.tidy()
    return 'back to the old pack with the newest bytes of the player, longer or as long as before, the retry keeps them'


def s10(root):
    """Receipts of older launchers without sizes, voice, launch and recipe."""
    s = Stand(root, 's10')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    file = s.game / '.komp/installation.json'
    journal = json.loads(file.read_text('utf-8-sig'))
    for key in ('voice', 'launch', 'recipeId', 'targetGame'):
        journal.pop(key, None)
    for f in journal['files']:
        f.pop('bytes', None)
        f.pop('writeTime', None)
    file.write_text(json.dumps(journal), 'utf8')
    mine, toml = s.edit(MARK), s.edit(TOML, b'new too')
    b = s.pack('0.5.1', {TOML, SMALL})
    look = s.run(b, 'foresee')
    assert f'op own {MARK}' in look and f'op repair {TOML}' in look and 'read 3\n' in look, look       # the settings alone are read
    s.run(b, 'install')
    assert installed(s, b) == {MARK} and s.copies() == [(TOML, toml)] and (s.game / MARK).read_bytes() == mine
    return 'the same as with a new receipt, the look before the download reads the three settings only'


def s11(root):
    """The look before the download reads what changed and nothing else, and says what the installer then does."""
    s = Stand(root, 's11')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    b = s.pack('0.5.1', {MARK, SMALL})
    assert s.run(b, 'foresee').startswith('read 0\n')
    s.edit(MARK)
    os.utime(s.game / LARGE)                # another time, the same bytes
    look = s.run(b, 'foresee')
    assert 'read 2\n' in look and f'op repair {MARK}' in look and look.count('op ') == 1, look
    done = s.run(b, 'install')
    assert [x for x in look.splitlines() if x.startswith('op ')] == [x for x in done.splitlines() if x.startswith('op ')], (look, done)
    return 'nothing read when nothing changed, two files read of eleven, the same answer as the installer'


def s12(root):
    """Files that are missing: a setting comes back, a folder in its place and a lost original are refused by name."""
    s = Stand(root, 's12')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    (s.game / MARK).unlink()
    b = s.pack('0.5.1', {SMALL})
    s.run(b, 'install')
    assert not installed(s, b) and not s.copies()
    (s.game / MARK).unlink()
    (s.game / MARK).mkdir()
    out = s.refused(b, 'install')
    assert f'op conflict {MARK} ' in out and 'Уберите' in out, out
    (s.game / MARK).rmdir()
    original = s.game / '.komp/originals' / DATA / 'Stock.bsa'
    aside = original.with_suffix('.aside')
    original.rename(aside)
    for mode in ('foresee', None):
        out = s.run(b, 'foresee') if mode else s.refused(b, 'install')
        assert f'op conflict {DATA}Stock.bsa ' in out and '«Отзыв»' in out, out
    aside.rename(original)
    s.run(b, 'install')
    assert not installed(s, b)
    return 'a deleted setting is placed again, the two refusals name the file and the way out'


def s13(root):
    """A changed copy in repair-backups is never written over and never in the way, the next one stands beside it."""
    s = Stand(root, 's13')
    a = s.pack('0.5.0')
    s.run(a, 'install')
    mine = s.edit(MARK)
    b = s.pack('0.5.1', {MARK})
    s.run(b, 'install')
    copy, = (s.game / KEPT).rglob('Markers.ini')
    copy.write_bytes(b'the player went on in the copy')
    s.edit(MARK, mine)
    s.run(b, 'remove')
    beside = copy.with_name(copy.name + '.2')
    assert s.state() == s.first and copy.read_bytes() == b'the player went on in the copy' and beside.read_bytes() == mine
    return 'the changed copy is untouched, the new one stands beside it as Markers.ini.2'


# --- the folders of older packs. Every folder that is asked about gets its answer from a planner of the newest pack.

def offer(s, pack, here=None):
    line = next(x for x in s.run(pack, 'offer', str(here or s.home)).splitlines() if x.startswith('offer '))
    if line == 'offer nothing':
        return 0, []
    size, *names = line[6:].split()
    return int(size), names


def clean(s, pack, here=None):
    out = s.run(pack, 'clean', str(here or s.home))
    left = next((x for x in out.splitlines() if x.startswith('left ')), 'left 0')
    return left.split()[2:]


def series(root, name, count=3):
    """Packs installed one after the other. The large file changes once, Edge_P.pak never, so folders and game share bodies."""
    s = Stand(root, name)
    packs = []
    for i in range(count):
        packs.append(s.pack(f'0.5.{i}', {SMALL} if i % 2 else {SMALL, LARGE} if i else ()))
        s.run(packs[-1], 'install')
    return s, packs


def share(packs):
    """The same file in the next folder is a second name, as the launcher builds a folder out of the one before."""
    seen = {}
    for pack in packs:
        for p in (pack / 'payload').iterdir():
            if p.name in seen:
                p.unlink()
                os.link(seen[p.name], p)
            else:
                seen[p.name] = p


def f1(root):
    """Two older folders that share their files, then the removal and the last one. The number in the question is what the disk gets back."""
    s = Stand(root, 'f1')
    start = s.bodies()
    packs = [s.pack(v, c) for v, c in (('0.5.0', ()), ('0.5.1', {SMALL}), ('0.5.2', {SMALL, LARGE}))]
    share(packs)
    for p in packs:
        s.run(p, 'install')
        (p / 'pack').mkdir()
        (p / 'pack/.krinik_unpacked').write_text('v')
        (p / 'pack/.krinik_hashes.tsv').write_text('x')
    size, names = offer(s, packs[2])
    assert names == [p.name for p in packs[:2]], names
    before, kept = s.bodies(), s.everything()
    assert clean(s, packs[2]) == [] and not packs[0].exists() and not packs[1].exists()
    freed = before - s.bodies()
    assert freed == size, (freed, size)
    assert s.everything() == kept and 'clean True' in s.run(packs[2], 'verify') and offer(s, packs[2]) == (0, [])
    S['whole'](packs[2])
    s.run(packs[2], 'remove')
    assert s.state() == s.first
    last, names = offer(s, packs[2])
    before = s.bodies()
    assert names == [packs[2].name] and clean(s, packs[2]) == [] and not packs[2].exists()
    assert before - s.bodies() == last and s.state() == s.first
    assert not list(s.game.glob('Krinik_*')) and s.bodies() - start < MB
    return f'{size // MB} MB after the update, {last // MB} MB after the removal, both as promised, the game untouched'


def f2(root):
    """Files of somebody else in the folder: they stay, and the folder with them."""
    s, packs = series(root, 'f2', 2)
    for rel in ('my notes.txt', 'payload/mine.pak'):
        (packs[0] / rel).write_bytes(b'mine')
    size, _ = offer(s, packs[1])
    before = s.bodies()
    assert clean(s, packs[1]) == [packs[0].name]
    left = sorted(p.relative_to(packs[0]).as_posix() for p in packs[0].rglob('*') if p.is_file())
    assert left == ['my notes.txt', 'payload/mine.pak'] and before - s.bodies() == size, left
    assert offer(s, packs[1]) == (0, [])
    return 'two files stay, the folder is named and not offered again'


def f3(root):
    """No: the same folders are not asked about again, a new one is."""
    s, packs = series(root, 'f3', 2)
    s.run(packs[1], 'no', str(s.home))
    assert packs[0].exists() and offer(s, packs[1]) == (0, [])
    c = s.pack('0.5.2', {SMALL})
    s.run(c, 'install')
    size, names = offer(s, c)
    assert names == [packs[1].name], names
    s.run(c, 'no', str(s.home))
    assert offer(s, c) == (0, [])
    s.run(c, 'remove')
    assert offer(s, c)[1] == [c.name] and packs[0].exists() and packs[1].exists()
    return 'asked once a folder'


def f4(root):
    """The power fails while the files go. The rest is offered again and goes."""
    s, packs = series(root, 'f4', 3)
    size, names = offer(s, packs[2])
    kept = s.everything()
    for after in (1, 7):
        flag = s.home / 'checkpoint'
        flag.unlink(missing_ok=True)
        with sp.Popen([s.root / 'host.exe', S['APP'], s.root, packs[2], 'clean', str(s.home), str(after)], cwd=s.home, env=s.env, stdout=sp.PIPE,
                      stderr=sp.STDOUT) as p:
            end = time.monotonic() + 30
            while not flag.exists() and p.poll() is None and time.monotonic() < end:
                time.sleep(.02)
            assert flag.exists() and p.poll() is None, p.stdout.read()[-900:] if p.poll() is not None else 'no checkpoint'
            p.kill()
        rest, again = offer(s, packs[2])
        assert again == names and rest <= size, (again, rest, size)     # the first file may have another name in the game
    assert rest < size
    assert clean(s, packs[2]) == [] and not packs[0].exists() and not packs[1].exists() and s.everything() == kept
    return 'stopped after one file and after seven, then finished'


def f5(root):
    """The launcher stands in one of the folders, and deeper in it."""
    s, packs = series(root, 'f5', 3)
    (packs[0] / 'tools').mkdir()
    for here in (packs[0], packs[0] / 'tools', str(packs[0]) + os.sep):
        assert offer(s, packs[2], here)[1] == [packs[1].name], here
    assert offer(s, packs[2], packs[2])[1] == [packs[0].name, packs[1].name]
    assert clean(s, packs[2], packs[0]) == [] and packs[0].is_dir() and not packs[1].exists()
    return 'its own folder is left alone'


def f6(root):
    """Nobody can say what the game needs: the installed folder is gone, an installation is open, the receipt and its copy are damaged."""
    s, packs = series(root, 'f6', 3)
    assert len(offer(s, packs[2])[1]) == 2
    aside = packs[2].with_name('aside')
    packs[2].rename(aside)
    assert offer(s, aside) == (0, [])
    aside.rename(packs[2])
    receipt = s.game / '.komp/installation.json'
    whole = receipt.read_bytes()
    receipt.write_bytes(whole[:90])
    copy = receipt.with_name('installation.copy.json')
    assert len(offer(s, packs[2])[1]) == 2         # the copy of the receipt answers
    copy.write_bytes(whole[:90])
    assert offer(s, packs[2]) == (0, [])
    receipt.write_bytes(whole)
    copy.write_bytes(whole)
    d = s.pack('0.5.3', {SMALL})
    s.kill(d, 1)
    assert offer(s, d) == (0, [])
    s.run(d, 'recover')
    assert offer(s, d)[1] == [packs[0].name, packs[1].name]     # 0.5.3 lies there and is newer than the installed one
    return 'nothing is offered three times, a newer folder that waits for its installation neither'


def f7(root):
    """Folders that only look like ours."""
    s, packs = series(root, 'f7', 2)
    real = packs[0]
    other = s.game / 'Krinik_Oblivion_Mod_Pack_0_3_0'           # the name of another release
    shutil.copytree(real, other)
    kept = s.game / (real.name + '.previous-' + '0' * 32)
    shutil.copytree(real, kept)
    broken = s.game / 'Krinik_Oblivion_Mod_Pack_0_2_0'
    broken.mkdir()
    (broken / 'catalog.json').write_text('{')
    empty = s.game / 'Krinik_Oblivion_Mod_Pack_0_1_0'
    empty.mkdir()
    outside = s.home / 'outside'
    shutil.move(real, outside)
    sp.run(['cmd', '/c', 'mklink', '/J', str(real), str(outside)], check=True, stdout=sp.DEVNULL)
    assert offer(s, packs[1]) == (0, [])
    sp.run(['cmd', '/c', 'rmdir', str(real)], check=True)
    shutil.move(outside, real)
    assert offer(s, packs[1])[1] == [real.name] and clean(s, packs[1]) == []
    assert all(d.is_dir() for d in (other, kept, broken, empty)) and len(list((kept / 'payload').iterdir())) == len(FILES)
    return 'another name, a kept folder, a broken catalogue, an empty folder and a link are left alone'


def f8(root):
    """A file of the folder is open in another program."""
    s, packs = series(root, 'f8', 2)
    victim = s.source(packs[0], SMALL)
    free = hold(victim, 1)
    try:
        assert clean(s, packs[1]) == [packs[0].name]
        assert sorted(p.name for p in packs[0].rglob('*') if p.is_file()) == sorted(['catalog.json', victim.name])
    finally:
        free()
    assert offer(s, packs[1])[1] == [packs[0].name] and clean(s, packs[1]) == [] and not packs[0].exists()
    return 'the file and the catalogue stay, the next question takes them'


def f9(root):
    """Read-only files, and a drive without links."""
    s = Stand(root, 'f9')
    s.env['KRINIK_LAUNCHER_NO_HARDLINKS'] = '1'
    a, b = s.pack('0.5.0'), s.pack('0.5.1', {SMALL})
    s.run(a, 'install')
    s.run(b, 'install')
    for p in (a / 'payload').iterdir():
        p.chmod(stat.S_IREAD)
    size, _ = offer(s, b)
    assert size == sum(p.stat().st_size for p in a.rglob('*') if p.is_file())
    assert clean(s, b) == [] and not a.exists() and 'clean True' in s.run(b, 'verify')
    return f'{size // MB} MB, the whole folder'


CASES = {k.upper(): v for k, v in list(globals().items()) if k[0] in 'sf' and k[1:].isdigit()}


def main():
    failed = 0
    with tempfile.TemporaryDirectory(dir=K / '.work/tmp') as tmp:
        root = Path(tmp).resolve()
        sp.run([S['BUILD']['find_csc'](), '-nologo', '-langversion:latest', '-out:' + str(root / 'host.exe'), HOST], check=True, cwd=root)
        print(S['APP'].name, digest(S['APP'])[:16], flush=True)

        def one(name):
            start = time.monotonic()
            try:
                return name, True, CASES[name](root), time.monotonic() - start
            except BaseException as e:  # noqa: BLE001 - every failure is printed with its case
                import traceback
                at = traceback.extract_tb(e.__traceback__)
                line = next((f.lineno for f in reversed(at) if f.filename == __file__), 0)
                return name, False, f'line {line}, {type(e).__name__}: {str(e)[-1500:]}', time.monotonic() - start
        with ThreadPoolExecutor(3) as pool:
            for name, good, text, seconds in pool.map(one, ARGS or list(CASES)):
                failed += not good
                print('PASS' if good else 'FAIL', name, f'{seconds:.1f} s', text, flush=True)
        for p in root.rglob('*'):               # the folder of the stand has to go, read-only files too
            if p.is_file():
                os.chmod(p, stat.S_IWRITE)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
