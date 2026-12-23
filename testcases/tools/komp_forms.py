"""The forms of the running Oblivion Remastered, read from another process. Steam 1.512.105.0 only, changes nothing. [TESTED: 2026-12-23 · testcases/reports/2026-12-23_komp050_native273.md]

  komp_forms.py <pid> show <form hex>...      kind, flags and level of a record, the rows of its own container
  komp_forms.py <pid> holds <reference hex>...  what a reference holds beside its record: rolled, given and taken things
  komp_forms.py <pid> created [<kind hex>...]   forms made while playing, FF000000 and higher

The list of all forms is a map at exe+8FAB540: size +8, buckets +10. A node is {next, number at +8, form at +10}, the bucket is number modulo size.
Form: kind +8, number +10. Creature record: flags +50, level +5A, container rows from +88 {row, next}, a row is {count, form at +8}.
Reference: extra data list +88, first entry +8, an entry has its kind +8, next +10. Kind 1A are the things: +18 → rows {row, next}, a row has count +8, form +10.
"""
import ctypes as ct
import ctypes.wintypes as wt
import struct
import sys

TABLE = 0x8fab540
THINGS = 0x1a


class Forms:
    def __init__(self, pid):
        k = self.kernel = ct.WinDLL("kernel32", use_last_error=True)
        k.OpenProcess.restype = wt.HANDLE
        k.ReadProcessMemory.argtypes = [wt.HANDLE, ct.c_void_p, ct.c_void_p, ct.c_size_t, ct.c_void_p]
        k.K32EnumProcessModules.argtypes = [wt.HANDLE, ct.c_void_p, wt.DWORD, ct.c_void_p]
        self.process = k.OpenProcess(0x410, False, int(pid))  # read and query, nothing else
        first, need = (ct.c_void_p * 1)(), wt.DWORD()
        if not self.process or not k.K32EnumProcessModules(self.process, first, 8, ct.byref(need)):
            raise OSError(ct.get_last_error())
        self.base = first[0]
        self.size, self.buckets = self.u32(self.base + TABLE + 8), self.u64(self.base + TABLE + 0x10)
        if not self.form(0x14):  # the hero, every game has him
            raise ValueError("this is another game version")

    def read(self, at, size):
        out = ct.create_string_buffer(size)
        if not self.kernel.ReadProcessMemory(self.process, at, out, size, None):
            raise OSError(hex(at))
        return out.raw

    def u64(self, at):
        return struct.unpack("<Q", self.read(at, 8))[0]

    def u32(self, at):
        return struct.unpack("<I", self.read(at, 4))[0]

    def form(self, number):
        node = self.u64(self.buckets + 8 * (number % self.size))
        while node:
            if self.u32(node + 8) == number:
                return self.u64(node + 0x10)
            node = self.u64(node)
        return 0

    def kind(self, form):
        return self.read(form + 8, 1)[0]

    def rows(self, node, count, form):
        out = []
        while node and len(out) < 200:
            row, node = self.u64(node), self.u64(node + 8)
            if row and (thing := self.u64(row + form)):
                out.append((self.u32(thing + 0x10), struct.unpack("<i", self.read(row + count, 4))[0]))
        return out

    def container(self, record):
        return self.rows(record + 0x88, 0, 8)

    def holds(self, reference):
        entry = self.u64(reference + 0x90)
        while entry:
            if self.kind(entry) == THINGS:
                return self.rows(self.u64(self.u64(entry + 0x18)), 8, 0x10)
            entry = self.u64(entry + 0x10)
        return []

    def created(self, kinds=(), upto=0x4000):
        """(number, kind) of the forms of this playthrough, all kinds or only the given ones."""
        found = ((n, self.form(n)) for n in range(0xff000000, 0xff000000 + upto))
        return [(n, k) for n, f in found if f and ((k := self.kind(f)) in kinds or not kinds)]


def main(pid, what, *names):
    forms = Forms(pid)
    if what == "created":
        for number, kind in forms.created(tuple(int(n, 16) for n in names)):
            print(f"{number:08x} kind {kind:02x}")
        return
    for name in names:
        form = forms.form(int(name, 16))
        if not form:
            print(name, "is not in the list of forms")
        elif what == "show":
            print(name, f"kind {forms.kind(form):02x} flags {forms.u32(form + 0x50):x} level", struct.unpack("<h", forms.read(form + 0x5a, 2))[0],
                  "container", [(f"{f:08x}", c) for f, c in forms.container(form)] if forms.kind(form) in (0x23, 0x24) else "-")
        else:
            print(name, "holds", *(f"\n   {f:08x} x{c}" for f, c in forms.holds(form)))


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in ("show", "holds", "created"):
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
