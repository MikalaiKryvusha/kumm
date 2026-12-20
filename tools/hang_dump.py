"""hang_dump.py — a small minidump (thread stacks and thread info, no full memory) of a hung process, through Windows' own dbghelp.

Why: the owner's Oblivion hangs on loading «already several times in two days» (Nikolai 2026-12-20 12:54 «опять зависла загрузка … Нужно разобраться!»);
the machine has no procdump or cdb, and nothing may be installed on C: (HOUSE_RULES, system drive). A hang is read from where its game thread stands,
so the dump needs the stacks, not the 4.5 GB of memory. Read it with `python -I -X utf8 tools/minidump_triage.py --stack <dump>`.
Usage: python -I -X utf8 tools/hang_dump.py <pid> <out.dmp>
Trigger: one manual call on a hang; N = one process once. [NOT-TESTED]
"""
import ctypes
import sys
from ctypes import wintypes

PROCESS_QUERY_INFORMATION, PROCESS_VM_READ = 0x0400, 0x0010
MINIDUMP_NORMAL, WITH_THREAD_INFO, WITH_UNLOADED, WITH_PROCESS_THREAD_DATA = 0x0, 0x1000, 0x20, 0x100
GENERIC_WRITE, CREATE_ALWAYS = 0x40000000, 2


def main(argv):
    pid, out = int(argv[0]), argv[1]
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    dbghelp = ctypes.WinDLL("dbghelp", use_last_error=True)
    k32.OpenProcess.restype = wintypes.HANDLE
    k32.CreateFileW.restype = wintypes.HANDLE
    proc = k32.OpenProcess(PROCESS_QUERY_INFORMATION | PROCESS_VM_READ, False, pid)
    if not proc:
        print(f"OpenProcess failed: {ctypes.get_last_error()}")
        return 1
    handle = k32.CreateFileW(out, GENERIC_WRITE, 0, None, CREATE_ALWAYS, 0, None)
    if handle in (None, wintypes.HANDLE(-1).value):
        print(f"CreateFile failed: {ctypes.get_last_error()}")
        return 1
    kind = MINIDUMP_NORMAL | WITH_THREAD_INFO | WITH_UNLOADED | WITH_PROCESS_THREAD_DATA
    ok = dbghelp.MiniDumpWriteDump(proc, pid, handle, kind, None, None, None)
    err = ctypes.get_last_error()
    k32.CloseHandle(handle)
    k32.CloseHandle(proc)
    print(f"MiniDumpWriteDump {'ok' if ok else 'failed ' + hex(err & 0xFFFFFFFF)} -> {out}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
