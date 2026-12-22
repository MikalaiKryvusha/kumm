# Offsets of VOblivionInitialSettings properties and the native getters that read them (static, no game run).
# Usage: komp_settings_offsets.py <exe> <name,name,...>
#
# UHT keeps one record per property: name pointer, notify pointer, flags, ..., offset inside the object. A getter of
# the pairing layer reads [settings + offset], so an offset names the getter seen in a disassembly.
import mmap
import re
import struct
import sys

f = open(sys.argv[1], 'rb')
m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
pe = struct.unpack_from('<I', m, 0x3c)[0]
count = struct.unpack_from('<H', m, pe + 6)[0]
opt = struct.unpack_from('<H', m, pe + 20)[0]
base = struct.unpack_from('<Q', m, pe + 24 + 24)[0]
secs = []
for i in range(count):
    vs, va, rs, ro = struct.unpack_from('<IIII', m, pe + 24 + opt + i * 40 + 8)
    secs.append((bytes(m[pe + 24 + opt + i * 40:pe + 32 + opt + i * 40]).rstrip(b'\0'), va, vs, ro, rs))


def rva(o):
    return next((va + o - ro for _, va, _, ro, rs in secs if ro <= o < ro + rs), None)


def each(pattern):
    i = m.find(pattern)
    while i >= 0:
        yield i
        i = m.find(pattern, i + 1)


# The getters of 1.512.105.0 end in: mov rax, [rbx+110h]; movss xmm0, [rax+disp32]; add rsp, 20h; pop rbx; ret
GETTER = re.compile(rb'\x48\x8b\x83\x10\x01\x00\x00\xf3\x0f\x10\x80(....)\x48\x83\xc4\x20\x5b\xc3', re.S)
text = next(s for s in secs if s[0] == b'.text')
getters = {}
for hit in GETTER.finditer(m, text[3], text[3] + text[4]):
    getters.setdefault(struct.unpack('<I', hit[1])[0], []).append(rva(hit.start()) - 0x20)

for name in sys.argv[2].split(','):
    rows = []
    for o in each(b'\0' + name.encode() + b'\0'):
        for p in each(struct.pack('<Q', base + rva(o + 1))):
            # name*, notify*, u64 flags, u32 kind, u32 object flags, setter*, getter*, u16 dim, u16 offset
            rows.append(struct.unpack_from('<HH', m, p + 48)[1])
    for offset in sorted(set(rows)):
        print(f'{name:38} +0x{offset:03x} getter', ' '.join(f'0x{g:x}' for g in getters.get(offset, [])) or '-')
    if not rows:
        print(f'{name:38} not found')
