"""Find ASCII / UTF-16 strings in the installed executable and the code that loads their address. Read only."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exe_read as r


def find(text):
    out = []
    for enc in ("ascii", "utf-16-le"):
        needle = text.encode(enc)
        for s in r.pe.sections:
            data = s.get_data()
            at = data.find(needle)
            while at >= 0:
                start = at
                step = 1 if enc == "ascii" else 2
                while start >= step and data[start-step:start] != b"\0"*step and at-start < 200:
                    start -= step
                out.append((s.VirtualAddress+start, enc, data[start:start+160].split(b"\0"*step)[0][:120]))
                at = data.find(needle, at+len(needle))
    return out


def refs(targets):
    """lea / mov with rip-relative disp32 that lands on a target."""
    hits = {t: [] for t in targets}
    want = set(targets)
    for s in r.pe.sections:
        if not s.Characteristics & 0x20000000:
            continue
        data, va = s.get_data(), s.VirtualAddress
        for opcode in (b"\x8d", b"\x8b"):
            at = data.find(opcode)
            while 0 <= at <= len(data)-6:
                if data[at+1] & 0xC7 == 5:
                    t = va+at+6+struct.unpack_from("<i", data, at+2)[0]
                    if t in want:
                        hits[t].append(va+at-1)
                at = data.find(opcode, at+1)
    return hits


if __name__ == "__main__":
    found = [x for a in sys.argv[1:] for x in find(a)]
    where = refs([x[0] for x in found])
    for rva, enc, text in found:
        print(f"{rva:X} {enc} {text!r}")
        for at in where[rva][:12]:
            f = r.func(at)
            print(f"    used at {at:X} in {f[0]:X}" if f else f"    used at {at:X}")
