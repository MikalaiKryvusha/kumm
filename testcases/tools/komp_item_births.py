# Where weapons and armour of the stock world come from: counts over the plugin files of the game. Reads files only.
# Usage: python -X utf8 komp_item_births.py <Data folder> <plugin> ...
import struct
import sys
import zlib
from collections import Counter, defaultdict
from pathlib import Path

WANT = {b'WEAP', b'ARMO', b'LVLI', b'CONT', b'NPC_', b'CREA', b'REFR', b'SCPT', b'QUST', b'INFO'}


def records(data):
    # Groups are only headers here: their content follows directly, so one flat walk sees every record.
    at, end = 0, len(data)
    while at < end:
        kind, size, flags, form = struct.unpack_from('<4sIII', data, at)
        if kind == b'GRUP':
            at += 20
            continue
        if kind in WANT:
            body = data[at + 20:at + 20 + size]
            if flags & 0x40000:
                body = zlib.decompress(body[4:])
            yield kind, flags, form, body
        at += 20 + size


def fields(body):
    at, big = 0, None
    while at < len(body):
        kind, size = struct.unpack_from('<4sH', body, at)
        at += 6
        if kind == b'XXXX':
            big = struct.unpack_from('<I', body, at)[0]
            at += size
            continue
        if big is not None:
            size, big = big, None
        yield kind, body[at:at + size]
        at += size


def main():
    folder = Path(sys.argv[1])
    things, lists, holders, placed, texts = {}, {}, defaultdict(list), Counter(), Counter()
    for plugin in sys.argv[2:]:
        for kind, flags, form, body in records((folder / plugin).read_bytes()):
            got = list(fields(body))
            if kind in (b'WEAP', b'ARMO'):
                names = {k for k, _ in got}
                things[form] = (kind, bool(flags & 0x400), b'SCRI' in names, b'ENAM' in names, len(body))
            elif kind == b'LVLI':
                lists[form] = [struct.unpack_from('<I', v, 4)[0] for k, v in got if k == b'LVLO']
            elif kind in (b'CONT', b'NPC_', b'CREA'):
                holders[kind].append([struct.unpack_from('<Ii', v) for k, v in got if k == b'CNTO'])
            elif kind == b'REFR':
                placed[next(struct.unpack('<I', v)[0] for k, v in got if k == b'NAME')] += 1
            else:
                for k, v in got:
                    if k == b'SCRO':
                        texts[struct.unpack('<I', v)[0]] += 1

    leads = {}

    def gear(form, seen=()):
        # Does this list ever give a weapon or an armour?
        if form in things:
            return True
        if form in leads:
            return leads[form]
        if form not in lists or form in seen:
            return False
        answer = any(gear(x, seen + (form,)) for x in lists[form])
        leads[form] = answer
        return answer

    for kind in (b'WEAP', b'ARMO'):
        of = [v for v in things.values() if v[0] == kind]
        print(kind.decode(), 'records', len(of), '· quest', sum(v[1] for v in of), '· with script', sum(v[2] for v in of),
              '· enchanted', sum(v[3] for v in of), '· plain', sum(not v[3] for v in of), '· mean body', sum(v[4] for v in of) // len(of), 'bytes')
    named = {f for f in texts if f in things}
    print('named in a script, a quest or a talk:', len(named), 'of', len(things))
    print('lists', len(lists), '· lead to gear', sum(gear(f) for f in lists))
    for kind, all_of in holders.items():
        rolled = sum(any(gear(f) and f in lists for f, _ in rows) for rows in all_of)
        given = sum(any(f in things for f, _ in rows) for rows in all_of)
        print(kind.decode(), len(all_of), '· hold a list with gear', rolled, '· hold gear given by name', given)
    print('placed by hand in the world:', sum(n for f, n in placed.items() if f in things), 'references of', sum(f in things for f in placed), 'kinds',
          '· placed lists', sum(n for f, n in placed.items() if f in lists))


main()
