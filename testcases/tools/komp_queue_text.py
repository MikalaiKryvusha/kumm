"""Named core -> Unreal commands of Oblivion Remastered and how each handler converts core text.

For every function that references a command name (Notify_/Send_/Request_/... text passed as the task's name), collect
the handler addresses taken with lea in the instructions before the post call, then look through the handler and its
direct callees for the single-byte FString constructor (exe+0xDDAE00) and the UTF-8 ones (0xDDB020, 0xDDAC90).
A constructor whose source is a constant in .rdata is not counted: that text is fixed Latin.
Usage: python komp_queue_text.py <game exe>
"""
import re
import struct
import sys

exe = sys.argv[1]
sys.argv = [sys.argv[0], exe, "x"]
import komp_exe_read as g  # noqa: E402
import capstone  # noqa: E402
from capstone import x86  # noqa: E402

BYTES, UTF8 = 0xddae00, {0xddb020, 0xddac90}
NAME = re.compile(rb"(?:Notify|Send|Request|Receive|Set|Update|Show|Open|Close|Add|Remove|On|Play|Trigger|Refresh|Display)_[A-Za-z0-9_]{4,70}\x00")
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True
cache = {}


def ins(start):
    if start not in cache:
        fn = g.func(start)
        cache[start] = list(md.disasm(bytes(g.rd(fn[0], fn[1] - fn[0])), fn[0])) if fn else []
    return cache[start]


def rip(i):
    for op in i.operands:
        if op.type == x86.X86_OP_MEM and op.mem.base == x86.X86_REG_RIP:
            return i.address + i.size + op.mem.disp
    return None


def body(start):
    """Instructions of a function including its following pdata chunks."""
    out, a = [], start
    for _ in range(12):
        part = ins(a)
        if not part:
            break
        out += part
        end = g.func(a)[1]
        nxt = g.func(end)
        if not nxt or nxt[0] != end or part[-1].mnemonic in ("ret", "int3", "jmp"):
            break
        a = end
    return out


def converts(start):
    """(single-byte conversions of non-constant text, UTF-8 conversions) in one function."""
    seq, old, new = body(start), [], []
    for k, i in enumerate(seq):
        if i.mnemonic != "call" or not i.op_str.startswith("0x"):
            continue
        t = int(i.op_str, 16)
        if t in UTF8:
            new.append(i.address)
        elif t == BYTES:
            const = False
            for j in reversed(seq[max(0, k - 8):k]):
                if j.op_str.startswith("rdx,"):
                    const = j.mnemonic == "lea" and rip(j) is not None
                    break
            if not const:
                old.append(i.address)
    return old, new


names = {}
for nme, va, vs, ro, rs in g.secs:
    if nme.startswith(".rdata"):
        for m in NAME.finditer(g.m[ro:ro + rs]):
            names[va + m.start()] = m.group()[:-1].decode()
users = {}
for nme, va, vs, ro, rs in g.secs:
    if va > 0x6d96000:
        continue
    blob = g.m[ro:ro + rs]
    for modrm in (0x05, 0x0d, 0x15, 0x1d, 0x25, 0x2d, 0x35, 0x3d):
        for rex in (0x48, 0x4c):
            pat = bytes((rex, 0x8d, modrm))
            i = blob.find(pat)
            while i >= 0 and i + 7 <= len(blob):
                t = va + i + 7 + struct.unpack_from("<i", blob, i + 3)[0]
                if t in names:
                    users.setdefault(names[t], set()).add(va + i)
                i = blob.find(pat, i + 1)
rows = {}
for name, sites in users.items():
    for site in sites:
        fn = g.func(site)
        if not fn:
            continue
        seq = ins(fn[0])
        at = next((k for k, i in enumerate(seq) if i.address == site), None)
        if at is None:
            continue
        for i in seq[max(0, at - 14):at + 10]:
            t = rip(i) if i.mnemonic == "lea" else None
            h = g.func(t) if t and t < 0x6d96000 else None
            if not h or h[0] != t:
                continue
            old, new = converts(t)
            via = ""
            if not old and not new:
                for c in body(t):
                    if c.mnemonic in ("call", "jmp") and c.op_str.startswith("0x"):
                        d = int(c.op_str, 16)
                        if 0x4400000 <= d < 0x6900000 and g.func(d) and g.func(d)[0] == d:
                            o, n = converts(d)
                            if o or n:
                                old, new, via = o, n, f" via {d:x}"
                                break
            if old or new:
                rows[(name, t)] = f"{name:52} handler {t:x}{via} · bytes {[hex(x) for x in old]} · utf8 {[hex(x) for x in new]}"
for k in sorted(rows):
    print(rows[k])
print("command names", len(users), "· handlers converting text", len(rows))
