"""Check player mesh observations collected inside the 1.512.105.0 stand."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])


def read(key):
    lines = [s for s in (root/(key+'.txt')).read_text('utf8').splitlines() if s.strip()]
    strength, count = map(int, re.fullmatch(r'OK strength=(\d+) meshes=(\d+)', lines[0]).groups())
    assert len(lines) == count+1, key
    return strength, lines[1:]


def coverage(key, *expected):
    strength, rows = read(key)
    assert strength > 0, key
    for part in expected:
        assert any(part in row for row in rows), (key, part)
    missing = [row for row in rows if not row.endswith(' 0.0000/1.1000')]
    assert not missing, (key, missing)
    print(key, strength, len(rows), 'covered')


if __name__ == '__main__':
    assert any('Shield' in line and line.endswith(' -') for line in read('late4_seen')[1])
    assert any('Staff' in line and line.endswith(' -') for line in read('lateStaff5_seen')[1])
    coverage('bow7_seen', 'Iron_Bow', 'ArrowMesh_5', 'Helmet', 'Cuirass', 'Boots', 'Greaves', 'Gauntlets')
    coverage('late7_seen', 'Shield', 'LongSword', 'Scabbard', 'Helmet')
    coverage('shield7', 'Shield')
    for key in ('newStaff7', 'stableStaff7', 'return7'):
        coverage(key, 'Staff01', 'Gold_Amulet')
    coverage('hands7', 'First Person Skeletal Mesh', 'Staff01')
    # Build 6 had matching scalar values but no native effect on the visible shield.
    for key, target in [('shield_detail7', 'Iron_Shield'), ('staff_detail7', 'Staff01')]:
        states = (root/(key+'.txt')).read_text('utf8')
        assert re.search(target + r'_C_\d+ Default__BP_effectChameleon_C', states), states
    strength, rows = read('end7')
    assert not strength and all(row.endswith(' -') for row in rows)
    inventory = (root/'inventory.txt').read_text('utf8')
    for name in ('Посох огня','Золотой амулет','Золотое кольцо','Серебряное кольцо'):
        assert ':1:'+name in inventory, name
    print('PASS native forms, expiry and inventory. Inspect the recorded pixels separately.')
