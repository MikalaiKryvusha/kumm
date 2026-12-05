# minidump_triage.py — read a Windows minidump without a debugger: the exception, where it hit, the process's address space at the crash,
# and (with --stack, x86 dumps only) candidate code pointers on the faulting thread's stack. Zero dependencies (auto-mode refused a pip package).
#
# Why: two of the owner's 32-bit games (Vivisector, Far Cry 3) crashed at 4K; the virtual size at the crash (stream 22) showed the 2 GB ceiling of an
# exe without Large Address Aware in one command — private memory was only ~750 MB (EXP-0622). Companion: tools/laa_flag.py.
#
#   python -I tools/minidump_triage.py "C:/Users/<user>/AppData/Local/CrashDumps/farcry3_d3d11.exe.*.dmp"   (the script expands the pattern)
#   python -I tools/minidump_triage.py --stack <dump>
#
# [TESTED: 2026-12-05 · the seven farcry3_d3d11.exe dumps of 2026-12-05 00:39–12:49: exceptions and modules match the Windows event log
#  (FC3_d3d11.dll+0x6b0a28 ×3, msvcr100.dll+0x1f44 / +0x1ed7, NvMemMapStorage.dll+0x50c76), virtual 1939–2039 MB; an x64 dump gets no
#  2 GB verdict and no stack scan; an empty file is reported, the batch goes on · testcases/reports/2026-12-05_vivisector-fc3-crashes.md]
# Trigger: run by hand; the dump is memory-mapped, only the directory, the module list and (with --stack) a bounded slice of one stack are read.
import glob
import mmap
import os
import struct
import sys

MDMP_SIGNATURE = 0x504D444D
STREAM_THREAD_LIST, STREAM_MODULE_LIST, STREAM_EXCEPTION, STREAM_SYSTEM_INFO, STREAM_VM_COUNTERS = 3, 4, 6, 7, 22
ARCH_X86 = 0
VM_FLAG_VIRTUALSIZE = 0x02
MODULE_RECORD_SIZE = 108
THREAD_RECORD_SIZE = 48
STACK_WORDS = 400                  # dwords of the faulting thread's stack scanned for code pointers
X86_CTX_ESP = 0xC4                 # Esp inside the x86 CONTEXT record
ACCESS_VIOLATION_CODES = (0xC0000005, 0xC0000006)
CEILING_2GB_MB, CEILING_4GB_MB, CEILING_WINDOW_MB = 2048, 4096, 128


def mb(v):
    return v / 2**20


def read_name(b, rva):
    n = struct.unpack_from('<I', b, rva)[0]
    return b[rva + 4: rva + 4 + n].decode('utf-16-le', 'replace').split('\\')[-1]


