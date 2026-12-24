"""Doubts of the architecture review of 0.4.5, shown on the built launcher and not only read in its code.

    python -B -X utf8 testcases/tools/komp_arch045.py [launcher folder] [case ...]

A made-up game and small packs, the installer of the real EXE. Nothing of the installed game is read or written. D1 and D2 describe what the
launcher does TODAY, so a repaired launcher turns them red on purpose. D3 and D4 were repaired in 0.5.6, they describe the repair and are red on
0.5.5. All about the repair stands in komp056_settings.py.

D1  a power cut in the middle of an update, then one placed file is changed: is there a way back
D2  the receipt is damaged: is there a way on
D3  two updates and a removal: the older folders are offered with their size and go, bug 284
D4  the player has changed one settings file of the pack: update and removal go through, his file is kept, bug 283
[TESTED: 2026-12-24 · launcher 0.5.5 as it was, KUMM testcases/reports/2026-12-24_komp045_architecture.md, and 0.5.6,
testcases/reports/2026-12-24_launcher056_settings.md]
"""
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
               capture_output=True, text=True, encoding='cp866', errors='replace')   # the console of the host
    assert r.returncode, (mode, 'went through', r.stdout)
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
    back = [refused(s, new, 'recover') for _ in range(2)]
    after = refused(s, new, 'install'), refused(s, new, 'remove')
    assert pending.exists() and back[0] == back[1]
    return f'changed {placed[0]} · the way back, twice: {back[0]} · install: {after[0]} · removal: {after[1]}'


def d2(root):
    s = Stand(root, 'receipt')
    pack = s.pack('0.5.0')
    s.run(pack, 'install')
    receipt = s.game / '.komp/installation.json'
    whole = receipt.read_bytes()
    receipt.write_bytes(whole[:len(whole) // 2])
    said = refused(s, pack, 'install')
    receipt.rename(receipt.with_suffix('.damaged'))
    beside = refused(s, pack, 'install')
    # What is left to a player: the whole folder .komp goes, and the originals of the game with it.
    shutil.rmtree(s.game / '.komp')
    assert 'status installed' in s.run(pack, 'install')
    s.run(pack, 'remove')
    now = s.state()
    kept = [k for k in now if now[k] != s.first.get(k)]
    assert kept, 'the game is clean again'
    return f'install: {said} · without the receipt: {beside} · without .komp it installs, after a removal {kept} is still the file of the pack'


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


CASES = {'D1': d1, 'D2': d2, 'D3': d3, 'D4': d4}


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
