"""Bug 280, a Russian letter crashes the game: the repair in KrinikOblivionRussianNames.dll tested on the game's own code, without the game.

  1. Our library on a private copy of the code: 21 places changed by one byte each, any other byte refused without a change, a second call and a place
     that mod 5884 has repaired already are accepted.
  2. Every lookup alone in Unicorn, 256 characters: before, 0x80 and up read in front of the glyph table, after, each reads its own glyph, 0 to 0x7F as before.
  3. The loop that measures and breaks lines, the place of both crashes, on whole lines of text with a font table made here and NOTHING mapped in front
     of it. Before: a Russian line dies at exe+68E3BD1, the address of our two crash records. After: it is broken where its widths say. English is the same.
  4. With --other <RemasteredCrashFixes.dll of 5884>: do its guards find their places in our game file. The rules were read from its machine code (functions
     FC70, 102E0, 10EA0, 191D0 of version 1.2.1) and are written again here, the library is never run.
  5. Does another library name one of the places. A number found is a hint to read, no proof: a library that searches by a pattern is not seen.
Not covered: whether the text looks right in the game.

Usage: PYTHONPATH=.work/poison255/python python -B -X utf8 komp_font280.py <folder with our library and fixture.dll> [--other <dll>] [<more libraries> ...]
[TESTED: 2026-12-23 · all parts pass, part 3 dies on the untouched code as the game did · testcases/reports/2026-12-23_komp_font280.md]
"""
import bisect
import ctypes as ct
import hashlib
from pathlib import Path
import re
import struct
import sys

import capstone
from unicorn import Uc, UcError, UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64
from unicorn import x86_const as X

WIN = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
EXE = WIN / "OblivionRemastered-Win64-Shipping.exe"
GLYPH, EXPECTED, MISSED = 0x38, 20, 0x68E1D6D  # the 21st place, which 5884 passes by
CRASH = 0x68E3BD1
b = EXE.read_bytes()
pe = struct.unpack_from("<I", b, 0x3C)[0]
count, opt = struct.unpack_from("<H", b, pe + 6)[0], struct.unpack_from("<H", b, pe + 20)[0]
rows = [struct.unpack_from("<IIII", b, pe + 24 + opt + 40 * i + 8) for i in range(count)]
TEXT, TEXT_SIZE, TEXT_RAW = rows[0][1], rows[0][0], rows[0][3]
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
at, size = struct.unpack_from("<II", b, pe + 24 + 112 + 3 * 8)


def raw(address):
    return next(r + address - v for _, v, n, r in rows if v <= address < v + n)


