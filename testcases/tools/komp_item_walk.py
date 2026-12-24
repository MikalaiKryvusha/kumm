"""How much work the walk over the scripts of things is, on the game's own code and without the game. Plan 184, cases M2 and M3.

The walk is 6647F90 of 1.512.105.0. It gets a bag with things that have fields of their own and runs in Unicorn. Counted are the
instructions of the walk itself and its calls. Mocks: the questions for the script and for its fields, the helper reference, the
runner of the script, all answered at once, so their own work is NOT in the numbers. The time of a frame is measured in the game only.

Usage: PYTHONPATH=.work/pylib;.work/poison255/python python -X utf8 komp_item_walk.py <exe>
Known answers: an empty bag calls nobody. With the bit of the script taken away nothing is run, whatever the number of things.
"""
from collections import Counter
from pathlib import Path
import struct
import sys

import pefile
from unicorn import Uc, UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64
from unicorn.x86_const import UC_X86_REG_RAX as AX, UC_X86_REG_RCX as CX, UC_X86_REG_RDX as DX, UC_X86_REG_RIP as IP, UC_X86_REG_RSP as SP

pe = pefile.PE(str(Path(sys.argv[1])), fast_load=True)
BASE = pe.OPTIONAL_HEADER.ImageBase
WALK, END = 0x6647f90, 0x66482ba
SCRIPT, FIELDS, RUN = 0x6618210, 0x6618230, 0x6630ee0
HELPER = 0x947ff80 & ~0xfff
HEAP, STACK, STOP = 0x10000000, 0x8000000, 0x7000000


def walk(kinds, things, bit):
    """kinds rows in the bag, things in each. Returns instructions of the walk and its calls by address."""
    u = Uc(UC_ARCH_X86, UC_MODE_64)
    u.mem_map(BASE + (WALK & ~0xfff), 0x2000)
    u.mem_write(BASE + (WALK & ~0xfff), pe.get_data(WALK & ~0xfff, 0x2000))
    # Everything the walk reads by an address of its own lies in this range of data.
    u.mem_map(BASE + 0x8600000, 0x100000)
    u.mem_map(BASE + 0x9400000, 0x100000)
    u.mem_map(BASE + 0x8f00000, 0x100000)
    u.mem_map(HEAP, 0x2000000)
    u.mem_map(STACK - 0x100000, 0x100000)
    u.mem_map(STOP, 0x1000)
    top = [HEAP]

    def new(size, *words):
        at = top[0]
        top[0] += (size + 15) & ~15
        for offset, value in words:
            u.mem_write(at + offset, struct.pack('<Q', value))
        return at

    def chain(values):
        nodes = [new(16, (0, v)) for v in values] or [new(16)]
        for a, b in zip(nodes, nodes[1:]):
            u.mem_write(a + 8, struct.pack('<Q', b))
        return nodes[0]

    script = new(0x100)
    u.mem_write(script + 8, b'\x0d')
    u.mem_write(script + 0xc, struct.pack('<I', 8 if bit else 0))
    # A table of functions that all lead to a mock: the helper reference and the owner answer with themselves.
    table, answer = new(0x1000), STOP + 0x800
    for n in range(0x200):
        u.mem_write(table + 8 * n, struct.pack('<Q', answer))
    helper, owner = new(0x200, (0, table)), new(0x200, (0, table))
    for page in range(0x9400000, 0x9500000, 8):
        pass
    u.mem_write(BASE + 0x9480230, struct.pack('<Q', helper))
    rows = [new(0x18, (0, chain([new(0x20) for _ in range(things)])), (8, things), (0x10, new(0x20))) for _ in range(kinds)]
    changes = new(0x20, (0, chain(rows)), (8, owner))
    count, calls = [0], Counter()

    def step(_, at, size, __):
        rva = at - BASE
        if WALK <= rva < END:
            count[0] += 1
            return
        calls[rva if at > BASE else 'virtual'] += 1
        u.reg_write(AX, script if rva == SCRIPT else 0 if rva == RUN else helper)
        sp = u.reg_read(SP)
        u.reg_write(IP, struct.unpack('<Q', u.mem_read(sp, 8))[0])
        u.reg_write(SP, sp + 8)

    # The callees have to be mapped, their code never runs.
    for page in {x & ~0xfff for x in (SCRIPT, FIELDS, RUN, 0x658c3f0, 0x5ee47b0, 0x6621d40, 0x661ccc0, 0x14fd0f0, 0x658c620)}:
        u.mem_map(BASE + page, 0x1000)
    u.hook_add(UC_HOOK_CODE, step, begin=BASE, end=BASE + 0x9e1e000)
    u.hook_add(UC_HOOK_CODE, step, begin=STOP + 0x800, end=STOP + 0x801)
    sp = STACK - 0x1008
    u.mem_write(sp, struct.pack('<Q', STOP))
    u.reg_write(SP, sp)
    u.reg_write(CX, changes)
    u.reg_write(DX, owner)
    u.emu_start(BASE + WALK, STOP)
    return count[0], calls


assert walk(0, 0, True)[1][SCRIPT] == 0, 'an empty bag asked for a script'
print(f'{"bag":>32} {"bit":>5} {"instructions":>13} {"asked":>6} {"run":>6}')
for kinds, things in ((1, 100), (1, 1000), (1000, 1), (100, 10)):
    for bit in (False, True):
        steps, calls = walk(kinds, things, bit)
        assert calls[SCRIPT] == kinds * things, calls
        assert calls[RUN] == (kinds * things if bit else 0), calls
        print(f'{kinds:>5} rows of {things:>5} things each {"set" if bit else "off":>7} {steps:>13} {calls[SCRIPT]:>6} {calls[RUN]:>6}')
