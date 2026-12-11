#!/usr/bin/env python3
"""Merge Valuable Clutter's item values into the UORP versions of the items both plugins change.

Owner 2026-12-11 21:07 (OblivionRemastered plan 84, the candidate check row of step 17): Valuable Clutter goes into the full pack
with a patch for the 7 items UORP also changes. The patch takes each shared MISC record as UORP has it (keeping UORP's fixes)
and puts Valuable Clutter's DATA (value and weight) into it; it loads after both plugins.
Reuses the record reader and writer of tools/build-oblivion-charge-patch.py.

Run: python -I -X utf8 build-oblivion-clutter-patch.py <ValuableClutter.esp> <UORP.esp> <output KOMP_ValuableClutter_UORP.esp>
Six answers (EFFICIENT_CODE): trigger - one build run; inputs - two plugins; N - the MISC records of both, one pass each;
static vs volatile - none; budget - a second; measurement - the counts printed.
[NOT-TESTED]
"""
import importlib.util, struct, sys, zlib
from pathlib import Path

spec = importlib.util.spec_from_file_location("charge", Path(__file__).with_name("build-oblivion-charge-patch.py"))
assert spec and spec.loader
charge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(charge)

OUTPUT_NAME = "KOMP_ValuableClutter_UORP.esp"
REF_TAGS = {b"SCRI"}


def read_misc(path):
    """MISC records of a plugin: {(master, objectid): (flags, revision, [(tag, value)])}, references resolved to (master, id)."""
    data = memoryview(path.read_bytes())
    sig, size, _, _, _ = charge.RECORD.unpack_from(data)
    if sig != b"TES4":
        raise ValueError(f"Not an Oblivion plugin: {path.name}")
    pos = charge.RECORD.size + size
    masters = tuple(v.rstrip(b"\0").decode("ascii").casefold() for t, v in charge.fields(data[charge.RECORD.size:pos]) if t == b"MAST")
    owner = path.name.casefold()
    out = {}
    while pos < len(data):
        tag, size, flags, form, revision = charge.RECORD.unpack_from(data, pos)
        if tag == b"GRUP":
            pos += charge.RECORD.size
            continue
        body_start, end = pos + charge.RECORD.size, pos + charge.RECORD.size + size
        if tag == b"MISC":
            body = zlib.decompress(data[body_start + 4:end]) if flags & charge.COMPRESSED else data[body_start:end]
            fields = []
            for t, v in charge.fields(body):
                if t in REF_TAGS:
                    ref, = struct.unpack("<I", v)
                    v = charge.resolve(ref, masters, owner) if ref else None
                fields.append((t, v))
            out[charge.resolve(form, masters, owner)] = (flags & ~charge.COMPRESSED, revision, fields)
        pos = end
    return out


def main():
    vc_path, uorp_path, out_path = map(Path, sys.argv[1:4])
    if out_path.name != OUTPUT_NAME:
        sys.exit(f"Use the output name {OUTPUT_NAME}")
    vc, uorp = read_misc(vc_path), read_misc(uorp_path)
    shared = sorted(set(vc) & set(uorp))
    patched = {}
    for key in shared:
        flags, revision, fields = uorp[key]
        vc_data = [v for t, v in vc[key][2] if t == b"DATA"]
        if len(vc_data) != 1 or sum(1 for t, _ in fields if t == b"DATA") != 1:
            sys.exit(f"Expected one DATA field in both versions of {key}")
        new_fields = [(t, vc_data[0] if t == b"DATA" else v) for t, v in fields]
        patched[key] = (flags, revision, new_fields)
        u_val, u_w = struct.unpack("<If", dict(fields)[b"DATA"])
        v_val, v_w = struct.unpack("<If", vc_data[0])
        edid = dict(fields).get(b"EDID", b"").rstrip(b"\0").decode("latin-1")
        print(f"  {key[0]}:{key[1]:06X} {edid}: UORP value {u_val} weight {u_w:g} -> Valuable Clutter value {v_val} weight {v_w:g}")
    required = {k[0] for k in patched} | {v[0] for _, _, f in patched.values() for t, v in f if t in REF_TAGS and v}
    order = ["oblivion.esm", uorp_path.name.casefold()]
    masters = [m for m in order if m in required]
    if set(masters) != required:
        sys.exit(f"Unexpected masters needed: {sorted(required - set(masters))}")
    names = {"oblivion.esm": "Oblivion.esm", uorp_path.name.casefold(): uorp_path.name}
    index = {m: i for i, m in enumerate(masters)}
    enc = lambda k: (index[k[0]] << 24) | k[1]
    entries = []
    for key in sorted(patched, key=enc):
        flags, revision, fields = patched[key]
        body = b"".join(charge.subrecord(t, struct.pack("<I", enc(v) if v else 0) if t in REF_TAGS else v) for t, v in fields)
        entries.append(charge.record(b"MISC", flags, enc(key), revision, body))
    group = b"".join(entries)
    header = charge.subrecord(b"HEDR", struct.pack("<fII", 1.0, len(entries) + 1, 0x800)) + charge.subrecord(b"CNAM", b"\0")
    header += b"".join(charge.subrecord(b"MAST", names[m].encode("ascii") + b"\0") + charge.subrecord(b"DATA", bytes(8)) for m in masters)
    out_path.write_bytes(charge.record(b"TES4", 0, 0, 0, header) + charge.GROUP.pack(b"GRUP", charge.GROUP.size + len(group), b"MISC", 0, 0) + group)
    back = read_misc(out_path)
    if {k: v[2] for k, v in back.items()} != {k: v[2] for k, v in patched.items()}:
        out_path.unlink()
        sys.exit("The written patch reads back differently")
    print(f"shared {len(shared)}, patched {len(patched)}, masters {[names[m] for m in masters]}, wrote {out_path}")


if __name__ == "__main__":
    main()
