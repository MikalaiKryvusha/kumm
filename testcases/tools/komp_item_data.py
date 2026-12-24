# Which kinds of item data (ExtraDataList entries) a function of the Oblivion Remastered executable treats how. Reads files only.
# Usage: PYTHONPATH=.work/pylib python -X utf8 komp_item_data.py <exe> <EXTRA_DATA_TYPE.h of CommonLibOB64> <rva> ...
# Decodes every «movzx index, byte [table + kind]; mov target, dword [jumps + index * 4]» of the function around each address.
# Known answers on 1.512.105.0: 66193a0, what is an ordinary item of a pile · 6616718 compare · 66168d7, 6616bcc, 66169e0 copies.
import re
import sys

import capstone

from komp_exe_refs import Exe


def main():
    exe = Exe(sys.argv[1])
    names = {}
    for line in open(sys.argv[2], encoding='utf8'):
        m = re.match(r'\s*(\w+) = (0x[0-9A-Fa-f]+|\d+),', line)
        if m:
            names[int(m[2], 0)] = m[1]
    engine = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

    def read(rva, size):
        o = exe.offset(rva)
        return bytes(exe.data[o:o + size])

    for start in (int(x, 16) for x in sys.argv[3:]):
        functions = exe.functions
        first, end, _ = (int(x) for x in functions[(functions[:, 0] <= start) & (functions[:, 1] > start)][0])
        bias, last, kinds = 0, None, None
        for i in engine.disasm(read(first, end - first), first):
            number = re.search(r'^e\w+, (-?(?:0x[0-9a-f]+|\d+))$', i.op_str)
            if number and i.mnemonic in ('add', 'sub'):
                bias = abs(int(number[1], 0))
            if number and i.mnemonic == 'cmp':
                last = int(number[1], 0)
            place = re.search(r'\+ (0x[0-9a-f]{7,})\]', i.op_str)
            if place and i.mnemonic == 'movzx':
                kinds = int(place[1], 16)
            elif place and i.mnemonic == 'mov' and '*4' in i.op_str and kinds and last is not None:
                rows = {}
                for n, index in enumerate(read(kinds, last + 1)):
                    target = int.from_bytes(read(int(place[1], 16) + 4 * index, 4), 'little')
                    rows.setdefault(target, []).append(names.get(bias + n))
                print(f'## {first:x}, the table used at {i.address:x}')
                for target, found in sorted(rows.items()):
                    print(f'  to {target:x}:', ' '.join(x for x in found if x))
                kinds = None


main()
