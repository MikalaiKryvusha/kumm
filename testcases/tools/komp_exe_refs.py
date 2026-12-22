# Find who uses an address of the Oblivion Remastered executable. Companion of komp_exe_read.py, reads files only.
# Usage: komp_exe_refs.py <exe> refs <rva> ...            rip-relative operands and rel32 calls or jumps that land on a target
#        komp_exe_refs.py <exe> id <versionlib> <ID> ...  Address Library ID of CommonLibOB64 to RVA
#        komp_exe_refs.py <exe> text <part of a name> ... names inside the game and who uses them, the way to its own commands
# refs tests every byte position of the code, so a hit can sit inside an instruction. Confirm it with komp_exe_read.py.
import struct
import sys

import numpy as np

SPAN = 1 << 24


class Exe:
    def __init__(self, path):
        self.data = data = memoryview(np.memmap(path, np.uint8, 'r'))
        pe = struct.unpack_from('<I', data, 0x3c)[0]
        count, opt = struct.unpack_from('<H', data, pe + 6)[0], struct.unpack_from('<H', data, pe + 20)[0]
        self.sections, self.code = [], []
        for i in range(count):
            o = pe + 24 + opt + i * 40
            _, va, size, raw = struct.unpack_from('<IIII', data, o + 8)
            self.sections.append((va, size, raw))
            if struct.unpack_from('<I', data, o + 36)[0] & 0x20000000:  # executable
                self.code.append((va, size, raw))
        functions, length = struct.unpack_from('<II', data, pe + 24 + 112 + 3 * 8)
        self.functions = np.frombuffer(data, np.uint32, length // 12 * 3, self.offset(functions)).reshape(-1, 3)

    def offset(self, rva):
        for va, size, raw in self.sections:
            if va <= rva < va + size:
                return raw + rva - va
        raise ValueError(f'{rva:x} is not in the file')

    def offset_or_none(self, rva):
        try:
            return self.offset(rva)
        except ValueError:
            return None

    def function(self, rva):
        k = int(np.searchsorted(self.functions[:, 0], rva, 'right')) - 1
        return f'in {self.functions[k, 0]:x}' if k >= 0 and rva < self.functions[k, 1] else 'outside functions'

    def refs(self, targets):
        """Yield (target, place of the displacement, bytes of an immediate after it)."""
        want = np.array(sorted(targets), np.int64)
        whole = np.frombuffer(self.data, np.uint8)
        for va, size, raw in self.code:
            for start in range(0, size - 4, SPAN):
                n = min(SPAN, size - 4 - start)
                b = whole[raw + start:raw + start + n + 3].astype(np.uint32)
                rel = (b[:-3] | b[1:-2] << 8 | b[2:-1] << 16 | b[3:] << 24).astype(np.int32).astype(np.int64)
                end = np.arange(n, dtype=np.int64) + va + start + 4 + rel
                for tail in (0, 1, 2, 4):
                    for i in np.nonzero(np.isin(end + tail, want))[0]:
                        yield int(end[i]) + tail, int(i) + va + start, tail


def texts(exe, part):
    """Strings of one or two bytes per letter that contain the part: (rva, string)."""
    whole = bytes(exe.data) if len(exe.data) < SPAN else exe.data.obj.tobytes()
    for step, needle in ((1, part.encode('ascii')), (2, part.encode('utf-16-le'))):
        at = whole.find(needle)
        while at >= 0:
            start = at
            while at - start < 200 and whole[start - step:start] != bytes(step):
                start -= step
            for va, _, raw in exe.sections:
                if raw <= start and exe.offset_or_none(va + start - raw) == start:
                    yield va + start - raw, whole[start:start + 240].split(bytes(step))[0].decode('latin1').replace(chr(0), '')
                    break
            at = whole.find(needle, at + len(needle))


def main():
    if sys.argv[2] == 'id':
        library = open(sys.argv[3], 'rb').read()
        for x in sys.argv[4:]:
            print(x, hex(struct.unpack_from('<I', library, 96 + 4 * int(x))[0]))
        return
    exe = Exe(sys.argv[1])
    names = {}
    if sys.argv[2] == 'text':
        names = dict(row for part in sys.argv[3:] for row in texts(exe, part))
        for rva, name in sorted(names.items()):
            print(f'{rva:x} {name[:140]}')
        sys.argv[3:] = [f'{rva:x}' for rva in names]
    for target, place, tail in sorted(exe.refs(int(x, 16) for x in sys.argv[3:])):
        o = exe.offset(place)
        before = bytes(exe.data[o - 3:o])
        if before[2] in (0xe8, 0xe9) and not tail:
            kind = 'call' if before[2] == 0xe8 else 'jmp'
        elif before[2] & 0xc7 == 0x05:
            kind = 'ref ' + before.hex() + (f' imm{tail}' if tail else '')
        else:
            continue
        print(f'{target:x} <- {place:x} {kind} {exe.function(place)}')


if __name__ == '__main__':
    main()
