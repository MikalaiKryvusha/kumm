"""What a save of Oblivion Remastered remembers about the RECORDS of the game, not about single things in the world.

A console command or a mod that changes a creature's record (its essential mark, level, health) goes into the save and
comes back with every load, although no plugin says so. Bug 276 is such a case.

    python -B -X utf8 testcases/tools/komp_save_changes.py <save.sav> [CREA|NPC_|all] [form id, hexadecimal]
    python -B -X utf8 testcases/tools/komp_save_changes.py mortal <save.sav> <new file> <form id>...

The first form reads only. The second writes a NEW file in which these records lost the essential mark, and compares it
with the old one: nothing but one bit per record may differ. Putting it in the place of a save is left to the caller.

The outer file is Unreal's GVAS with one byte array of Oodle blocks (49 bytes of header each), inside it a second GVAS,
inside that the classic TES4SAVEGAME. Its change records are formid, type, flags, version, size, data; the offset of the
table of form ids and their number stand after the plugin list, a block of temporary effects with its own size lies
between. The start is found by walking: only the right start ends at that block after exactly this number.
Layout: UESP «Oblivion Mod:Save File Format», TESSaveLoadGame::SaveGame and TESActorBaseData::SaveGame of tes4decomp.
"""
import ctypes
from ctypes import c_int, c_size_t, c_void_p
import struct
import sys
from pathlib import Path

OODLE = Path("D:/work/ai_sandbox/_tools/retoc/oo2core_9_win64.dll")
TAG = 0x9E2A83C1
HEAD = 49
KRAKEN, LEVEL = 8, 4
KINDS = {0x23: "NPC_", 0x24: "CREA"}
FLAGS, HEALTH, ATTRIBUTES = 0x10, 0x4, 0x8
ESSENTIAL = 0x2


def oodle(name, *arguments):
    call = getattr(ctypes.CDLL(str(OODLE)), name)
    call.restype, call.argtypes = ctypes.c_ssize_t, arguments
    return call


def blocks(raw):
    """Where every Oodle block of the outer file stands: offset of its header, packed size, plain size."""
    mark = struct.pack("<I", TAG)
    at = raw.find(mark)
    while 0 <= at < len(raw) - HEAD and raw[at:at + 4] == mark:
        packed, plain, packed2, plain2 = struct.unpack_from("<4q", raw, at + 17)
        if (packed, plain) != (packed2, plain2):
            raise ValueError(f"block at {at} holds several parts, not known here")
        yield at, packed, plain
        at += HEAD + packed


def unpack(raw):
    """All Oodle blocks of the outer file, joined."""
    call = oodle("OodleLZ_Decompress", c_void_p, c_size_t, c_void_p, c_size_t, c_int, c_int, c_int, c_void_p, c_size_t, c_void_p, c_void_p, c_void_p, c_size_t, c_int)
    out = []
    for at, packed, plain in blocks(raw):
        part = ctypes.create_string_buffer(plain)
        body = raw[at + HEAD:at + HEAD + packed]
        if call(body, packed, part, plain, 1, 0, 0, None, 0, None, None, None, 0, 3) != plain:
            raise ValueError(f"block at {at} does not unpack")
        out.append(part.raw)
    return b"".join(out)


def pack(part):
    """One Oodle block as the game writes it: Kraken."""
    call = oodle("OodleLZ_Compress", c_int, c_void_p, c_size_t, c_void_p, c_int, c_void_p, c_void_p, c_void_p, c_void_p, c_size_t)
    room = ctypes.create_string_buffer(len(part) + 65536)
    size = call(KRAKEN, part, len(part), room, LEVEL, None, None, None, None, 0)
    if size <= 0:
        raise ValueError("Oodle did not pack")
    return room.raw[:size]


class Save:
    def __init__(self, path):
        whole = unpack(Path(path).read_bytes())
        self.base = whole.find(b"TES4SAVEGAME")
        if self.base < 0 or whole.find(b"TES4SAVEGAME", self.base + 1) > 0:
            raise ValueError("not exactly one TES4SAVEGAME inside")
        self.b = b = whole[self.base:]
        self.version = b[12], b[13]
        size = struct.unpack_from("<I", b, 34)[0]
        at = 38 + size
        count, at, self.plugins = b[at], at + 1, []
        for _ in range(count):
            n = b[at]
            self.plugins.append(b[at + 1:at + 1 + n].rstrip(b"\0").decode("cp1251", "replace"))
            at += 1 + n
        self.table, self.count = struct.unpack_from("<II", b, at)
        self.start = self.find_start(at + 8)

    def walk(self, at):
        """Change records from one offset, None behind the last one when everything fits."""
        n = 0
        while at < self.table and n < self.count:
            form, kind, flags, version, size = struct.unpack_from("<IBIBH", self.b, at)
            if version > 0x90 or kind > 0x80 or not form:
                return
            yield at, form, kind, flags, size
            at, n = at + 12 + size, n + 1
        if n == self.count and at + 4 <= self.table and at + 4 + struct.unpack_from("<I", self.b, at)[0] == self.table:
            yield None

    def find_start(self, at):
        while at < self.table:
            last = 0
            for last in self.walk(at):
                pass
            if last is None:
                return at
            at += 1
        raise ValueError("no start of the change records fits their number and the table")

    def changes(self):
        for row in self.walk(self.start):
            if row:
                at, form, kind, flags, size = row
                yield form, kind, flags, self.b[at + 12:at + 12 + size]

    def name(self, form):
        top = form >> 24
        return "created in the game" if top == 0xFF else self.plugins[top] if top < len(self.plugins) else "?"


