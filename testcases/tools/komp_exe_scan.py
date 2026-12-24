"""Disassemble with names of vtables and texts, functions without pdata too, and search the operands of a range.

Usage: komp_exe_scan.py <exe> <rva>[:<size>] ...                 the functions, a leaf without pdata ends at its first ret or jmp
       komp_exe_scan.py <exe> in <lo> <hi> <regex>               every instruction of the range that matches, with its function
Runs from the root of KUMM. Reads the game file only. Companion of komp_exe_read.py, whose reader it uses.
Trigger: by hand. Work: one pass over the range. Written for the save table of Unreal, research 203, 2c.
"""
import re, sys
sys.path[:0] = ['.work/pylib', 'testcases/tools']
E = sys.argv[1]
args = sys.argv[2:]
sys.argv = ['x', E, 'none']
import runpy
R = runpy.run_path('testcases/tools/komp_exe_read.py', run_name='x')
import capstone
from capstone import x86
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64); md.detail = True
def lines(r, n):
    for i in md.disasm(bytes(R['rd'](r, n)), r):
        t = ''
        for op in i.operands:
            if op.type == x86.X86_OP_MEM and op.mem.base == x86.X86_REG_RIP:
                d = i.address + i.size + op.mem.disp
                t = f' ; {d:x} {R["rtti"](d) or R["cstr"](d) or ""}'
        yield i, t
def leaf(r):   # a function without pdata ends at its first ret or jmp
    n = 0
    for i, _ in lines(r, 0x200):
        n = i.address + i.size - r
        if i.mnemonic in ('ret', 'jmp'): break
    return n
if __name__ == '__main__':
    if args[0] == 'in':
        lo, hi, rx = int(args[1], 16), int(args[2], 16), re.compile(args[3])
        import komp_exe_refs
        x = komp_exe_refs.Exe(E)
        f = x.functions[(x.functions[:, 0] >= lo) & (x.functions[:, 0] < hi)]
        for s, e, _ in f:
            for i, t in lines(int(s), int(e - s)):
                if rx.search(f'{i.mnemonic} {i.op_str}{t}'): print(f'{s:x} | {i.address:x} {i.mnemonic} {i.op_str}{t}')
    else:
        for a in args:
            r, _, n = a.partition(':'); r = int(r, 16); fn = R['func'](r)
            size = int(n, 16) if n else (fn[1] - r if fn else leaf(r))
            print(f'==== {r:x}:{size:x} pdata {fn and tuple(map(hex, fn))}')
            for i, t in lines(r, size): print(f'{i.address:x} {i.mnemonic} {i.op_str}{t}')
