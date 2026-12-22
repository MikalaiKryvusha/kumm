# Who reads or writes one kind of item data (ExtraDataList entry) in the Oblivion Remastered executable. Reads files only.
# Usage: komp_extra_users.py <exe> <type hex> ...   types: CommonLibOB64 RE/E/EXTRA_DATA_TYPE.h, 2d is TimeLeft, 2e Charge, 2f Soul
# Finds "mov dl, <type>" followed by a call or jump within 12 bytes (get 6617370, remove 661d130) and the constructor
# "mov byte ptr [rcx+8], <type>". Then lists the callers of every small function found. Checked on 1.512.105.0, 22 December 2026.
import re
import sys

from komp_exe_refs import Exe


def main():
    exe = Exe(sys.argv[1])
    for kind in (int(x, 16) for x in sys.argv[2:]):
        found = {}
        for va, size, raw in exe.code:
            blob = bytes(exe.data[raw:raw + size])
            for hit in re.finditer(b'[\xb2]' + re.escape(bytes([kind])) + b'(?s:.{0,9}?)[\xe8\xe9]', blob):
                call = va + hit.end()
                target = call + 4 + int.from_bytes(blob[hit.end():hit.end() + 4], 'little', signed=True)
                if target in (0x6617370, 0x661d130):
                    found[va + hit.start()] = {0x6617370: 'get', 0x661d130: 'remove'}[target]
            for hit in re.finditer(re.escape(b'\xc6\x41\x08' + bytes([kind])), blob):
                found[va + hit.start()] = 'construct'
        starts = {}
        for place, what in sorted(found.items()):
            where = exe.function(place)
            # Leaf functions have no unwind record: they start after the padding.
            start = int(where[3:], 16) if where.startswith('in ') else place
            if where == 'outside functions':
                while exe.data[exe.offset(start - 1)] != 0xcc:
                    start -= 1
            starts.setdefault(start, []).append(f'{what} at {place:x}')
        print(f'== type {kind:#x}')
        callers = {}
        for target, place, tail in exe.refs(starts):
            if exe.data[exe.offset(place) - 1] in (0xe8, 0xe9) and not tail:
                callers.setdefault(target, []).append(f'{place - 1:x} {exe.function(place)}')
        for start, uses in sorted(starts.items()):
            print(f'{start:x}: {", ".join(uses)} · callers {len(callers.get(start, []))}: {"; ".join(sorted(callers.get(start, []))[:14])}')


if __name__ == '__main__':
    main()
