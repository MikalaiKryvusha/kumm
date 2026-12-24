"""Launcher 0.5.2: a large pack file lies on the disk once. Cases L1 to L8 and L12 to L14 of plans/launcher052_disk_space.md.

    python -B -X utf8 testcases/tools/komp052_shared.py [launcher folder] [case ...]

A made-up game and made-up packs of a few hundred megabytes, the installer of the real EXE. Nothing of the installed game is read or written.
Each case is a folder of its own, so the cases run side by side.
"""
import ctypes
import hashlib
import json
import os
import runpy
import shutil
import stat
import subprocess as sp
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

K = Path(__file__).resolve().parents[2]
ARGS = sys.argv[1:]
TREE = Path(ARGS.pop(0)).resolve() if ARGS and Path(ARGS[0]).is_dir() else K / '.work/launcher052/KrinikOblivionLauncher'
BUILD = runpy.run_path(str(TREE / 'build.py'))
APP = TREE / 'bin' / f"KrinikOblivionLauncher_{BUILD['version']()}.exe"
DATA = 'OblivionRemastered/Content/Dev/ObvData/Data/'
MODS = 'OblivionRemastered/Content/Paks/~mods/'
SHIPPING = 'OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe'
MB = 1 << 20
LARGE = 64 * MB


def blob(tag, size):
    head = (tag + '.').encode()
    return head + bytes(size - len(head))


