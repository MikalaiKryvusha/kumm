"""hang_stacks.py — where each thread of an x64 minidump stands: the instruction pointer and the return-address candidates on its stack, as
module+offset. The game ships without symbols, so a frame is named by its module (the game exe, UE4SS, a mod's DLL, the perf fix's version.dll)
and its offset, which `llvm-objdump` or REA can read further.

Why: the owner's loading hangs (Nikolai 2026-12-20 12:54 «опять зависла загрузка, уже который раз за два дня. Нужно разобраться!»);
`minidump_triage.py` scans x86 stacks only. Library: `minidump` (pip, installed with --target D:/work/ai_sandbox/_tools/pylib — nothing on C:).
Usage: python -X utf8 tools/hang_stacks.py <dump> [--all] [--frames N]
A candidate is any stack qword that points into a loaded module's image: real return addresses and stale data look alike, so read the first
frames of each thread first. Trigger: one manual call on a dump; N = the dump's threads once. [NOT-TESTED]
"""
import argparse
import struct
import sys

sys.path.insert(0, "D:/work/ai_sandbox/_tools/pylib")
from minidump.minidumpfile import MinidumpFile  # noqa: E402


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("dump")
    ap.add_argument("--all", action="store_true", help="every thread, not only those with frames in the game or its mods")
    ap.add_argument("--frames", type=int, default=14)
    args = ap.parse_args(argv)
    mf = MinidumpFile.parse(args.dump)
    mods = sorted(((m.baseaddress, m.baseaddress + m.size, m.name.split("\\")[-1]) for m in mf.modules.modules))

    def where(addr):
        lo, hi = 0, len(mods) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            b, e, n = mods[mid]
            if addr < b:
                hi = mid - 1
            elif addr >= e:
                lo = mid + 1
            else:
                return f"{n}+0x{addr - b:x}"
        return None

    raw = open(args.dump, "rb").read()
    threads = mf.threads.threads
    print(f"{len(threads)} threads, {len(mods)} modules")
    for i, t in enumerate(threads):
        ctx = getattr(t, "ContextObject", None)
        rip = getattr(ctx, "Rip", None)
        rsp = getattr(ctx, "Rsp", None)
        stack = t.Stack
        start, rva, size = stack.StartOfMemoryRange, stack.Rva, stack.DataSize
        frames = []
        if rsp is not None and start <= rsp < start + size:
            off = rva + (rsp - start)
            end = rva + size
            for p in range(off, end - 7, 8):
                (q,) = struct.unpack_from("<Q", raw, p)
                w = where(q)
                if w and not w.startswith(("ntdll", "KERNELBASE", "kernel32")) or (w and len(frames) < 3):
                    frames.append(w)
                if len(frames) >= args.frames:
                    break
        top = where(rip) if rip else "?"
        interesting = any(f and ("Shipping" in f or "UE4SS" in f or "lua" in f.lower() or "obse" in f.lower() or "version" in f.lower()
                                 or "MagicLoader" in f) for f in frames + [top or ""])
        if args.all or interesting or i == 0:
            print(f"#{i} tid={t.ThreadId} rip={top}")
            for f in frames:
                print(f"     {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
