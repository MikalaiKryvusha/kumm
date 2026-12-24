"""The fields of the old core that decide whether a menu opens, bug 289, addresses by lua046e: komp_menu_stack.py <run> [fix]. Read from outside. `fix` writes 1, 0, 0 into the stack of menus, the trial on the spot."""
from pathlib import Path
import ctypes as ct
import struct
import sys

name, *rest = sys.argv[1:]
K = Path("D:/work/ai_sandbox/KUMM")
sys.path.insert(0, str(K / "testcases/tools"))
from komp_exe_live import Game  # noqa: E402

pid = int(max((f for d in ("mods045", "sliders8") for f in (K / ".work" / d / "runs" / name).glob("game.txt")), key=lambda f: f.stat().st_mtime).read_text())
g = Game(pid)
base = next(b for b, _, p in g.modules if p.name.lower().endswith("shipping.exe"))


def pointer(rva):
    return struct.unpack("<Q", g.read(base + rva, 8))[0]


menus, hero, bridge = pointer(0x941F808), pointer(0x941F708), pointer(0x92CE6D0)


def show(label):
    stack = struct.unpack("<10I", g.read(menus + 0x178, 40))
    words = [struct.unpack("<I", g.read(bridge + at, 4))[0] for at in (0x74, 0x84, 0x8C)]
    print("CORE", label, "stack", [hex(x) for x in stack], "IM+10", g.read(menus + 0x10, 1).hex(), "hero+848", g.read(hero + 0x848, 1).hex(), "states settings, bag, map", words, "P+B8", g.read(bridge + 0xB8, 1).hex())


show("now")
if "fix" in rest:
    k = ct.WinDLL("kernel32", use_last_error=True)
    k.OpenProcess.restype = ct.c_void_p
    k.WriteProcessMemory.argtypes = [ct.c_void_p, ct.c_void_p, ct.c_char_p, ct.c_size_t, ct.c_void_p]
    print("CORE written", k.WriteProcessMemory(k.OpenProcess(0x20 | 0x8 | 0x400, False, pid), menus + 0x178, struct.pack("<3I", 1, 0, 0), 12, None))
    show("after")
