# Find the exec thunk of a native UFUNCTION by its name (static, no game run).
# Usage: komp_native_func.py <exe> <FunctionName> ...
#
# UHT registers natives as an array of { const char* name; void (*exec)(...) }. The name's pointer inside .rdata is
# followed by the thunk, and the thunk calls the C++ function. Feed the printed RVA to komp_exe_read.py.
import mmap
import struct
import sys

f = open(sys.argv[1], 'rb')
m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
pe = struct.unpack_from('<I', m, 0x3c)[0]
count = struct.unpack_from('<H', m, pe + 6)[0]
opt = struct.unpack_from('<H', m, pe + 20)[0]
base = struct.unpack_from('<Q', m, pe + 24 + 24)[0]
secs = [struct.unpack_from('<IIII', m, pe + 24 + opt + i * 40 + 8) for i in range(count)]


def rva(o):
    for _, va, rs, ro in secs:
        if ro <= o < ro + rs:
            return va + o - ro
    raise ValueError(f'offset {o:#x} is outside every section')


def each(pattern):
    i = m.find(pattern)
    while i >= 0:
        yield i
        i = m.find(pattern, i + 1)


text_va, text_size = secs[0][1], secs[0][0]
for name in sys.argv[2:]:
    seen = set()
    for o in each(b'\0' + name.encode() + b'\0'):
        for p in each(struct.pack('<Q', base + rva(o + 1))):
            target = struct.unpack_from('<Q', m, p + 8)[0] - base
            if text_va <= target < text_va + text_size:
                seen.add(target)
    print(name, ' '.join(f'0x{t:x}' for t in sorted(seen)) or 'not found')
