"""The native code behind a function Unreal knows by name: komp_exe_native.py <exe> <function name> ... [near:<another function of the class>]

The generated code keeps a table for each class, rows of two pointers: the name as plain text and the exec thunk that unpacks the parameters. The
tool finds the text, the rows that point at it and prints the thunk with the other names of the same table, so the class can be told.
`near:` keeps only the tables that hold this name too. Reads the file only. Then komp_exe_read.py <exe> <thunk> shows what it calls.
A second table holds the constructors of the functions, there the pointer stands BEFORE the name. Read as the first one it ends in a pointer to
data and is left out. A table can run on into the next class: the names are in alphabetical order inside one.
Known answer to compare with: GetTime near:SetReferencePosition gives one table, its first nine names are those objects.txt lists for ATMSubsystem.
"""
import mmap
import struct
import sys

f = open(sys.argv[1], "rb")
m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
pe = struct.unpack_from("<I", m, 0x3C)[0]
count, opt = struct.unpack_from("<H", m, pe + 6)[0], struct.unpack_from("<H", m, pe + 20)[0]
image = struct.unpack_from("<Q", m, pe + 24 + 24)[0]
heads = [pe + 24 + opt + 40 * i for i in range(count)]
sections = [(*struct.unpack_from("<III", m, h + 12), struct.unpack_from("<I", m, h + 36)[0]) for h in heads]   # address, size in the file, place in the file, kind


def rva(at):
    return next((at - raw + va for va, size, raw, _ in sections if raw <= at < raw + size), 0)


def off(address):
    return next((address - va + raw for va, size, raw, _ in sections if va <= address < va + size), None)


def code(address):
    return any(va <= address < va + size and kind & 0x20 for va, size, _, kind in sections)


def name_at(value):
    at = off(value - image) if value > image else None
    if at is None:
        return None
    end = m.find(b"\0", at, at + 90)
    text = m[at:end] if end > at else b""
    return text.decode("ascii") if text and all(48 <= c < 123 for c in text) else None


def table(at):
    """All rows around the row at this file offset."""
    while name_at(struct.unpack_from("<Q", m, at - 16)[0]):
        at -= 16
    rows = []
    while name := name_at(struct.unpack_from("<Q", m, at)[0]):
        rows.append((name, struct.unpack_from("<Q", m, at + 8)[0] - image))
        at += 16
    return rows


near = [a[5:] for a in sys.argv[2:] if a.startswith("near:")]
for word in (a for a in sys.argv[2:] if not a.startswith("near:")):
    at, text = -1, b"\0" + word.encode() + b"\0"
    while (at := m.find(text, at + 1)) >= 0:
        pointer, row = struct.pack("<Q", image + rva(at + 1)), -1
        while (row := m.find(pointer, row + 1)) >= 0:
            rows = table(row)
            if rows and all(code(t) for _, t in rows) and all(n in dict(rows) for n in near):
                print(f"{word}: thunk 0x{dict(rows)[word]:X}, table of {len(rows)}: " + ", ".join(f"{n} 0x{t:X}" for n, t in rows[:24]))
