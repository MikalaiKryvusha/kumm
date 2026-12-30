"""scripts.py PLUGIN [FORM or word ...]   records of a plugin: every script with its text, or a list of all records"""
import struct, sys, zlib
from pathlib import Path
DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
raw = (DATA/sys.argv[1]).read_bytes(); want = [w.lower() for w in sys.argv[2:]]
HEAD = struct.Struct("<4sIIII")
def fields(b):
    at = 0; big = 0
    while at + 6 <= len(b):
        t, n = struct.unpack_from("<4sH", b, at)
        if t == b"XXXX": big = struct.unpack_from("<I", b, at+6)[0]; at += 10; continue
        n = big or n; big = 0
        yield t.decode("latin1"), b[at+6:at+6+n]; at += 6+n
def walk(at, end):
    while at < end:
        t, n, fl, key, _ = HEAD.unpack_from(raw, at)
        if t == b"GRUP": yield from walk(at+20, at+n); at += n; continue
        b = raw[at+20:at+20+n]
        yield t.decode(), key, (zlib.decompress(b[4:]) if fl & 0x40000 else b); at += 20+n
z = bytes(1)
for t, key, b in walk(0, len(raw)):
    f = list(fields(b)); d = dict(f); name = d.get("EDID", b"").rstrip(z).decode("latin1")
    if t == "TES4": print("masters", [v.rstrip(z).decode() for k, v in f if k == "MAST"]); continue
    if not want: print(f"{key:08X} {t} {name}"); continue
    if any(w == f"{key:08x}" or w == f"{key & 0xffffff:06x}" or w in name.lower() for w in want):
        print(f"==== {key:08X} {t} {name}", {k: v.hex() for k, v in f if k in ("SCRI", "DATA", "NAME", "XESP") and len(v) <= 24})
        for k, v in f:
            if k == "SCTX": print(v.decode("cp1251", "replace").replace(chr(13), ""))