def digest(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


STOCK = blob('stock of the game', 70 * MB)
# path, size, does it replace a file of the game
FILES = {
    MODS + 'Edge_P.pak': (LARGE, False),
    MODS + 'Large_P.pak': (80 * MB, False),
    MODS + 'Below_P.pak': (LARGE - 1, False),
    DATA + 'Stock.bsa': (72 * MB, True),
    DATA + 'Small.esp': (4096, False),
    # MagicLoader, a tool of the pack, writes this one anew in place.
    MODS + 'x_MagicLoader/ML_LocRes_P.pak': (66 * MB, False),
}
SHARED = {MODS + 'Edge_P.pak', MODS + 'Large_P.pak'}


class Stand:
    def __init__(self, root, name, bundles=None):
        self.home = root / name
        self.root = root
        self.game = self.home / 'game'
        self.packs = Path(bundles) / name if bundles else self.game
        self.env = dict(os.environ, TEMP=str(self.home), TMP=str(self.home), KRINIK_LAUNCHER_DRY='1',
                        KRINIK_LAUNCHER_STATE_DIR=str(self.home / 'state'), KRINIK_LAUNCHER_FEED='http://127.0.0.1:1/')
        (self.home / 'state').mkdir(parents=True)
        (self.home / 'fixture-only').touch()
        self.put('OblivionRemastered.exe', b'bootstrap')
        self.put(SHIPPING, b'fixture')
        self.put(DATA + 'personal.txt', b'unrelated')
        self.put(DATA + 'Stock.bsa', STOCK)
        self.first = self.state()

    def put(self, rel, data):
        path = self.game / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def pack(self, version, changed=()):
        """One pack folder. Files named in changed get other bytes, the rest equals every other version."""
        folder = self.packs / ('Krinik_Oblivion_Mod_Pack_' + version.replace('.', '_'))
        (folder / 'payload').mkdir(parents=True)
        artifacts = {}
        for i, (path, (size, stock)) in enumerate(FILES.items()):
            data = blob(path + (version if path in changed else ''), size)
            sha = hashlib.sha256(data).hexdigest()
            (folder / 'payload' / sha).write_bytes(data)
            artifacts[str(i)] = dict(source='payload/' + sha, path=path, sha256=sha, size=size)
            if stock:
                artifacts[str(i)]['original'] = hashlib.sha256(STOCK).hexdigest()
        row = dict(id='full', language='ru', voice='original', launch='OblivionRemastered.exe', artifacts=list(artifacts))
        catalog = dict(release=version, executableSha256=hashlib.sha256(b'fixture').hexdigest(), gameVersion='1', artifacts=artifacts, profiles=[row])
        (folder / 'catalog.json').write_text(json.dumps(catalog), 'utf8')
        return folder

    def run(self, bundle, mode, *more):
        r = sp.run([self.root / 'host.exe', APP, self.root, bundle, mode, *more], cwd=self.home, env=self.env, timeout=170,
                   capture_output=True, text=True, encoding='utf8', errors='replace')
        assert r.returncode == 0, (self.home.name, mode, r.stdout, r.stderr[-2500:])
        return r.stdout.replace(chr(13), '')

    def kill(self, bundle, changes, remove=False):
        """Install until so many files have changed, then end the process as a power cut does."""
        flag = self.home / 'checkpoint'
        flag.unlink(missing_ok=True)
        with sp.Popen([self.root / 'host.exe', APP, self.root, bundle, 'hang-remove' if remove else 'hang', str(changes)], cwd=self.home, env=self.env,
                      stdout=sp.PIPE, stderr=sp.STDOUT) as p:
            deadline = time.monotonic() + 60
            while not flag.exists() and p.poll() is None and time.monotonic() < deadline:
                time.sleep(.02)
            assert flag.exists() and p.poll() is None, ('no checkpoint', changes, p.stdout.read()[-1500:] if p.poll() is not None else '')
            p.kill()

    def state(self):
        """Everything of the game but the launcher's own folders, by hash."""
        out = {}
        for p in self.game.rglob('*'):
            rel = p.relative_to(self.game).as_posix()
            if p.is_file() and not rel.startswith(('.komp/', 'Krinik_')):
                out[rel] = digest(p)
        return out

    def bodies(self):
        """Bytes on the disk under game and packs, a file with several names counted once."""
        seen = {}
        for top in {self.game, self.packs}:
            for p in top.rglob('*'):
                if p.is_file():
                    s = p.stat()
                    seen[(s.st_dev, s.st_ino)] = s.st_size
        return sum(seen.values())

    def source(self, bundle, path):
        catalog = json.loads((bundle / 'catalog.json').read_bytes())
        return bundle / next(a['source'] for a in catalog['artifacts'].values() if a['path'] == path)

    def names(self, bundle, shared=SHARED):
        """The installed file and the pack file are one body for the shared files and two for every other."""
        for path in FILES:
            mine, theirs = self.game / path, self.source(bundle, path)
            assert digest(mine) == theirs.name, ('wrong bytes', path)
            assert mine.samefile(theirs) == (path in shared), ('names', path, mine.stat().st_nlink)

    def tidy(self):
        left = [p for p in self.game.rglob('*') if '.krinik_tmp' in p.name or p.name == 'transaction']
        left += [p for p in self.packs.rglob('*.krinik_tmp')]
        assert not left, left


def hold(path, share):
    """Another program reads the file. share 7: it lets others rename it, 1: it does not. Returns the way to let go."""
    k = ctypes.WinDLL('kernel32', use_last_error=True)
    k.CreateFileW.restype = ctypes.c_void_p
    h = k.CreateFileW(str(path), 0x80000000, share, None, 3, 0, None)
    assert h and h != ctypes.c_void_p(-1).value, ctypes.get_last_error()
    return lambda: k.CloseHandle(ctypes.c_void_p(h))


def whole(*packs):
    assert all(digest(p) == p.name for f in packs for p in (f / 'payload').iterdir()), 'a pack folder lost bytes'


def copied(shared=SHARED):
    return sum(size for path, (size, _) in FILES.items() if path not in shared)


def l1_l2_l7(root):
    """Install, count the bytes, check, install again, remove."""
    s = Stand(root, 'install')
    pack = s.pack('0.5.0')
    before = s.bodies()
    # The replaced stock file is backed up, so its 70 MB belong to the need.
    assert f'space {copied() + len(STOCK)}\n' in s.run(pack, 'space')
    # The window asks for the reserve alone before it has counted, the first refusal must not speak of copies.
    assert f'need {2 << 30}\n' in s.run(pack, 'need')
    s.tidy()
    assert 'status installed' in s.run(pack, 'install')
    s.names(pack)
    grown = s.bodies() - before
    need = copied() + len(STOCK) - len(STOCK)   # the old stock body only moves into the backup
    assert need <= grown <= need + MB, (grown, need)
    assert 'clean True stage 0 backup 0' in s.run(pack, 'verify')
    assert 'space 0\n' in s.run(pack, 'space')
    assert 'status installed' in s.run(pack, 'install')
    s.names(pack)
    s.run(pack, 'remove')
    assert s.state() == s.first
    assert all(digest(p) == p.name for p in (pack / 'payload').iterdir()), 'the pack folder lost bytes'
    assert 'status installed' in s.run(pack, 'install')
    s.names(pack)
    s.tidy()
    return f'on the disk +{grown // MB} MB of {sum(v[0] for v in FILES.values()) // MB} MB'


def l3(root):
    """Links switched off, then a pack folder on another drive."""
    s = Stand(root, 'no_links')
    s.env['KRINIK_LAUNCHER_NO_HARDLINKS'] = '1'
    pack = s.pack('0.5.0')
    assert f'space {copied(set()) + len(STOCK)}\n' in s.run(pack, 'space')
    assert 'status installed' in s.run(pack, 'install')
    s.names(pack, set())
    with tempfile.TemporaryDirectory(dir=os.environ['KOMP_OTHER_DRIVE']) as other:
        d = Stand(root, 'other_drive', other)
        assert Path(other).drive != d.game.drive
        pack = d.pack('0.5.0')
        assert f'space {copied(set()) + len(STOCK)}\n' in d.run(pack, 'space')
        d.tidy()
        assert 'status installed' in d.run(pack, 'install')
        d.names(pack, set())
    return 'copies and the full number, twice'


def l4(root):
    """Stopped after a shared file was replaced: back to the old pack, then the update goes through."""
    s = Stand(root, 'stopped')
    old = s.pack('0.5.0')
    s.run(old, 'install')
    kept = s.state()
    small = MODS + 'Large_P.pak'
    FILES_NEW = {small, DATA + 'Small.esp'}
    new = s.pack('0.5.1', FILES_NEW)
    # Another length, so that the host sees the moment of the replacement.
    grow(new, small)
    assert 'rolled back' in s.run(new, 'install', small)
    assert s.state() == kept and (s.game / small).samefile(s.source(old, small))
    s.names(old)
    s.tidy()
    assert all(digest(p) == p.name for f in (old, new) for p in (f / 'payload').iterdir())
    assert 'status installed' in s.run(new, 'install')
    assert (s.game / small).samefile(s.source(new, small)) and digest(s.game / small) == s.source(new, small).name
    # Unchanged files stay what they were, the first pack folder still shares them.
    assert (s.game / MODS / 'Edge_P.pak').samefile(s.source(old, MODS + 'Edge_P.pak'))
    s.run(new, 'remove')
    assert s.state() == s.first
    return 'old pack whole after the stop, the second try goes through'


def grow(bundle, path):
    catalog = json.loads((bundle / 'catalog.json').read_bytes())
    row = next(a for a in catalog['artifacts'].values() if a['path'] == path)
    data = blob(path + 'longer', row['size'] + MB)
    (bundle / row['source']).unlink()
    sha = hashlib.sha256(data).hexdigest()
    row.update(source='payload/' + sha, sha256=sha, size=len(data))
    (bundle / row['source']).write_bytes(data)
    (bundle / 'catalog.json').write_text(json.dumps(catalog), 'utf8')


def l5(root):
    """A byte of the installed file changes in place, and with it the pack folder."""
    s = Stand(root, 'edited')
    pack = s.pack('0.5.0')
    s.run(pack, 'install')
    path = MODS + 'Large_P.pak'
    good = (s.game / path).read_bytes()
    with open(s.game / path, 'r+b') as f:
        f.seek(5 * MB)
        f.write(b'x')
    out = s.run(pack, 'verify')
    assert f'dirty {path}\n' in out and 'clean False stage 0 backup ' + str(len(good)) in out, out
    assert 'untrusted 1\n' in out, out
    # The launcher downloads such a file again under a new body. Before that the repair must refuse the damaged source.
    try:
        s.run(pack, 'repair')
        raise SystemExit('repaired from damaged bytes')
    except AssertionError:
        pass
    source = s.source(pack, path)
    fresh = source.with_suffix('.fresh')
    fresh.write_bytes(good)
    os.replace(fresh, source)
    assert 'status installed' in s.run(pack, 'repair')
    s.names(pack)
    backup, = [p for p in (s.game / '.komp/repair-backups').rglob('*') if p.is_file()]
    assert backup.stat().st_size == len(good) and digest(backup) != digest(source)
    assert 'clean True' in s.run(pack, 'verify')
    s.tidy()
    return 'found, the damaged pack file refused, repaired from fresh bytes'


def l6(root):
    """Read-only pack files."""
    s = Stand(root, 'read_only')
    pack = s.pack('0.5.0')
    for p in (pack / 'payload').iterdir():
        p.chmod(stat.S_IREAD)
    s.run(pack, 'install')
    s.names(pack)
    new = s.pack('0.5.1', {MODS + 'Large_P.pak'})
    s.run(new, 'install')
    s.run(new, 'remove')
    assert s.state() == s.first
    s.tidy()
    for p in (pack / 'payload').iterdir():
        p.chmod(stat.S_IWRITE)
    # Marked after the installation: the installed names carry the mark too.
    t = Stand(root, 'read_only_later')
    pack = t.pack('0.5.0')
    t.run(pack, 'install')
    for p in (pack / 'payload').iterdir():
        p.chmod(stat.S_IREAD)
    t.run(pack, 'remove')
    assert t.state() == t.first
    t.tidy()
    assert 'status installed' in t.run(pack, 'install')
    for p in (pack / 'payload').iterdir():
        p.chmod(stat.S_IREAD)
    new = t.pack('0.5.1', {MODS + 'Large_P.pak', DATA + 'Small.esp'})
    assert 'status installed' in t.run(new, 'install')
    t.tidy()
    for p in (pack / 'payload').iterdir():
        p.chmod(stat.S_IWRITE)
    whole(pack, new)
    return 'installed, updated and removed, marked before and after'


def l8(root):
    """The pack folder lost its files, the game keeps running on its own names, the folder comes back without second bodies."""
    s = Stand(root, 'lost_pack')
    pack = s.pack('0.5.0')
    s.run(pack, 'install')
    for p in (pack / 'payload').iterdir():
        p.unlink()
    shutil.rmtree(pack / 'pack', ignore_errors=True)
    assert all(digest(s.game / path) == s.source(pack, path).name for path in FILES)
    out = s.run(pack, 'rebuild')
    assert f'fetch 0 copies {copied()}\n' in out, out
    s.names(pack)
    s.tidy()
    assert 'clean True' in s.run(pack, 'verify')
    return 'rebuilt, large files with one body'


def l12(root):
    """Another program reads the new or the old pack file during the update, and during the recovery after a power cut."""
    large = MODS + 'Large_P.pak'
    for which in ('new', 'old'):
        s = Stand(root, 'busy_' + which)
        old = s.pack('0.5.0')
        s.run(old, 'install')
        new = s.pack('0.5.1', {large})
        free = hold(s.source(new if which == 'new' else old, large), 7)
        try:
            assert 'status installed' in s.run(new, 'install'), which
        finally:
            free()
        s.tidy()
        assert (s.game / large).samefile(s.source(new, large))
    # A reader of the pack file never stops a rename, one of the installed file does. It goes away after a moment, the launcher waits.
    s = Stand(root, 'busy_moment')
    old = s.pack('0.5.0')
    s.run(old, 'install')
    new = s.pack('0.5.1', {large})
    free, undo = hold(s.game / large, 1), s.game / '.komp/transaction/undo.json'

    def reader():
        while not undo.exists():
            time.sleep(.01)
        time.sleep(3)   # the launcher stands before the file by now
        free()
    threading.Thread(target=reader, daemon=True).start()
    assert 'status installed' in s.run(new, 'install')
    # After a power cut, with a reader on the old pack file.
    s = Stand(root, 'busy_recovery')
    old = s.pack('0.5.0')
    s.run(old, 'install')
    kept = s.state()
    new = s.pack('0.5.1', {large, DATA + 'Small.esp'})
    s.kill(new, 2)
    free = hold(s.source(old, large), 7)
    try:
        s.run(new, 'recover')
    finally:
        free()
    assert s.state() == kept
    s.names(old)
    return 'update twice, a short wait, a recovery'


def l13(root):
    """The receipt is lost, the installed files are there: install, then remove."""
    s = Stand(root, 'lost_receipt')
    pack = s.pack('0.5.0')
    s.run(pack, 'install')
    shutil.rmtree(s.game / '.komp')
    assert 'status installed' in s.run(pack, 'install')
    s.names(pack)
    s.run(pack, 'remove')
    s.tidy()
    whole(pack)
    return 'installed over its own files and removed'


def l14(root):
    """The process ends after every single change, and between the two renames of one file."""
    changed = {MODS + 'Large_P.pak', MODS + 'Edge_P.pak', DATA + 'Small.esp'}
    s = Stand(root, 'killed')
    old = s.pack('0.5.0')
    s.run(old, 'install')
    kept = s.state()
    new = s.pack('0.5.1', changed)
    work = s.game / '.komp/transaction'
    for changes in (1, 2, 3, 4):   # three files and the receipt
        s.kill(new, changes)
        s.run(new, 'recover')
        assert s.state() == kept, changes
        s.names(old)
        s.tidy()
    for half in range(3):
        s.kill(new, half + 1)
        rows = json.loads((work / 'undo.json').read_text('utf8'))
        at = next(i for i, r in enumerate(rows) if not (work / f'{i}.previous').exists())
        os.replace(s.game / rows[at]['path'], work / f'{at}.previous')
        s.run(new, 'recover')
        assert s.state() == kept, rows[at]['path']
        s.names(old)
        s.tidy()
    assert 'status installed' in s.run(new, 'install')
    s.names(new, {MODS + 'Large_P.pak', MODS + 'Edge_P.pak'})
    whole(old, new)
    return 'four kills and three halves, the old pack whole each time'


CASES = {'L1': l1_l2_l7, 'L3': l3, 'L4': l4, 'L5': l5, 'L6': l6, 'L8': l8, 'L12': l12, 'L13': l13, 'L14': l14}


def main():
    os.environ.setdefault('KOMP_OTHER_DRIVE', os.environ.get('TEMP', 'F:/Temp') if not os.environ.get('TEMP', '').upper().startswith('D:') else 'F:/Temp')
    names = ARGS or list(CASES)
    failed = 0
    with tempfile.TemporaryDirectory(dir=K / '.work/tmp') as tmp:
        root = Path(tmp).resolve()
        sp.run([BUILD['find_csc'](), '-nologo', '-langversion:latest', '-out:' + str(root / 'host.exe'),
                Path(__file__).with_suffix('.cs')], check=True, cwd=root)
        print(APP.name, digest(APP)[:16], flush=True)

        def one(name):
            start = time.monotonic()
            try:
                return name, True, CASES[name](root), time.monotonic() - start
            except BaseException as e:
                return name, False, f'{type(e).__name__}: {str(e)[-1800:]}', time.monotonic() - start
        with ThreadPoolExecutor(3) as pool:
            for name, good, text, seconds in pool.map(one, names):
                failed += not good
                print('PASS' if good else 'FAIL', name, f'{seconds:.1f} s', text, flush=True)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