def triage(path, show_stack):
    with open(path, 'rb') as f:
        if os.fstat(f.fileno()).st_size == 0:
            print('==', os.path.basename(path), '\n  empty file')
            return
        b = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
    sig, _, nstreams, dirrva = struct.unpack_from('<IIII', b, 0)
    print('==', os.path.basename(path))
    if sig != MDMP_SIGNATURE:
        print('  not a minidump')
        return
    streams = {}
    for i in range(nstreams):
        t, size, rva = struct.unpack_from('<III', b, dirrva + i * 12)
        streams[t] = (size, rva)

    x86 = None
    if STREAM_SYSTEM_INFO in streams:
        x86 = struct.unpack_from('<H', b, streams[STREAM_SYSTEM_INFO][1])[0] == ARCH_X86

    mods = []
    if STREAM_MODULE_LIST in streams:
        rva = streams[STREAM_MODULE_LIST][1]
        for i in range(struct.unpack_from('<I', b, rva)[0]):
            off = rva + 4 + i * MODULE_RECORD_SIZE
            base, size = struct.unpack_from('<QI', b, off)
            mods.append((base, size, read_name(b, struct.unpack_from('<I', b, off + 20)[0])))

    def where(addr):
        for base, size, name in mods:
            if base <= addr < base + size:
                return '%s+%#x' % (name, addr - base)
        return None

    tid = None
    if STREAM_EXCEPTION in streams:
        rva = streams[STREAM_EXCEPTION][1]
        tid = struct.unpack_from('<I', b, rva)[0]
        code, _, _, addr, nparams = struct.unpack_from('<IIQQI', b, rva + 8)
        params = struct.unpack_from('<15Q', b, rva + 8 + 32)[:min(nparams, 15)]
        if x86:
            # 32-bit dumps may carry sign-extended addresses (rust-minidump masks them the same way) — matters above 2 GB, i.e. with LAA.
            addr &= 0xFFFFFFFF
            params = tuple(p & 0xFFFFFFFF for p in params)
        at = where(addr) or hex(addr)
        if code in ACCESS_VIOLATION_CODES and len(params) >= 2:
            kind = {0: 'read', 1: 'write', 8: 'execute'}.get(params[0], 'access %d' % params[0])
            print('  exception %#x at %s; %s of %#x' % (code, at, kind, params[1]))
        else:
            print('  exception %#x at %s; %d parameter(s) %s' % (code, at, len(params), ' '.join(hex(p) for p in params)))

    if STREAM_VM_COUNTERS in streams:
        size, rva = streams[STREAM_VM_COUNTERS]
        rev, flags = struct.unpack_from('<HH', b, rva)
        ws = struct.unpack_from('<Q', b, rva + 16)[0]
        private_off = 88 if rev >= 2 else 72
        line = '  working set %.0f MB' % mb(ws)
        if size >= private_off + 8:
            line += ' | private %.0f MB' % mb(struct.unpack_from('<Q', b, rva + private_off)[0])
        if rev >= 2 and flags & VM_FLAG_VIRTUALSIZE and size >= 88:
            peak_vs, vs = struct.unpack_from('<QQ', b, rva + 72)
            peak = mb(peak_vs)
            verdict = ''
            if x86 and CEILING_2GB_MB - CEILING_WINDOW_MB <= peak <= CEILING_2GB_MB:
                verdict = ' - at the 2 GB mark: the ceiling of a 32-bit exe without Large Address Aware (check the exe: tools/laa_flag.py show)'
            elif x86 and CEILING_4GB_MB - CEILING_WINDOW_MB <= peak <= CEILING_4GB_MB:
                verdict = ' - at the 4 GB mark: the ceiling of a 32-bit exe with Large Address Aware'
            line += ' | virtual %.0f MB (peak %.0f MB)%s' % (mb(vs), peak, verdict)
        print(line)

    if show_stack:
        if x86 is None:
            print('  stack: no system-info stream, architecture unknown — no scan')
        elif not x86:
            print('  stack: scan supported for x86 dumps only')
        elif tid is None or STREAM_THREAD_LIST not in streams:
            print('  stack: no exception or thread list in the dump — no scan')
        elif tid is not None and STREAM_THREAD_LIST in streams:
            erva = streams[STREAM_EXCEPTION][1]
            ctx_rva = struct.unpack_from('<I', b, erva + 8 + 152 + 4)[0]
            esp = struct.unpack_from('<I', b, ctx_rva + X86_CTX_ESP)[0]
            trva = streams[STREAM_THREAD_LIST][1]
            for i in range(struct.unpack_from('<I', b, trva)[0]):
                off = trva + 4 + i * THREAD_RECORD_SIZE
                if struct.unpack_from('<I', b, off)[0] != tid:
                    continue
                start, msize, mrva = struct.unpack_from('<QII', b, off + 24)
                first = max(esp, start)
                hits = []
                for a in range(first, min(start + msize, first + STACK_WORDS * 4), 4):
                    w = where(struct.unpack_from('<I', b, mrva + (a - start))[0])
                    if w and not w.endswith('+0x0') and (not hits or hits[-1] != w):
                        hits.append(w)
                print('  candidate code pointers on the stack (not a verified call chain):', ', '.join(hits[:30]))


def main(argv):
    show_stack = '--stack' in argv
    paths = []
    for a in argv:
        if a == '--stack':
            continue
        a = os.path.expandvars(a)
        if os.path.exists(a):
            paths.append(a)  # a real path is taken as is — a folder like «[GOG]» must not be read as a glob class
            continue
        found = sorted(glob.glob(a), key=os.path.getmtime)
        if not found:
            print('== %s\n  no file matches' % a)
        paths.extend(found)
    if not paths:
        print('usage: minidump_triage.py [--stack] <dump or pattern> ...')
        return 2
    bad = 0
    for p in paths:
        try:
            triage(p, show_stack)
        except (OSError, struct.error, ValueError) as e:
            bad += 1
            print('==', os.path.basename(p), '\n  unreadable or truncated (%s)' % e)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
