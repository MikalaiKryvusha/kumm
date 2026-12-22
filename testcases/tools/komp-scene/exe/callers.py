"""Direct callers (call / jmp rel32) of given RVAs in the installed executable. Read only."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exe_read as r


def callers(targets):
    hits = {t: [] for t in targets}
    for s in r.pe.sections:
        if not s.Characteristics & 0x20000000:
            continue
        data = s.get_data()
        va = s.VirtualAddress
        for op in (0xE8, 0xE9):
            at = data.find(bytes([op]))
            while 0 <= at <= len(data) - 5:
                t = va + at + 5 + struct.unpack_from("<i", data, at + 1)[0]
                if t in hits:
                    hits[t].append((va + at, "call" if op == 0xE8 else "jmp"))
                at = data.find(bytes([op]), at + 1)
    return hits


if __name__ == "__main__":
    names = [int(a, 16) for a in sys.argv[1:]]
    for t, rows in callers(names).items():
        print(f"{t:X}: {len(rows)}")
        for at, kind in rows[:40]:
            f = r.func(at)
            print(f"   {kind} at {at:X} in fragment {f[0]:X}" if f else f"   {kind} at {at:X}")
