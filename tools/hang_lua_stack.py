"""hang_lua_stack.py — which Lua functions (file and line) are running on a thread of a FULL minidump of a UE4SS game.

Why (bug 202): cdb shows the hung game thread inside a UE4SS Lua mod's hook, but UE4SS ships no symbols, so the frames do not say which mod.
A running Lua function leaves its closure pointer in the VM's spilled registers on the native stack; each Lua 5.4 closure points to its
prototype, which holds the chunk name («@…\\Mods\\<Mod>\\Scripts\\main.lua») and the line it is defined on. So: walk every qword of the
thread's stack from RSP up, keep those that point to an object shaped like a Lua closure → prototype → source string, print them in stack
order (the innermost first). Layout: Lua 5.4, 64-bit (LClosure.p at +24; Proto.linedefined at +44, Proto.source at +112; TString contents at
+24) — a wrong layout prints nothing rather than a wrong name, because every step is checked (type tags, a readable «@…lua» string).
Usage: python -X utf8 tools/hang_lua_stack.py <full.dmp> [--thread 0]
Trigger: one manual call on a dump; N = the stack's qwords once (≈ 1 MB). [NOT-TESTED]
"""
import argparse
import struct
import sys

sys.path.insert(0, "D:/work/ai_sandbox/_tools/pylib")
from minidump.minidumpfile import MinidumpFile  # noqa: E402

LUA_VLCL, LUA_VPROTO, LUA_VSHRSTR, LUA_VLNGSTR = 0x06, 0x0A, 0x04, 0x14
CLOSURE_P, PROTO_LINE, PROTO_SOURCE, TSTRING_SHRLEN, TSTRING_LNGLEN, TSTRING_DATA = 24, 44, 112, 11, 16, 24


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("dump")
    ap.add_argument("--thread", type=int, default=0)
    args = ap.parse_args(argv)
    mf = MinidumpFile.parse(args.dump)
    reader = mf.get_reader().get_buffered_reader()

    def read(addr, n):
        try:
            reader.move(addr)
            return reader.read(n)
        except Exception:
            return None

    def q(addr):
        b = read(addr, 8)
        return struct.unpack("<Q", b)[0] if b and len(b) == 8 else None

    def byte(addr):
        b = read(addr, 1)
        return b[0] if b else None

    def lua_string(ts):
        tt = byte(ts + 8)
        if tt == LUA_VSHRSTR:
            n = byte(ts + TSTRING_SHRLEN)
        elif tt == LUA_VLNGSTR:
            n = q(ts + TSTRING_LNGLEN)
        else:
            return None
        if not n or n > 512:
            return None
        b = read(ts + TSTRING_DATA, n)
        return b.decode("utf-8", "replace") if b else None

    def closure(v):
        if v is None or v < 0x10000 or v > 0x7FFFFFFFFFFF or v % 8:
            return None
        if byte(v + 8) != LUA_VLCL:
            return None
        p = q(v + CLOSURE_P)
        if not p or byte(p + 8) != LUA_VPROTO:
            return None
        src = q(p + PROTO_SOURCE)
        name = lua_string(src) if src else None
        if not name or not name.endswith(".lua"):
            return None
        line = struct.unpack("<i", read(p + PROTO_LINE, 4) or b"\0\0\0\0")[0]
        return name, line

    t = mf.threads.threads[args.thread]
    rsp = t.ContextObject.Rsp
    start, size = t.Stack.StartOfMemoryRange, t.Stack.DataSize
    print(f"thread #{args.thread} tid={t.ThreadId} rsp=0x{rsp:x} stack 0x{start:x}+0x{size:x}")
    seen, order = set(), []
    for addr in range(rsp, start + size - 7, 8):
        found = closure(q(addr))
        if found and found not in seen:
            seen.add(found)
            order.append((addr - rsp, found))
    for off, (name, line) in order:
        print(f"  rsp+0x{off:05x}  {name}:{line}")
    if not order:
        print("  no Lua closure found on this stack (or the layout differs)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
