"""Read the shader library of a UE5 IoStore container without the game: groups, shaders, maps. Read only."""
import ctypes
import mmap
import os
import struct
import zlib
from pathlib import Path

OO = ctypes.CDLL('D:/work/ai_sandbox/_tools/retoc/oo2core_9_win64.dll')


def oodle(src, n):
    out = ctypes.create_string_buffer(n)
    r = OO.OodleLZ_Decompress(src, ctypes.c_int64(len(src)), out, ctypes.c_int64(n), 1, 0, 0,
                              None, ctypes.c_int64(0), None, None, None, ctypes.c_int64(0), 3)
    if r != n:
        raise ValueError(f'oodle {r} != {n}')
    return out.raw


class Container:
    def __init__(self, utoc):
        self.path = Path(utoc)
        t = self.path.read_bytes()
        assert t[:16] == b'-==--==--==--==-', 'magic'
        self.version = t[16]
        hs, n, m, _, names, namelen, self.bs, _, _ = struct.unpack_from('<9I', t, 20)
        # container id at 56, key guid at 64, flags at 80, seeds count at 84, partition size at 88, overflow at 96
        seeds, = struct.unpack_from('<I', t, 84)
        noperf, = struct.unpack_from('<I', t, 96)
        p = hs
        self.ids = [t[p + 12 * i:p + 12 * i + 12] for i in range(n)]
        p += 12 * n
        self.ol = [(int.from_bytes(t[p + 10 * i:p + 10 * i + 5], 'big'),
                    int.from_bytes(t[p + 10 * i + 5:p + 10 * i + 10], 'big')) for i in range(n)]
        p += 10 * n + 4 * seeds + 4 * noperf
        self.blocks = t[p:p + 12 * m]
        p += 12 * m
        self.methods = ['None'] + [t[p + namelen * i:p + namelen * (i + 1)].rstrip(bytes(1)).decode()
                                   for i in range(names)]
        self.index = {c: i for i, c in enumerate(self.ids)}
        ucas = self.path.with_suffix('.ucas')
        self.fd = open(ucas, 'rb')
        self.mm = mmap.mmap(self.fd.fileno(), 0, access=mmap.ACCESS_READ) if os.path.getsize(ucas) else b''

    def read(self, i):
        off, ln = self.ol[i]
        if not ln:
            return b''
        a, b = off // self.bs, (off + ln - 1) // self.bs
        out = []
        for k in range(a, b + 1):
            e = self.blocks[12 * k:12 * k + 12]
            o = int.from_bytes(e[:5], 'little')
            c = int.from_bytes(e[5:8], 'little')
            u = int.from_bytes(e[8:11], 'little')
            raw = self.mm[o:o + c]
            how = self.methods[e[11]].lower()
            out.append(raw if how == 'none' else zlib.decompress(raw) if how == 'zlib' else oodle(raw, u))
        d = b''.join(out)
        s = off - a * self.bs
        return d[s:s + ln]

    def of_type(self, kind):
        return [i for i, c in enumerate(self.ids) if c[11] == kind]


class Library:
    """FIoStoreShaderCodeArchiveHeader."""

    def __init__(self, b):
        self.version, = struct.unpack_from('<I', b)
        p = 4

        def arr(size):
            nonlocal p
            n, = struct.unpack_from('<I', b, p)
            p += 4
            d = b[p:p + n * size]
            p += n * size
            return n, d
        n, d = arr(20)
        self.maps = [d[20 * i:20 * i + 20] for i in range(n)]
        n, d = arr(20)
        self.shaders = [d[20 * i:20 * i + 20] for i in range(n)]
        n, d = arr(12)
        self.groupids = [d[12 * i:12 * i + 12] for i in range(n)]
        n, d = arr(8)
        self.mapentries = [struct.unpack_from('<2I', d, 8 * i) for i in range(n)]
        n, d = arr(8)
        self.entries = []
        for i in range(n):
            v, = struct.unpack_from('<Q', d, 8 * i)
            self.entries.append((v & 15, (v >> 4) & 0x3fffffff, v >> 34))
        n, d = arr(16)
        self.groups = [struct.unpack_from('<4I', d, 16 * i) for i in range(n)]
        n, d = arr(4)
        self.indices = struct.unpack(f'<{n}I', d)
        self.end = p
        self.size = len(b)
