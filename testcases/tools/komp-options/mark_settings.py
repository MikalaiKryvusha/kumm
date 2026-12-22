"""mark_settings.py <old Save_Settings.sav> <new folder>: English text, first person view 84.50 as a marker, frame limit 240. Checks the map size field."""
import struct
import sys
from pathlib import Path

b = bytearray(Path(sys.argv[1]).read_bytes())
at = b.index(b"SavedSettings\0")
tag = b.index(b"MapProperty\0", at) + 12
size, = struct.unpack_from("<i", b, tag)
print("map size field", size, "at", tag)


def fstring(text):
    raw = text.encode() + b"\0"
    return struct.pack("<i", len(raw)) + raw


def swap(key, old, new):
    i = b.index(fstring(key)) + len(fstring(key))
    assert b[i:i + len(fstring(old))] == fstring(old), (key, bytes(b[i:i + 16]))
    b[i:i + len(fstring(old))] = fstring(new)
    return len(fstring(new)) - len(fstring(old))


# Where does the map end? The size counts from the end of its tag: inner types, a flag byte.
body = b.index(b"StrProperty\0", tag)
body = b.index(b"StrProperty\0", body + 12) + 12 + 1
print("map body", body, "ends", body + size, "of", len(b), "tail", bytes(b[body + size:body + size + 24]))
grown = swap("Altar.GraphicsOptions.FrameRateLimit", sys.argv[3], "240") + swap("Altar.FirstPersonFOV", "85.50", "84.50")
struct.pack_into("<i", b, tag, size + grown)
i = b.index(b"culture=")
j = b.index(b"ru\0", i)
assert j - i < 64
b[j:j + 2] = b"en"
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
(out / "Save_Settings.sav").write_bytes(b)
print("written", len(b), "grown", grown)
