"""Cost and flags of the magic effects in the installed pack, last plugin wins, and how many herbs carry each: komp_alchemy_effects.py . Reads files only.
Flags read in the menu of alchemy, 67A4655: 0x80 without a duration, 0x100 without a strength."""
from collections import defaultdict
from pathlib import Path
import struct
import zlib

data = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
names = [x.strip() for x in (data / "Plugins.txt").read_text("utf8", "replace").splitlines() if x.strip()]


def fields(body):
    i = 0
    while i + 6 <= len(body):
        n = struct.unpack_from("<H", body, i + 4)[0]
        yield body[i:i + 4], body[i + 6:i + 6 + n]
        i += 6 + n


def load():
    effects, herbs, tools = {}, {}, {}
    for name in names:
        d = (data / name).read_bytes()
        masters, at, end = [], 20, 20 + struct.unpack_from("<I", d, 4)[0]
        for t, v in fields(d[20:end]):
            if t == b"MAST":
                masters.append(v.rstrip(b"\0").decode("latin1").lower())
        at = end
        while at < len(d):
            tag, size = d[at:at + 4], struct.unpack_from("<I", d, at + 4)[0]
            if tag == b"GRUP":
                top = struct.unpack_from("<I", d, at + 12)[0] == 0
                at += size if top and d[at + 8:at + 12] not in (b"MGEF", b"INGR", b"APPA") else 20
                continue
            if tag in (b"MGEF", b"INGR", b"APPA"):
                flags, form = struct.unpack_from("<II", d, at + 8)
                body = d[at + 20:at + 20 + size]
                if flags & 0x40000:
                    body = zlib.decompress(body[4:])
                f = defaultdict(list)
                for t, v in fields(body):
                    f[t].append(v)
                own = form >> 24
                key = (masters[own] if own < len(masters) else name.lower(), form & 0xFFFFFF)
                if tag == b"MGEF" and f[b"DATA"]:
                    code = f[b"EDID"][0].rstrip(b"\0").decode("latin1")
                    effects[code] = (*struct.unpack_from("<If", f[b"DATA"][0]), name)
                elif tag == b"INGR":
                    herbs[key] = [v[:4].decode("latin1") for v in f[b"EFID"]]
                elif tag == b"APPA":
                    tools[key] = f[b"EDID"][0].rstrip(b"\0").decode("latin1"), f[b"DATA"][0]
            at += 20 + size
    return effects, herbs, tools


if __name__ == "__main__":
    effects, herbs, tools = load()
    count = defaultdict(int)
    for h in herbs.values():
        for e in set(h):
            count[e] += 1
    print(len(effects), "effects,", len(herbs), "herbs")
    kinds = defaultdict(list)
    for code, n in sorted(count.items(), key=lambda x: -x[1]):
        if code in effects:
            flags, cost, plugin = effects[code]
            kinds[(bool(flags & 0x80), bool(flags & 0x100))].append(f"{code} {cost:g}/{n}")
    for (no_time, no_strength), rows in kinds.items():
        print("without a duration" if no_time else "with a duration", "·", "without a strength" if no_strength else "with a strength", "·", len(rows), "effects (cost/herbs):", ", ".join(rows))
    for k, (n, v) in sorted(tools.items(), key=lambda x: x[1][0]):
        print(n, "type", v[0], "value, weight, quality", struct.unpack_from("<Iff", v, 1))