def data_at(flags):
    """Where the actor's own data begin inside a record change."""
    return (4 if flags & 1 else 0) + (8 if flags & ATTRIBUTES else 0)


def base_data(flags, data):
    """The actor's own mark bits of a record change, or None when the save does not carry them."""
    at = data_at(flags)
    if not flags & FLAGS or len(data) < at + 16:
        return None
    bits, _, fatigue, _, level, low, high = struct.unpack_from("<IHHHhHH", data, at)
    return {"bits": bits, "essential": bool(bits & ESSENTIAL), "fatigue": fatigue, "level": level, "calc": (low, high)}


def mortal(source, target, forms):
    raw, save = Path(source).read_bytes(), Save(source)
    whole, spots = bytearray(unpack(raw)), []
    for row in save.walk(save.start):
        if row and row[1] in forms and row[2] in KINDS:
            at, form, _, flags, size = row
            known = base_data(flags, save.b[at + 12:at + 12 + size])
            if known and known["essential"]:
                spots.append(save.base + at + 12 + data_at(flags))
                whole[spots[-1]] &= ~ESSENTIAL
                print(f"{form:08X} bits {known['bits']:x} -> {known['bits'] & ~ESSENTIAL:x}")
    if not spots:
        raise SystemExit("none of these records carries the mark in this save, nothing written")
    spots.sort()
    first, out, plain_at, end = next(blocks(raw))[0], [], 0, 0
    for at, packed, plain in blocks(raw):
        end = at + HEAD + packed
        if any(plain_at <= x < plain_at + plain for x in spots):
            body = pack(bytes(whole[plain_at:plain_at + plain]))
            out.append(raw[at:at + 17] + struct.pack("<4q", len(body), plain, len(body), plain) + body)
        else:
            out.append(raw[at:end])
        plain_at += plain
    body, head = b"".join(out), bytearray(raw[:first])
    # The byte array names its length twice: its own counter, and with the counter's 4 bytes in the property tag.
    count, tag = first - 4, head.rindex(b"ArrayProperty\0") + 14
    old = struct.unpack_from("<I", head, count)[0]
    if old != end - first or struct.unpack_from("<I", head, tag)[0] != old + 4:
        raise ValueError("the lengths of the byte array are not where they were expected")
    struct.pack_into("<I", head, count, len(body))
    struct.pack_into("<I", head, tag, len(body) + 4)
    new = bytes(head) + body + raw[end:]
    was, now = unpack(raw), unpack(new)
    differ = [i for i in range(len(was)) if was[i] != now[i]] if len(was) == len(now) else []
    if differ != spots or any(was[i] ^ now[i] != ESSENTIAL for i in differ):
        raise ValueError("the new save differs in more than the marks, nothing written")
    Path(target).write_bytes(new)
    print(f"written {target}, {len(raw)} -> {len(new)} bytes, {len(differ)} bits changed in {len(was)} unpacked bytes")


def main(argv):
    if argv[0] == "mortal":
        if Path(argv[2]).exists():
            raise SystemExit("the new file exists already")
        return mortal(argv[1], argv[2], {int(x, 16) for x in argv[3:]})
    save = Save(argv[0])
    kind = argv[1] if len(argv) > 1 else "CREA"
    only = int(argv[2], 16) if len(argv) > 2 else None
    print(f"format {save.version}, plugins {len(save.plugins)}, change records {save.count}")
    shown = 0
    for form, number, flags, data in save.changes():
        word = KINDS.get(number, f"{number:02X}")
        if (kind == "all" or word == kind) and only in (None, form, form & 0xffffff):
            shown += 1
            print(f"{word} {form:08X} {save.name(form)} change {flags:08X} size {len(data)}", base_data(flags, data) if number in KINDS else "")
    print("shown", shown)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
