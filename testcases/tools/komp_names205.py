"""Replay the game's own load notification on save names, with and without KrinikOblivionRussianNames.dll.

Runs the pinned handler exe+0x4768BF0 and both real FString constructors in Unicorn. Only the save system getter,
the array allocator, free and the final handler exe+0x48C4C80 are mocks: the last one records the name it receives.
Usage: python komp_names205.py <folder with the production DLL and fixture.dll>
"""
import ctypes as ct
from pathlib import Path
import struct
import sys

import pefile
from unicorn import Uc, UcError, UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64
from unicorn.x86_const import (UC_X86_REG_RAX as AX, UC_X86_REG_RCX as CX, UC_X86_REG_RDX as DX,
                               UC_X86_REG_RSP as SP)

work = Path(sys.argv[1]).resolve()
game = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64")
pe = pefile.PE(str(game/"OblivionRemastered-Win64-Shipping.exe"), fast_load=True)
HANDLER, HANDLER_END = 0x4768bf0, 0x4768c95
CODE = [(0xd80000, 0xe30000), (0x4768000, 0x4769000)]
DATA = [(0x6d90000, 0x7000000), (0x8fd5000, 0x8fd6000)]
SAVES, RESIZE, FREE, LOADED = 0x48ba920, 0xde68c0, 0xe26500, 0x48c4c80
STRDEL = 0xd989c0

fixture = ct.CDLL(str(work/"fixture.dll"))
fixture.testCopy.argtypes = [ct.c_void_p]
fixture.testCopy.restype = ct.c_bool
shipped = ct.CDLL(str(work/"KrinikOblivionRussianNames.dll"))
assert not hasattr(shipped, "testCopy"), "test entry in the shipped DLL"
# The entry Lua calls. This process is not the game, so it has to answer with no result.
assert shipped.repair(None) == 0, "the library takes another program for the game"


def fresh():
    image = ct.create_string_buffer(0x4769000)
    for a, b in CODE:
        image[a:b] = pe.get_data(a, b - a)
    return image


def changed(image):
    out = []
    for a, b in CODE:
        now, was = image[a:b], pe.get_data(a, b - a)
        out += [a + i for i in range(b - a) if now[i] != was[i]]
    return out


# Refusal leaves the code untouched. Each guarded region and the call itself are broken in turn.
for spot in (0x4768bfa, 0x4768c19, 0x4768c1a, 0x4768c94, 0xddb020, 0xddb0c8):
    image = fresh()
    image[spot] = bytes([image[spot][0] ^ 0xff])
    assert not fixture.testCopy(image) and changed(image) == [spot], hex(spot)
# The loader's hook on the first five bytes is accepted and survives.
image = fresh()
image[HANDLER:HANDLER+5] = b"\xe9\x0b\x86\x88\xfb"
assert fixture.testCopy(image) and image[HANDLER:HANDLER+5] == b"\xe9\x0b\x86\x88\xfb"
image = fresh()
assert fixture.testCopy(image)
touched = changed(image)
assert touched and set(touched) <= set(range(0x4768c1a, 0x4768c1e)), touched
# UE4SS runs the script again when it reloads its mods: done already, nothing written, and a damaged handler is still refused.
assert fixture.testCopy(image) and changed(image) == touched
image[0x4768c94] = bytes([image[0x4768c94][0] ^ 0xff])
assert not fixture.testCopy(image)
image[0x4768c94] = bytes([image[0x4768c94][0] ^ 0xff])
print("install: refusals", 7, "hooked prologue ok, second call harmless, bytes changed", [hex(x) for x in touched])
patched = image


def run(name, source):
    """Return the text the save system receives for a std::string holding name in UTF-8."""
    cpu = Uc(UC_ARCH_X86, UC_MODE_64)
    for a, b in CODE:
        cpu.mem_map(a, b - a)
        cpu.mem_write(a, source[a:b] if source is not None else pe.get_data(a, b - a))
    for a, b in DATA:
        cpu.mem_map(a, b - a)
        cpu.mem_write(a, pe.get_data(a, b - a))
    for service in (SAVES, LOADED):
        cpu.mem_map(service & ~4095, 4096)
        cpu.mem_write(service, b"\xc3")
    for service in (RESIZE, FREE, STRDEL):
        cpu.mem_write(service, b"\xc3")
    cpu.mem_map(0x10000, 0x200000)
    raw = name.encode("utf-8")
    text, string, heap, stop, stack = 0x20000, 0x30000, 0x40000, 0x18000, 0x180008
    if len(raw) < 16:
        cpu.mem_write(string, raw.ljust(16, b"\0") + struct.pack("<QQ", len(raw), 15))
    else:
        cpu.mem_write(text, raw + b"\0")
        cpu.mem_write(string, struct.pack("<QQQQ", text, 0, len(raw), len(raw)))
    got, sizes = [], []

    def intercept(u, x, size, _):
        if x == SAVES:
            u.reg_write(AX, 0x50000)
        elif x == RESIZE:
            array, count = u.reg_read(CX), u.reg_read(DX) & 0xffffffff
            sizes.append(count)
            u.mem_write(array, struct.pack("<QII", heap, 0, count))
        elif x == LOADED:
            assert u.reg_read(CX) == 0x50000
            data, num, cap = struct.unpack("<QII", u.mem_read(u.reg_read(DX), 16))
            assert num <= cap and (not num or data == heap)
            body = bytes(u.mem_read(data, num * 2)) if num else b"\0\0"
            assert body[-2:] == b"\0\0"
            got.append(body[:-2].decode("utf-16le", "surrogatepass"))

    cpu.hook_add(UC_HOOK_CODE, intercept)
    cpu.mem_write(stack, struct.pack("<Q", stop))
    cpu.reg_write(SP, stack)
    cpu.reg_write(CX, 0)
    cpu.reg_write(DX, string)
    try:
        cpu.emu_start(HANDLER, stop, count=200000)
    except UcError as e:
        raise AssertionError(f"{name!r}: {e}") from e
    assert cpu.reg_read(SP) == stack + 8 and len(got) == 1
    assert bytes(cpu.mem_read(string + 16, 16)) == struct.pack("<QQ", 0, 15), "the string is not released"
    return got[0]


guid = "(CB019A25-4C57-6408-076C-25B1F7422744)"
latin = ["", "quicksave", "a"*15, "a"*16, f"autosave 1 - Smoke {guid}", "Save 1, Playing Time 00.51.15 - Ivan - Bravil, Level 9"]
other = [f"autosave 1 - Криник {guid}", "Save 1, Playing Time 00.51.15 - Криник - LOC_FN_ImperialDungeon05, Level 1",
         "Ёж", "яяяяяяяa", "яяяяяяяя", f"autosave 5 - Николай Длинное Имя {guid}", "é - Zoë", "名前", "x😀y", "Я"*200]
for name in latin + other:
    old, new = run(name, None), run(name, patched)
    assert new == name, (name, new)
    assert (old == name) == (name in latin), (name, old)
    print(f"{len(name):4} chars · before {len(old):4} {'same' if old == name else 'BROKEN'} · after {len(new):4} same · {name[:44]}")
print("PASS", len(latin + other), "names")