FUNCS = [struct.unpack_from("<II", b, raw(at) + 12 * i) for i in range(size // 12)]
STARTS = [f[0] for f in FUNCS]


def home(address):
    return FUNCS[bisect.bisect_right(STARTS, address) - 1]


def get(address, n):
    return b[raw(address):raw(address) + n]


def places(code=None):
    """The rule of the library: REX.W movsx r64, r/m8 · imul of the same register by 0x38 · within the next bytes a displacement of a glyph field.
    Returns (all signed characters times 0x38, those of them the library takes)."""
    text, wide, taken = code or b[TEXT_RAW:TEXT_RAW + TEXT_SIZE], [], []
    for m in re.finditer(rb"[\x48-\x4f]\x0f\xbe", text):
        s = m.start()
        rex, modrm = text[s], text[s + 3]
        mod, rm = modrm >> 6, modrm & 7
        length = 4
        if mod != 3:
            if rm == 4:
                length = 9 if mod == 0 and text[s + 4] & 7 == 5 else 5
            elif rm == 5 and mod == 0:
                length = 8
            length += {0: 0, 1: 1, 2: 4}[mod]
        n = s + length
        if text[n] & 0xF0 != 0x40 or text[n + 1] != 0x6B or text[n + 2] & 0xC0 != 0xC0 or text[n + 3] != GLYPH:
            continue
        if (rex >> 2 & 1) << 3 | modrm >> 3 & 7 != (text[n] & 1) << 3 | text[n + 2] & 7:
            continue
        wide.append(TEXT + s)
        fields = {0x28 + bit for bit in range(53) if 0x11111000000001 >> bit & 1}
        if any(text[i] in fields and text[i + 1:i + 4] == b"\1\0\0" for i in range(n + 4, s + length + 0x60)):
            taken.append(TEXT + s)
    return wide, taken


def hits(pattern):
    rx = b"".join(b"." if x is None else re.escape(bytes([x])) for x in pattern)
    return [TEXT + m.start() for m in re.finditer(b"(?=" + rx + b")", b[TEXT_RAW:TEXT_RAW + TEXT_SIZE], re.S)]


def pattern(library, *addresses):
    """The numbers of a pattern as the library keeps them: 32 bits each, -1 is any byte."""
    out = []
    for address, n in addresses:
        out += [None if v < 0 else v for v in struct.unpack_from(f"<{n}i", library, address)]
    return out


REG = {n: getattr(X, "UC_X86_REG_" + n) for n in "RAX RCX RDX RBX RSP RBP RSI RDI R8 R9 R10 R11 R12 R13 R14 R15".split()}
ORDER = "RAX RCX RDX RBX RSP RBP RSI RDI R8 R9 R10 R11 R12 R13 R14 R15".split()
LOW, HIGH = 0x68DD000, 0x68E5000  # the code of the fonts
CODE, DATA = 0x10000, 0x200000


def lookup(body, char):
    """The character through movsx or movzx up to the imul by 0x38, whatever stands between them."""
    parts = list(md.disasm(body, CODE))
    first, last = parts[0], next(i for i, x in enumerate(parts) if x.mnemonic == "imul")
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    mu.mem_map(CODE, 0x1000)
    mu.mem_map(DATA, 0x2000)
    mu.mem_write(CODE, body)
    rex, modrm = body[0], body[3]
    if modrm >> 6 == 3:
        mu.reg_write(REG[ORDER[(rex & 1) << 3 | modrm & 7]], 0xABCDEF00 | char)
    else:
        if modrm & 7 == 4:
            mu.reg_write(REG[ORDER[(rex >> 1 & 1) << 3 | body[4] >> 3 & 7]], 0)
        base = body[4] & 7 if modrm & 7 == 4 else modrm & 7
        mu.reg_write(REG[ORDER[(rex & 1) << 3 | base]], DATA + 0x800)
        mu.mem_write(DATA + 0x800 + (struct.unpack_from("<b", body, first.size - 1)[0] if modrm >> 6 == 1 else 0), bytes([char]))
    end = parts[last]
    mu.emu_start(CODE, end.address + end.size)
    at = end.address - CODE
    value = mu.reg_read(REG[ORDER[(body[at] >> 2 & 1) << 3 | body[at + 2] >> 3 & 7]])
    return value - (1 << 64) if value >> 63 else value


def broken(code, text, limit, widths):
    """exe+68E3AB0, the loop that measures a line and breaks it, on code. Returns (the text with its breaks, the width of each line), or the address
    of the command that read where nothing is. Mocks: the growing buffer, the list of the lines, memmove."""
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    mu.mem_map(LOW, HIGH - LOW)
    mu.mem_write(LOW, code)
    stubs = {0x11D8A20: "grow", 0x68DED10: "line", 0x6BFC45E: "move"}
    for a in stubs:
        if not LOW <= a < HIGH:
            mu.mem_map(a & ~4095, 4096)
        mu.mem_write(a, b"\xc3")
    TABLE, FONT, PARAMS, SOURCE, OUT, STACK = 0x400000, 0x500000, 0x510000, 0x520000, 0x530000, 0x608000  # nothing below TABLE
    for a, n in ((TABLE, 0x4000), (FONT, 0x1000), (PARAMS, 0x1000), (SOURCE, 0x4000), (OUT, 0x4000), (STACK - 0x8000, 0x10000)):
        mu.mem_map(a, n)
    mu.mem_write(TABLE, struct.pack("<f", 20.0))
    for i, w in enumerate(widths):
        mu.mem_write(TABLE + i * GLYPH + 0x14C, struct.pack("<f", 0.0))
        mu.mem_write(TABLE + i * GLYPH + 0x158, struct.pack("<f", float(w)))
    mu.mem_write(FONT + 0x68, struct.pack("<Q", TABLE))
    mu.mem_write(PARAMS + 0x10, struct.pack("<i", limit))
    mu.mem_write(PARAMS + 0x24, b"\n")
    mu.mem_write(SOURCE, text + b"\0")
    lines = []

    def service(u, at, size, _):
        if at in stubs:
            if stubs[at] == "grow":
                u.reg_write(X.UC_X86_REG_RAX, u.reg_read(X.UC_X86_REG_RCX))
            elif stubs[at] == "line":
                lines.append(u.reg_read(X.UC_X86_REG_RDX) & 0xFFFFFFFF)
            else:
                to, start, n = (u.reg_read(r) for r in (X.UC_X86_REG_RCX, X.UC_X86_REG_RDX, X.UC_X86_REG_R8))
                u.mem_write(to, bytes(u.mem_read(start, n)))
    mu.hook_add(UC_HOOK_CODE, service)
    # The state of the function at the head of its loop, by its own code from 68E3A6E to 68E3AAA.
    for name, value in dict(RAX=0, RSI=SOURCE, RBX=0, RDI=0, R12=0x3000, R13=0, R14=OUT, R15=3, RBP=4, RSP=STACK).items():
        mu.reg_write(REG[name], value)
    frame = {0x20: 0, 0x24: 0, 0x28: 0, 0x2C: 1, 0x30: 0, 0x40: 0, 0x50: 0, 0x70: 0, 0x88: 0}
    for a, value in frame.items():
        mu.mem_write(STACK + a, struct.pack("<i", value))
    for a, value in {0x38: 0x3000, 0x48: 1, 0x58: len(text), 0x60: FONT, 0x68: SOURCE, 0x78: 0, 0x80: PARAMS}.items():
        mu.mem_write(STACK + a, struct.pack("<Q", value))
    try:
        mu.emu_start(0x68E3AB0, 0x68E3F9C, count=2_000_000)
    except UcError:
        return mu.reg_read(X.UC_X86_REG_RIP)
    assert mu.reg_read(X.UC_X86_REG_RIP) == 0x68E3F9C, "the loop did not end"
    return bytes(mu.mem_read(OUT, mu.reg_read(X.UC_X86_REG_RDI))), lines


def twin(stock, text, limit, widths):
    """What the loop has to give: the same line with every byte from 0x80 up replaced by an unused plain letter of the same width, on the untouched code."""
    free = [c for c in b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!#$%&()*+,./:;<=>?@[]^_{|}" if c not in text]
    stand = dict(zip(sorted({c for c in text if c > 127}), free, strict=False))
    assert len(stand) == len({c for c in text if c > 127}), "not enough plain letters"
    other = list(widths)
    for high, plain in stand.items():
        other[plain] = widths[high]
    got, lines = broken(stock, bytes(stand.get(c, c) for c in text), limit, other)
    back = {plain: high for high, plain in stand.items()}
    return bytes(back.get(c, c) for c in got), lines


def ours(folder):
    """Part 1. Returns the code of the fonts as our library leaves it."""
    fixture = ct.CDLL(str(folder / "fixture.dll"))
    fixture.testLetters.argtypes, fixture.testLetters.restype = [ct.c_void_p], ct.c_bool
    shipped = ct.CDLL(str(folder / "KrinikOblivionRussianNames.dll"))
    assert not hasattr(shipped, "testLetters"), "test entry in the shipped library"
    assert shipped.glyph(None) == 0 == shipped.repair(None), "the library takes another program for the game"
    stock = get(LOW, HIGH - LOW)
    image = ct.create_string_buffer(HIGH)
    all21 = sorted([*places()[1], MISSED])

    def fresh():
        image[LOW:HIGH] = stock

    def changed():
        now = image[LOW:HIGH]
        return [LOW + i for i in range(HIGH - LOW) if now[i] != stock[i]]
    refused = 0
    for p in all21:
        for i in range(24):
            fresh()
            image[p + i] = bytes([image[p + i][0] ^ 0xFF])
            assert not fixture.testLetters(image) and changed() == [p + i], hex(p + i)
            refused += 1
    fresh()
    assert fixture.testLetters(image) and changed() == [p + 2 for p in all21]
    assert all(image[p + 2] == b"\xb6" for p in all21)
    assert fixture.testLetters(image) and changed() == [p + 2 for p in all21], "second call"
    done = image[LOW:HIGH]
    fresh()
    for p in all21:
        if p != MISSED:
            image[p + 2] = b"\xb6"
    assert fixture.testLetters(image) and image[LOW:HIGH] == done, "after 5884"
    print(f"library: 21 places, one byte each, {refused} altered bytes refused without a change, second call and 5884 before it accepted")
    for p in all21:
        was, now = stock[p - LOW:p - LOW + 24], done[p - LOW:p - LOW + 24]
        for char in range(256):
            assert lookup(was, char) == (char - 256 if char > 127 else char) * GLYPH, f"{p:X} before, character {char}"
            assert lookup(now, char) == char * GLYPH, f"{p:X} after, character {char}"
    print("lookups: 21 × 256 characters, after the repair each reads its own glyph")
    return stock, done


def lines(stock, done):
    """Part 3."""
    widths = [6 + i * 7 % 9 for i in range(256)]
    english = ["Weynon Priory", "The Emperor's amulet must be brought to Jauffre at once, he alone knows where the last of the blood lives.", "a", ""]
    russian = ["Криник", "Я", "Амулет императора нужно сразу отнести Джоффри, он один знает, где живёт последний из этой крови.", "Ёж — №1 «ой»", "Paralysis °2"]
    for limit in (60, 200, 10 ** 6):
        for line in english + russian:
            text = line.encode("utf8")
            want, was, now = twin(stock, text, limit, widths), broken(stock, text, limit, widths), broken(done, text, limit, widths)
            assert now == want, (limit, line, now, want)
            assert was == (want if line in english else CRASH), (limit, line, was)
    print(f"lines: {len(english)} English the same before and after, {len(russian)} with letters from 0x80 up die at exe+{CRASH:X} before and are broken right after, limits 60, 200 and none")


def other(path):
    """Part 4."""
    import pefile
    lib = bytes(pefile.PE(str(path)).get_memory_mapped_image())
    assert struct.unpack_from("<I", b, pe + 8)[0] == 0xF19077A4, "another stamp: three guards would stay off"
    wide, taken = places()
    assert len(taken) == EXPECTED and MISSED not in taken
    textures = {0x249B6B0: "4056574156 4883EC20488DB9", 0x24A9260: "48895C241048896C24185741", 0x24A7E40: "405355565741544155415641574883EC",
                0x24A8C40: "48895C241848896C242041564883EC20", 0x249D730: "48894C240857415441574883"}
    for place, want in textures.items():
        want = bytes.fromhex(want.replace(" ", ""))
        assert get(place, len(want)) == want, f"texture callbacks {place:X}"
    assert get(0x41B1E00, 26) == lib[0x6ABD8:0x6ABD8 + 15] + lib[0x6ABE8:0x6ABE8 + 11], "navmesh search"
    getter = get(0x674B050, 8)
    assert getter[:3] == b"\x48\x8b\x05" and getter[7] == 0xC3, "effect manager"
    loop = hits(pattern(lib, (0x6B1C0, 33)))
    assert len(loop) == 1, "main loop"
    print(f"5884 {hashlib.sha256(path.read_bytes()).hexdigest()[:16]}: fonts {EXPECTED} of {EXPECTED}, textures 5 of 5, path search, effects, main loop at {loop[0]:X}")
    return {**{p: "texture callbacks" for p in textures}, 0x41B1E00: "path search", loop[0]: "main loop of the effects"}


if __name__ == "__main__":
    args = sys.argv[1:]
    foreign = Path(args.pop(args.index("--other") + 1)) if "--other" in args else None
    args = [a for a in args if a != "--other"]
    stock, done = ours(Path(args[0]).resolve())
    lines(stock, done)
    owned = {p + 2: "font glyphs" for p in (*places()[1], MISSED)}
    if foreign:
        owned |= other(foreign)
    names, found = [*WIN.rglob("*.dll"), *map(Path, args[1:])], {}
    for file in names:
        if file.stat().st_size < 60_000_000 and file.name != "KrinikOblivionRussianNames.dll":
            body = file.read_bytes()
            for place, guard in owned.items():
                for number in {place, home(place)[0]}:
                    if struct.pack("<I", number) in body:
                        found.setdefault(f"{file.name}, {len(body) >> 10} KB", set()).add(f"{guard} {number:X}")
    print(f"{len(names)} libraries read,", "places named by:" if found else "none names a place")
    for name, what in sorted(found.items()):
        print("  ", name, sorted(what))
    print("PASS")
