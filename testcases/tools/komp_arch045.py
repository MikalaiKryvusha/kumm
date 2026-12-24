"""Doubts of the architecture review of 0.4.5, shown on the built launcher and not only read in its code.

    python -B -X utf8 testcases/tools/komp_arch045.py [launcher folder] [case ...]

A made-up game and small packs, the installer of the real EXE. Nothing of the installed game is read or written. Every case describes the repair, so
an older launcher is red: D3 and D4 were repaired in 0.5.6, D1 and D2 after it, branch feature/launcher-dead-ends. All about the repair of 0.5.6
stands in komp056_settings.py.

D1  a power cut in the middle of an update, then one placed file is changed: the way back is open, the changed file is kept in repair-backups
D2  the receipt is damaged or gone: its copy is read, installation, verification and removal go through, and the game is clean again
D5  a folder stands in the place of a file, the saved original of the game is gone: «Проверить» names the file
D6  no verdict, a measurement: the bytes the installer reads and writes for an installation, an update of 4 KB, a look and a removal, finding 11
D3  two updates and a removal: the older folders are offered with their size and go, bug 284
D4  the player has changed one settings file of the pack: update and removal go through, his file is kept, bug 283
[TESTED: 2026-12-24 · launcher 0.5.5 as it was, KUMM testcases/reports/2026-12-24_komp045_architecture.md, and 0.5.6,
testcases/reports/2026-12-24_launcher056_settings.md]
"""
import ctypes as ct
import json
import os
import runpy
import shutil
import subprocess as sp
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

K = Path(__file__).resolve().parents[2]
ARGS = sys.argv[1:]
TREE = ARGS.pop(0) if ARGS and Path(ARGS[0]).is_dir() else str(K / '.work/launcher056/KrinikOblivionLauncher')
sys.argv = [str(K / 'testcases/tools/komp052_shared.py'), TREE]
S = runpy.run_path(sys.argv[0])
Stand, MODS, DATA, MB = S['Stand'], S['MODS'], S['DATA'], S['MB']
HOST = Path(sys.argv[0]).with_suffix('.cs')
SMALL = DATA + 'Small.esp'
INI = 'OblivionRemastered/Binaries/Win64/OBSE/Plugins/Markers.ini'
S['FILES'][INI] = (900, False)


def refused(stand, bundle, mode, *more):
    """The step has to fail. Returns the reason the launcher gives."""
    r = sp.run([stand.root / 'host.exe', S['APP'], stand.root, bundle, mode, *more], cwd=stand.home, env=stand.env, timeout=100,
               capture_output=True, text=True, encoding='utf8', errors='replace')
    assert r.returncode, (mode, 'went through', r.stdout)
    # Exit 42 carries only the localized message. The colon separates the path
    # from the reason, so it must survive for D5.
    if r.returncode == 42:
        return r.stderr.strip()
    line = next((x for x in r.stderr.splitlines() if ': ' in x), r.stderr)
    return line.split('--->')[-1].split(': ', 1)[-1].strip()[:170]


def edit(path):
    """Another program or the player writes one byte more. The pack file keeps its bytes."""
    body = path.read_bytes()
    os.chmod(path, 0o666)
    path.unlink()
    path.write_bytes(body + b'x')


def d1(root):
    s = Stand(root, 'deadend')
    old = s.pack('0.5.0')
    s.run(old, 'install')
    new = s.pack('0.5.1', {SMALL, MODS + 'Edge_P.pak'})
    s.kill(new, 1)
    pending = s.game / '.komp/transaction/undo.json'
    rows = json.loads(pending.read_text('utf8'))
    placed = [r['path'] for i, r in enumerate(rows) if (pending.parent / f'{i}.previous').exists()]
    assert placed, 'nothing was placed before the stop'
    edit(s.game / placed[0])
    theirs = (s.game / placed[0]).read_bytes()
    (pending.parent / 'repair.tmp').write_bytes(b'half a copy of an attempt that was stopped')
    s.run(new, 'recover')
    assert not pending.exists()
    kept = [p for p in (s.game / '.komp/repair-backups').rglob('*') if p.is_file()]
    assert len(kept) == 1 and kept[0].read_bytes() == theirs, kept
    assert 'clean True' in s.run(old, 'verify')     # the pack from before the update is whole
    s.run(new, 'install')
    assert 'clean True' in s.run(new, 'verify')
    s.run(new, 'remove')
    assert s.state() == s.first
    return f'changed {placed[0]} · the way back is open, the file is kept, then the update and a removal go through'


def d2(root):
    s = Stand(root, 'receipt')
    pack = s.pack('0.5.0')
    s.run(pack, 'install')
    receipt = s.game / '.komp/installation.json'
    copy = s.game / '.komp/installation.copy.json'
    whole = receipt.read_bytes()
    assert copy.read_bytes() == whole
    for step, damage in enumerate(('half', 'gone', 'empty'), 1):
        receipt.unlink()
        if damage != 'gone':
            receipt.write_bytes(whole[:len(whole) // 2] if damage == 'half' else b'')
        assert 'clean True' in s.run(pack, 'verify'), damage
        assert 'status installed' in s.run(pack, 'install'), damage
        if damage != 'empty':
            new = s.pack(f'0.5.{step}', {MODS + 'Edge_P.pak'})
            s.run(new, 'install')                   # an update over a damaged receipt writes both anew
            assert receipt.read_bytes() == copy.read_bytes() != whole
            pack, whole = new, receipt.read_bytes()
    s.run(pack, 'remove')
    assert s.state() == s.first and not copy.exists() and not receipt.exists()
    both = Stand(root, 'receipt_both')
    pack = both.pack('0.5.0')
    both.run(pack, 'install')
    for name in ('installation.json', 'installation.copy.json'):
        (both.game / '.komp' / name).write_bytes(b'{')
    said = refused(both, pack, 'install')           # both damaged: nothing is guessed
    return f'half, gone or empty: verification, installation, update and removal go through. Both damaged: {said}'


def d3(root):
    s = Stand(root, 'folders')
    start = s.bodies()
    for version, changed in (('0.5.0', ()), ('0.5.1', {MODS + 'Large_P.pak'}), ('0.5.2', {MODS + 'Large_P.pak', MODS + 'Edge_P.pak'})):
        last = s.pack(version, changed)
        s.run(last, 'install')
    old = [p for p in s.game.glob('Krinik_*') if p != last]
    assert len(old) == 2
    freed = []
    for step in (old, [last]):
        said = s.run(last, 'offer', s.home).split()
        assert said[0] == 'offer' and said[2:] == [p.name for p in step], said
        held = s.bodies()
        assert 'left 0' in s.run(last, 'clean', s.home) and not any(p.exists() for p in step)
        assert held - s.bodies() == int(said[1]), (held - s.bodies(), said)
        freed.append(int(said[1]) // MB)
        if step is old:
            assert 'clean True' in s.run(last, 'verify')
            s.run(last, 'remove')
        assert s.state() == s.first
    assert s.bodies() - start < MB
    return f'after two updates {freed[0]} MB are offered and come free, after the removal {freed[1]} MB, nothing is left'


def d4(root):
    s = Stand(root, 'edited_settings')
    old = s.pack('0.5.0')
    s.run(old, 'install')
    new = s.pack('0.5.1', {MODS + 'Large_P.pak'})       # the changed file is not even part of the update
    edit(s.game / INI)
    s.run(new, 'install')
    assert (s.game / INI).read_bytes()[-1:] == b'x', 'the change of the player is gone'
    assert not (s.game / '.komp/repair-backups').exists()
    s.run(new, 'remove')
    assert s.state() == s.first
    backup = [p for p in (s.game / '.komp/repair-backups').rglob('*') if p.is_file()]
    assert len(backup) == 1 and backup[0].read_bytes()[-1:] == b'x'
    return 'the update leaves the changed file where it is, the removal goes through and keeps it in repair-backups'


def d5(root):
    s = Stand(root, 'names')
    pack = s.pack('0.5.0')
    s.run(pack, 'install')
    small = s.game / SMALL
    body = small.read_bytes()
    small.unlink()
    small.mkdir()
    folder = refused(s, pack, 'verify')
    small.rmdir()
    small.write_bytes(body)
    saved = s.game / '.komp/originals' / (DATA + 'Stock.bsa')
    saved.rename(saved.with_suffix('.away'))
    original = refused(s, pack, 'verify')
    saved.with_suffix('.away').rename(saved)
    assert SMALL in folder and DATA + 'Stock.bsa' in original, (folder, original)
    assert 'clean True' in s.run(pack, 'verify')
    return f'{folder} · {original}'


class Io(ct.Structure):
    _fields_ = [(n, ct.c_uint64) for n in ('ops_read', 'ops_write', 'ops_other', 'read', 'written', 'other')]


def counted(stand, bundle, mode, app=None, timeout=170):
    """The bytes one process has read and written, asked from its handle after it has ended."""
    with (stand.home / 'io.log').open('wb') as log:
        p = sp.Popen([stand.root / 'host.exe', app or S['APP'], stand.root, bundle, mode], cwd=stand.home, env=stand.env, stdout=log, stderr=sp.STDOUT)
        try:
            code = p.wait(timeout)
        except sp.TimeoutExpired:
            p.kill()
            p.wait()
            raise
    assert code == 0, (mode, (stand.home / 'io.log').read_text('utf8', errors='replace')[-950:])
    io = Io()
    assert ct.windll.kernel32.GetProcessIoCounters(ct.c_void_p(int(p._handle)), ct.byref(io))
    return io.read / MB, io.written / MB


def d6(root):
    s = Stand(root, 'bytes')
    total = sum(size for size, _ in S['FILES'].values()) / MB
    old = s.pack('0.5.0')
    new = s.pack('0.5.1', {SMALL})
    text = []
    for bundle, mode, name in ((old, 'install', 'installation'), (new, 'install', 'update of 4 KB'), (new, 'verify', 'look at every file'), (new, 'remove', 'removal')):
        read, written = counted(s, bundle, mode)
        text.append(f'{name}: read {read:.0f} MB, {read / total:.1f} times the pack, written {written:.0f} MB')
    return f'pack of {total:.0f} MB · ' + ' · '.join(text)


CASES = {'D1': d1, 'D2': d2, 'D3': d3, 'D4': d4, 'D5': d5, 'D6': d6}


def main():
    failed = 0
    with tempfile.TemporaryDirectory(dir=K / '.work/tmp') as tmp:
        root = Path(tmp).resolve()
        sp.run([S['BUILD']['find_csc'](), '-nologo', '-langversion:latest', '-out:' + str(root / 'host.exe'), HOST], check=True, cwd=root)
        print(S['APP'].name, S['digest'](S['APP'])[:16], flush=True)

        def one(name):
            try:
                return name, 'as described', CASES[name](root)
            except Exception as ex:
                return name, 'OTHERWISE', repr(ex)[:900]
        with ThreadPoolExecutor(4) as pool:
            for name, verdict, text in pool.map(one, ARGS or list(CASES)):
                failed += verdict == 'OTHERWISE'
                print(name, verdict, '·', text, flush=True)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
